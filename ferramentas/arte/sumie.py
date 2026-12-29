"""Sumi-ê: tudo é densidade de tinta sobre papel. Pincelada com cerdas, mancha molhada, reserva e bando de toques."""
from kit import *; from traco import *
class Papel:
    def __init__(s, w, h, esc=2, vb=None, seed=1):
        s.w, s.h, s.e, s.vb = w, h, esc, vb or (0, 0, w, h); s.k = w*esc/s.vb[2]; s.H, s.W = round(h*esc), round(w*esc); s.D = np.zeros((s.H, s.W), np.float32); s.R = np.zeros_like(s.D); s.r = np.random.default_rng(seed); s.seed = seed; s._g = None
    def grao(s):
        if s._g is None: s._g = ruido((s.H, s.W), 5*s.k, s.seed+90, 4)-.5
        return s._g
    def _q(s, P): return (np.asarray([p[:2] for p in P], float)-s.vb[:2])*s.k
    def _poe(s, box, d, verm, modo):
        A = s.R if verm else s.D; x0, y0, x1, y1 = box
        B = A[y0:y1, x0:x1]
        if modo == 'max': A[y0:y1, x0:x1] = np.maximum(B, d)
        elif modo == 'pinta': A[y0:y1, x0:x1] = np.maximum(B, d)+.16*np.minimum(B, d)
        elif modo == 'cobre': A[y0:y1, x0:x1] = np.where(d > .02, np.maximum(d, B*(1-np.clip(d*2.2, 0, 1))), B)
        else: A[y0:y1, x0:x1] += d
    def traco(s, pts, w=20, tinta=1.6, seco=.2, molha=.6, verm=False, modo='pinta', n=14, larg=None, seed=None):
        """pts: (x, y[, espessura relativa]). seco 0..1 abre o branco das cerdas para o fim; molha: borda que se espalha (px)."""
        r = np.random.default_rng(seed) if seed is not None else s.r; P = [(p[0], p[1]) for p in pts]; Q = (curva(P, False, n)-s.vb[:2])*s.k; pw = np.array([p[2] if len(p) > 2 else 1. for p in pts], float)
        t = np.linspace(0, len(pts)-1, len(Q)); W = np.interp(t, np.arange(len(pts)), pw); W = nd.gaussian_filter1d(W, n*.35, mode='nearest')*w*s.k/2
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; m = max(2, int(L[-1]/1.2)); u = np.linspace(0, L[-1], m); X = np.c_[np.interp(u, L, Q[:, 0]), np.interp(u, L, Q[:, 1])]; W = np.interp(u, L, W); W = np.maximum(W, .35)*(.30+.70*suave(0, 1.15*w*s.k*pw[:2].max(), u+.12*w*s.k)); W = np.maximum(W, .35)
        W = W*(1+.10*nd.gaussian_filter1d(r.normal(0, 1, m), 14*s.k, mode='nearest')*5); T_ = np.gradient(X, axis=0); T_ = nd.gaussian_filter1d(T_, 3*s.k, axis=0, mode='nearest'); T_ /= np.linalg.norm(T_, axis=1)[:, None]+1e-9
        g_ = W.max()+4*s.k+molha*3*s.k; x0, y0 = np.maximum(0, (X.min(0)-g_).astype(int)); x1, y1 = np.minimum((s.W, s.H), (X.max(0)+g_).astype(int)+1)
        if x1 <= x0 or y1 <= y0: return s
        yy, xx = np.mgrid[y0:y1, x0:x1]; d_, i = cKDTree(X).query(np.c_[xx.ravel(), yy.ravel()], distance_upper_bound=g_); ok = np.isfinite(d_); i = np.where(ok, i, 0)
        rel = np.c_[xx.ravel(), yy.ravel()]-X[i]; v = (rel[:, 0]*-T_[i, 1]+rel[:, 1]*T_[i, 0])/W[i]; ex = (rel*T_[i]).sum(1)/W[i]; rr = np.where((i == 0) | (i == m-1), np.hypot(v, ex*1.15), np.abs(v)); U = u[i]/L[-1]
        nc = max(6, int(w*1.5)); cer = nd.gaussian_filter1d(r.random((nc+4, 24)), .9, axis=1); cer = (cer-cer.min())/(np.ptp(cer)+1e-9); c = nd.map_coordinates(cer, [np.clip((v+1)/2, 0, 1)*nc+1, U*22+.5], order=1, mode='nearest')
        carga = nd.map_coordinates(nd.gaussian_filter1d(r.random(nc+4), .8), [np.clip((v+1)/2, 0, 1)*nc+1], order=1); falta = seco*(.25+1.05*U**1.6)
        borda = suave(1+.02+.6/np.maximum(W[i], 1), 1-.02-.6/np.maximum(W[i], 1), rr); a = borda*suave(falta-.13, falta+.13, c*.75+carga*.25+.06) if seco > 0 else borda
        po = nd.gaussian_filter1d(r.normal(0, 1, m), 9*s.k, mode='nearest'); po = po/(np.abs(po).max()+1e-6); dens = tinta*(1.08-.45*U+.20*po[i])*(.62+.62*carga+.20*np.clip(np.abs(v), 0, 1)**4)*(.9+.24*(v+1)/2); d2 = np.where(ok, a*dens, 0).reshape(xx.shape).astype(np.float32)
        if molha: 
            b = nd.gaussian_filter(d2, molha*s.k); d2 = np.maximum(d2*(1-.0), b*.75)
        s._poe((x0, y0, x1, y1), d2, verm, modo); return s
    def mancha(s, pts, tinta=.5, molha=2., irreg=3., poca=.35, grad=None, verm=False, modo='pinta', borda=.35, fechada=True, seed=None):
        """Aguada. grad = (ângulo, começo, fim): a tinta enfraquece na direção dada. borda: anel escuro onde a água secou."""
        sd = int(s.r.integers(1e6)) if seed is None else seed; Q = (curva(pts, True)-s.vb[:2])*s.k; m_ = (molha*4+irreg*2)*s.k+4; x0, y0 = np.maximum(0, (Q.min(0)-m_).astype(int)); x1, y1 = np.minimum((s.W, s.H), (Q.max(0)+m_).astype(int)+1)
        if x1 <= x0 or y1 <= y0: return s
        w, h = int(x1-x0), int(y1-y0); M = raster(w, h, f'<path d="{d(Q-[x0, y0], True)}" fill="#000"/>', 1)[..., 3]
        M = entorta(M, irreg*s.k, 14*s.k, sd); M = nd.gaussian_filter(M, .5*s.k); f = M
        if molha: f = nd.gaussian_filter(M, molha*s.k*1.6); f = suave(.12, .88, f+(ruido((h, w), 7*s.k, sd+2, 3)-.5)*.5*min(1, molha/3)*(f > .02)*(f < .98))
        d2 = f*(1+(ruido((h, w), 46*s.k, sd+3, 4)-.5)*2*poca)
        if borda: e = np.clip(M-nd.gaussian_filter(M, 2.6*s.k), 0, 1)*2; d2 = d2+borda*e*f
        if grad:
            a, g0, g1 = grad; yy, xx = np.mgrid[0:h, 0:w]; p_ = xx*math.cos(math.radians(a))+yy*math.sin(math.radians(a)); q = ((Q-[x0, y0])*[math.cos(math.radians(a)), math.sin(math.radians(a))]).sum(1); t = np.clip((p_-q.min())/(np.ptp(q)+1e-9), 0, 1); d2 = d2*(g0+(g1-g0)*t*t*(3-2*t))
        s._poe((x0, y0, x1, y1), (np.clip(d2, 0, None)*tinta).astype(np.float32), verm, modo); return s
    def reserva(s, miolo, forca=1., molha=.5):
        """Papel que ficou sem tinta: miolo é SVG."""
        m = raster(s.w, s.h, miolo, s.e, ' '.join(map(str, s.vb)))[..., 3]; m = nd.gaussian_filter(entorta(m, .8*s.k, 6*s.k, 4), molha*s.k*.7); s.D *= 1-m*forca; s.R *= 1-m*forca; return s
    def risca(s, miolo, tinta=1.6, molha=.5, verm=False):
        """Muitos toques pequenos de uma vez, desenhados em SVG (a opacidade vira diluição)."""
        m = raster(s.w, s.h, miolo, s.e, ' '.join(map(str, s.vb)))[..., 3]; b = nd.gaussian_filter(m, molha*s.k); m = np.maximum(m, b*.8)
        if verm: s.R += m*tinta
        else: s.D += m*tinta
        return s
    def seca(s, papel='#f6f3ea', fibra=.05, alfa=False):
        g_ = s.grao(); D = s.D*(1+g_*.5); R = s.R*(1+g_*.4); T_ = np.exp(-D[..., None]*np.array([1.0, 1.02, .97], np.float32))*np.exp(-R[..., None]*np.array([.13, 1.62, 1.55], np.float32))
        if alfa:
            a = 1-T_.min(-1); c = (T_-(1-a[..., None]))/np.maximum(a[..., None], 1e-3); return np.clip(c*.94+.03, 0, 1), a
        p = hexa(papel)*(1+(g_*fibra*1.1+(ruido((s.H, s.W), 60*s.k, 5, 4)-.5)*.035))[..., None]; return np.clip(p*(T_+(1-T_)*.075), 0, 1)
def bando(campo, n, x0, y0, x1, y1, seed, tam=(2.2, 6), rumo=None, op=(.35, 1)):
    """n toques; campo(x,y)->densidade 0..1; rumo(x,y)->ângulo. Devolve lista (x, y, tamanho, ângulo, opacidade)."""
    r = np.random.default_rng(seed); o = []
    while len(o) < n:
        X = r.uniform(x0, x1, 4000); Y = r.uniform(y0, y1, 4000); C = campo(X, Y); k = r.random(4000) < C
        for x, y, c in zip(X[k], Y[k], C[k]):
            o.append((x, y, r.uniform(*tam)*(.65+.35*c), (rumo(x, y) if rumo else 0)+r.normal(0, 16), r.uniform(*op)))
            if len(o) >= n: break
    return o
def ave(x, y, t, a, op, c='#000', asa=None):
    """Um estorninho de longe: corpo curto e asas em ponta, em posições diferentes da batida."""
    h = (x*12.9898+y*78.233) % 1 if asa is None else asa; e1 = .35+.95*h; e2 = 1.25-.85*h; rec = -.25-.5*((h*7) % 1)
    f = lambda sg, e: f'<path d="M.62 0Q.38 {sg*.45*e:.2f} .30 {sg*.62*e:.2f}Q{rec*.4:.2f} {sg*1.0*e:.2f} {rec-.35:.2f} {sg*1.5*e:.2f}Q{rec*.8:.2f} {sg*.75*e:.2f} -.42 {sg*.05:.2f}Z"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({t:.2f})" fill="{c}" opacity="{op:.2f}"><path d="M1.12 0Q.75 .24 .1 .2Q-.5 .16 -1.12 .24L-1.05 -.16Q-.5 -.18 .1 -.2Q.75 -.24 1.12 0Z"/>{f(1, e1)}{f(-1, e2)}</g>'
def passaro(s, x, y, e=1., t=1.7, vira=1, verm=False):
    """Passarinho pousado em quatro gestos, 40 de altura com e=1."""
    q = lambda P: [(x+a[0]*e*vira, y+a[1]*e)+tuple(a[2:]) for a in P]; k = dict(verm=verm)
    s.mancha(q([(-15,-10),(-9,-17),(0,-16),(9,-6),(17,8),(12,16),(0,17),(-9,10),(-12,0)]), t*.8, .5, .6, .3, borda=.3, **k); s.traco(q([(0,-6,.5),(12,6,1),(30,22,.4)]), 10*e, t*1.15, .35, .3, **k); s.traco(q([(-13,-11,1),(-21,-9,.6),(-27,-7,.1)]), 5*e, t, 0, .2, **k)
    for a in (-1, 6): s.traco(q([(a,14,.9),(a-1,25,.7)]), 2.4*e, t, 0, .2, **k)
    return s
