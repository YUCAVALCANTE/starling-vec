"""Curvas à mão: pontos -> curva suave (Catmull-Rom). Um ponto com terceiro valor 1 é canto vivo."""
import numpy as np, random, math
from shapely.geometry import Polygon, Point, LineString
def curva(pts, fechada=False, n=14):
    P = [np.array(p[:2], float) for p in pts]; C = [len(p) > 2 and p[2] == 1 for p in pts]; N = len(P); o = []
    for i in range(N if fechada else N-1):
        a, b = P[i], P[(i+1) % N]; pa = P[i-1] if (fechada or i > 0) else a; pb = P[(i+2) % N] if (fechada or i+2 < N) else b
        L = np.linalg.norm(b-a)
        def tg(x, y, z):  # tangente centrípeta limitada
            d = z-x; m = np.linalg.norm(d); return d/m*L*.9 if m > 1e-6 else d*0
        ta = (b-a) if C[i] else tg(pa, a, b); tb = (b-a) if C[(i+1) % N] else tg(a, b, pb)
        for k in range(n):
            t = k/n; o.append((2*t**3-3*t*t+1)*a + (t**3-2*t*t+t)*ta + (-2*t**3+3*t*t)*b + (t**3-t*t)*tb)
    if not fechada: o.append(P[-1])
    return np.array(o)
def d(Q, fechada=False): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q) + ('Z' if fechada else '')
def F(pts, c, extra='', n=14): return f'<path d="{d(curva(pts, True, n), True)}" fill="{c}" {extra}/>'
def Lx(pts, c, w=3, extra='', fechada=False, n=14): return f'<path d="{d(curva(pts, fechada, n), fechada)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def afina(pts, w0, w1, c, wm=None, extra='', fechada=False, n=14):
    """Traço que muda de espessura: começo w0, meio wm, fim w1."""
    Q = curva(pts, False, n); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; s /= s[-1]
    wm = (w0+w1)/2 if wm is None else wm; W = np.where(s < .5, w0+(wm-w0)*np.sin(s*np.pi), wm+(w1-wm)*(1-np.sin(s*np.pi)))/2
    t = np.gradient(Q, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]+1e-9; nn = np.c_[-t[:, 1], t[:, 0]]
    return f'<path d="{d(np.r_[Q+nn*W[:, None], (Q-nn*W[:, None])[::-1]], True)}" fill="{c}" {extra}/>'
def el(x, y, a, b=None, c='#000', r=0, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a if b is None else b}" fill="{c}" transform="rotate({r} {x} {y})" {extra}/>'
def anel(x, y, a, c, w=3, b=None, r=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a if b is None else b}" fill="none" stroke="{c}" stroke-width="{w}" transform="rotate({r} {x} {y})"/>'
def g(m, x=0, y=0, e=1, r=0, ex=None): return f'<g transform="translate({x} {y}) rotate({r}) scale({ex if ex is not None else e} {e})">{m}</g>'
def poli(pts, n=14): p = Polygon(curva(pts, True, n)); return p if p.is_valid else p.buffer(0)
def ao_longo(pts, passo, desloca=0, fechada=False):
    Q = curva(pts, fechada); Q = np.r_[Q, Q[:1]] if fechada else Q; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    k = np.arange(passo/2, s[-1], passo); x = np.interp(k, s, Q[:, 0]); y = np.interp(k, s, Q[:, 1]); t = np.gradient(np.c_[x, y], axis=0) if len(k) > 1 else np.array([[1, 0]]); t = t/(np.linalg.norm(t, axis=1)[:, None]+1e-9)
    return [(float(a-ty*desloca), float(b+tx*desloca), math.degrees(math.atan2(ty, tx))) for a, b, (tx, ty) in zip(x, y, t)]
def dentro(pol, passo, seed=1, margem=0, tremor=.25):
    """Malha triangular de pontos dentro de um polígono."""
    r = random.Random(seed); q = pol.buffer(-margem) if margem else pol; x0, y0, x1, y1 = pol.bounds; o = []; j = 0; y = y0
    while y < y1:
        x = x0+(passo/2 if j % 2 else 0)
        while x < x1:
            p = (x+r.uniform(-1, 1)*passo*tremor, y+r.uniform(-1, 1)*passo*tremor)
            if q.contains(Point(p)): o.append(p)
            x += passo
        y += passo*.87; j += 1
    return o
def tubo(pts, r0, r1=None):
    """Contorno fechado de um cordão que afina (cauda, dedo, perna)."""
    r1 = r0 if r1 is None else r1; c = np.array(curva(pts)); n = len(c); t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]+1e-6
    r = np.linspace(r0, r1, n)[:, None]; nn = np.stack([-t[:, 1], t[:, 0]], 1); k = max(1, n//9); i = list(range(0, n-1, k))+[n-1]
    a, b = c+nn*r, c-nn*r; return [tuple(v) for v in a[i]]+[tuple(c[-1]+t[-1]*r1)]+[tuple(v) for v in b[i][::-1]]+[tuple(c[0]-t[0]*r0)]
