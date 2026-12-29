"""As doze cenas do rolo, 620 x 446, em três estados: água (fechado), meia tinta (aberto) e tinta cheia (pintado).
Vermelho só na consulta e em quem é vizinho dela."""
import sys, os
from concurrent.futures import ProcessPoolExecutor
from starling_arte import *
IMG = os.path.join(os.path.dirname(__file__), '..', '..', 'img')
def morro(s, L, y1, t, seed): s.mancha([(L[0][0], y1)]+L+[(L[-1][0], y1)], t, 1.2, 3, .35, (90, 1.35, .0), borda=.14, seed=seed)
def chao(s, y=404, x0=60, x1=560, t=.45, w=20): s.traco([(x0,y,.4),((x0+x1)/2,y-8,1),(x1,y+2,.3)], w, t, .5, 1.5)
def capim(s, x, y, n, alt, seed, t=1.2, w=5):
    r = random.Random(seed)
    for i in range(n): a = r.uniform(-.5, .5); b = alt*r.uniform(.5, 1); X = x+r.uniform(-1, 1)*n*3.2; s.traco([(X,y,.9),(X+a*b*.3,y-b*.55,.8),(X+a*b,y-b,.05)], w*r.uniform(.6, 1.1), t*r.uniform(.5, 1), .2, .3)
def P(s, x, y, r=5, v=False, t=1.9): s.mancha([(x-r,y),(x,y-r),(x+r,y),(x,y+r)], t, .4, .8, .3, borda=.3, verm=v, modo='max')
def pincel(s, x, y, a, e=1.):
    """Pincel com a ponta em (x, y), cabo subindo no ângulo a (graus)."""
    c, n = math.cos(math.radians(a)), math.sin(math.radians(a)); p = lambda d, l: (x+c*d*e-n*l*e, y+n*d*e+c*l*e)
    s.mancha([p(0,0)+(1,), p(18,-8), p(40,-10), p(58,-6), p(58,6), p(40,10), p(18,8)], 1.9, .5, .8, .3, borda=.2); s.traco([p(60,0)+(1,), p(130,0)+(1,), p(215,0)+(.8,)], 11*e, .75, .15, .3); s.traco([p(58,0)+(1,), p(74,0)+(1,)], 15*e, 1.5, 0, .3); s.traco([p(80,3)+(.5,), p(210,3)+(.5,)], 4*e, 1.1, .3, .2)
def tinteiro(s, x, y, e=1.):
    q = lambda L: tr(L, x, y, e); s.mancha(q([(-70,-10),(-40,-26),(40,-26),(70,-10),(72,12),(40,28),(-40,28),(-72,12)]), 1.25, .8, 1.5, .4, borda=.4); s.reserva(g(el(0,-3,50,14), x, y, e), .45, .8); s.mancha(q([(-38,-4),(-10,-13),(34,-8),(40,2),(8,9),(-30,6)]), 1.9, .8, 1.5, .2, borda=.2)
def linha(s, a, b, v=False, w=3.4, t=1.4, seco=.25): s.traco([a+(1,), ((a[0]+b[0])/2,(a[1]+b[1])/2,.8), b+(.9,)], w, t, seco, .2, verm=v)
def c1(s):
    s.traco([(70,318,.9),(150,262,1.15),(270,236,1),(372,196,.9),(470,132,.5)], 78, 1.8, .62, .8, seed=5); pincel(s, 474, 128, -38, .62); passaro(s, 236, 176, 1.5); tinteiro(s, 470, 356, .95); [P(s, a, b, r, t=1.2) for a, b, r in ((96,372,5),(120,388,3),(330,300,4),(352,312,2.5))]
def c2(s):
    morro(s, [(60,400),(180,340),(320,374),(460,326),(580,396)], 432, .34, 3); s.traco([(20,330,.5),(170,306,1),(330,318,.9),(480,292,.7),(600,270,.2)], 17, 1.4, .45, .5); s.traco([(560,280,.6),(574,240,.5),(572,200,.2)], 8, 1.2, .4, .4)
    passaro(s, 132, 250, 2.3, vira=-1); passaro(s, 478, 234, 2.3, verm=True); A, B = (196,232), (414,216); s.traco([A+(1,), (305,240,.9), B+(1,)], 5, 1.6, .15, .3)
    for i in range(1, 9): u = i/9; X = A[0]+(B[0]-A[0])*u; Y = A[1]+(B[1]-A[1])*u+16*4*u*(1-u); h = 13 if i in (3, 6) else 8; s.traco([(X,Y-h,1),(X,Y+h,1)], 3.6, 1.5, 0, .2)
    B_ = bando(lambda X, Y: .5+0*X, 9, 180, 50, 460, 140, 6, (7, 11), lambda x, y: -20, (.35, .7)); s.risca(''.join(ave(*b) for b in B_), 1.4, .3)
def c3(s):
    s.mancha([(110,352),(200,330),(306,350),(310,392),(204,374),(100,396)], .10, .8, 1, .3, borda=1.2); s.mancha([(314,350),(420,330),(512,352),(522,396),(416,374),(312,392)], .10, .8, 1, .3, borda=1.2); s.traco([(96,398,.7),(204,378,1),(310,396,1),(418,378,1),(526,398,.7)], 7, 1.6, .25, .4)
    for i in range(3): s.traco([(138+i*3,350+i*11,1),(196,341+i*11,.8),(276,352+i*10,.5)], 4, .9, .35, .3); s.traco([(344,352+i*10,1),(420,341+i*11,.8),(484-i*20,350+i*11,.5)], 4, .9, .35, .3)
    for cx, cy, n, sd in ((150,130,60,1),(320,84,60,2),(490,146,60,3)):
        B = bando(lambda X, Y: np.exp(-(((X-cx)/44)**2+((Y-cy)/27)**2)), n, cx-110, cy-70, cx+110, cy+70, sd, (4.5, 8.5), lambda x, y: -22, (.55, 1)); s.risca(''.join(ave(*b) for b in B if not (sd == 2 and math.hypot(b[0]-cx, b[1]-cy) < 24)), 1.8, .2)
    s.risca(ave(320, 84, 17, -20, 1, asa=.5), 2, .2, True); C = bando(lambda X, Y: np.exp(-((X-310-(310-Y)*.0)/(30+(330-Y)*.5))**2)*.7, 34, 200, 180, 430, 326, 8, (3.5, 6.5), lambda x, y: -75, (.4, .85)); s.risca(''.join(ave(*b) for b in C), 1.5, .2)
def c4(s):
    morro(s, [(40,330),(120,250),(180,150),(214,92),(256,150),(310,236),(400,320)], 372, .75, 2); morro(s, [(300,340),(380,240),(430,186),(470,222),(530,300),(600,350)], 372, .42, 5)
    for y, t, a in ((300,.16,0),(336,.13,40),(268,.08,-30)): s.mancha([(40+a,y-10),(210+a,y-18),(420+a,y-12),(570+a,y-4),(540+a,y+14),(300+a,y+10),(70+a,y+14)], t, 9, 5, .4, borda=0)
    s.reserva(''.join(el(x, y, a, b) for x, y, a, b in ((190,262,120,15),(420,292,130,14),(300,338,220,16))), .6, 9)
    B = bando(lambda X, Y: .5+0*X, 60, 60, 60, 580, 330, 4, (6, 9), lambda x, y: -20, (.18, .4)); s.risca(''.join(ave(*b) for b in B), 1.5, .5); passaro(s, 316, 366, 1.6); chao(s, 404, 220, 410, .8, 15)
def c5(s):
    X = [(70,150),(190,112),(310,152),(430,112),(550,150)]; a = 216
    for i, (p, q) in enumerate(zip(X, X[1:])): s.mancha([p+(1,), q+(1,), (q[0],q[1]+a,1), (p[0],p[1]+a,1)], (.34,.06)[i % 2], .5, 1, .4, (0,.6,1.2), borda=.4)
    s.risca(Lx([p+(1,) for p in X]+[(u,v+a,1) for u, v in X[::-1]], '#000', 5, fechada=True, n=2)+''.join(Lx([p+(1,),(p[0],p[1]+a,1)], '#000', 4, n=2) for p in X[1:-1]), 1.7, .5)
    s.traco([(82,300,.3),(180,240,1),(300,268,1),(420,214,1),(540,238,.4)], 22, .9, .55, .8); s.traco([(200,250,.7),(232,206,.6),(250,176,.2)], 8, 1.2, .3, .4)
    s.risca(''.join(ave(*b) for b in ((262,196,8,-20,1),(292,184,7,-15,1),(336,190,8,-24,1),(372,170,7,-18,1),(404,160,8,-20,1),(456,166,7,-18,1),(500,158,7,-16,1))), 1.7, .3); passaro(s, 150, 214, 1.1); chao(s, 392, 60, 560, .3, 16)
def c6(s):
    s.mancha([(332,68,1),(561,56,1),(567,332,1),(333,342,1)], .07, 1, 2, .3, borda=.9); s.risca(Lx([(330,66,1),(562,54,1),(568,334,1),(332,344,1)], '#000', 5, fechada=True, n=2)+Lx([(446,62,1),(450,338,1)], '#000', 2.5, n=2)+Lx([(330,198,1),(566,192,1)], '#000', 2.5, n=2), 1.3, .4)
    passaro(s, 448, 206, 3.0, .42); s.reserva(Lx([(446,62,1),(450,338,1)], '#000', 1), .2, .2); passaro(s, 236, 292, 1.7)
    s.mancha([(60,268),(84,232),(116,232),(140,268),(132,316),(68,316)], .13, .7, 1, .3, borda=1.3); s.mancha([(92,296),(88,278),(100,256),(110,278),(108,296)], .8, 1.5, 1, .3); s.traco([(72,320,1),(128,320,1)], 9, 1.6, .1, .3); s.traco([(82,230,1),(118,230,1)], 8, 1.6, .1, .3); s.traco([(84,228,.6),(100,200,.7),(116,228,.6)], 4, 1.4, .1, .2)
    for a, b in (((146,254),(196,236)),((150,282),(200,284)),((276,232),(326,204)),((280,290),(328,300))): s.traco([a+(.4,), b+(.9,)], 4, .5, .4, .6)
    chao(s, 340, 40, 330, .8, 15); chao(s, 372, 90, 590, .28, 22)
def c7(s):
    A, B, C = (128,310), (300,84), (498,290)
    for p in (A, B, C): s.traco([(p[0],p[1]+(12 if p is B else 20),.9),(p[0]+3,p[1]+(80 if p is not B else 300)*.6,1),(p[0]-1,(404 if p is not B else 396),1)], 9, 1.3, .3, .4)
    linha(s, (152,282), (286,110), w=5, t=1.5); linha(s, (320,108), (478,268), w=5, t=.7); linha(s, (156,300), (470,286), w=5, t=1.5); passaro(s, 128, 292, 1.35); passaro(s, 300, 64, 1.35); passaro(s, 500, 272, 1.35, vira=-1, verm=True); chao(s, 410, 60, 570, .5, 20); capim(s, 110, 410, 6, 70, 3, .9); capim(s, 520, 410, 6, 60, 5, .8); morro(s, [(200,390),(280,350),(380,372),(470,344),(560,388)], 408, .2, 9)
def c8(s):
    for L, t, w in (([(306,40,.4),(322,130,1),(296,210,1),(200,268,.9),(70,310,.3)],.5,24),([(298,214,.9),(400,262,1),(470,330,.8),(520,410,.3)],.5,22),([(314,120,.8),(420,130,.9),(560,96,.3)],.45,18)): s.traco(L, w, t, .45, 2)
    for i, (cx, cy, n) in enumerate(((160,130,16),(470,200,16),(280,350,16),(450,56,9))):
        for a, b in dentro(poli([(cx-88,cy),(cx-30,cy-56*(.6 if n < 10 else 1)),(cx+60,cy-44*(.6 if n < 10 else 1)),(cx+88,cy+10),(cx+20,cy+56*(.5 if n < 10 else 1)),(cx-60,cy+44*(.5 if n < 10 else 1))]), 37, i+3, 6, .3)[:n]:
            if math.hypot(a-cx, b-cy) > 44: s.risca(ave(a, b, 9, -20+i*30, .95), 1.8, .2)
        if i == 1: passaro(s, cx-4, cy-4, 1.15, verm=True)
        else: passaro(s, cx, cy, 1.05)
def c9(s):
    V = [(96,356),(196,300),(252,196),(356,232),(420,130),(520,96)]
    morro(s, [(40,410),(170,360),(330,390),(480,340),(600,400)], 436, .3, 4)
    for a, b in zip(V, V[1:]): s.traco([a+(1,), ((a[0]+b[0])/2,(a[1]+b[1])/2-16,.75), b+(.9,)], 7, 1.6, .3, .4)
    ex = [(120,210),(330,110),(300,330),(440,300),(510,212),(200,96),(560,320)]
    for i, j in ((1,0),(2,5),(3,2),(3,3),(4,1),(4,4),(3,4)): s.traco([V[i]+(.6,), ex[j]+(.5,)], 3.4, .5, .3, .4)
    for a, b in ex: s.risca(ave(a, b, 12, -25, .8), 1.2, .3)
    for a, b in V[1:-1]: P(s, a, b, 9)
    passaro(s, 92, 334, 1.35); passaro(s, 524, 74, 1.4, vira=-1, verm=True)
def c10(s):
    for i, (x, t) in enumerate(((110,2.1),(212,1.1),(314,.55),(416,.26),(512,.11))): s.mancha([(x-40,140),(x-22,100),(x+20,98),(x+42,136),(x+26,178),(x-20,180)], t, 1.2, 4, .35, borda=1.1 if t < .5 else .3)
    tinteiro(s, 160, 330, 1.25); pincel(s, 268, 300, -22, .95); passaro(s, 480, 330, 1.7, vira=-1); s.mancha([(90,366),(260,378),(420,384),(540,380),(530,396),(300,400),(100,390)], .12, 5, 4, .4, borda=0)
def c11(s):
    s.traco([(24,344,1),(160,290,1),(300,246,.9),(440,184,.7),(596,96,.3)], 18, 1.7, .4, .5)
    galhos = [((120,304),(100,236),(112,170)), ((262,258),(268,186),(300,122)), ((398,204),(392,130),(424,66)), ((500,154),(492,96),(516,44))]
    for L in galhos: s.traco([p+(w,) for p, w in zip(L, (.9,.7,.25))], 8, 1.5, .3, .4)
    for x, y in ((112,166),(80,206),(142,214),(76,258),(144,262),(64,304)):
        s.traco([(105 if y < 300 else 80, y+18, .5), (x, y, .4)], 4, 1.1, .2, .3)
        for k in range(5): a = k*1.257+x; u, v = x+11*math.cos(a), y+11*math.sin(a); s.reserva(el(u, v, 9, 9), .9, .4); s.mancha([(u-9,v),(u,v-9),(u+9,v),(u,v+9)], .20, .5, .8, .3, borda=1.1)
        P(s, x, y, 3.2)
    fol = lambda x, y, a, t, w=22, L=46: s.traco([(x,y,.15),(x+L*.45*math.cos(math.radians(a)),y+L*.45*math.sin(math.radians(a)),1),(x+L*math.cos(math.radians(a)),y+L*math.sin(math.radians(a)),.08)], w, t, .15, .5)
    for (x, y, a) in ((300,124,-70),(296,134,-20),(284,150,-150),(276,172,-15),(270,184,-165),(268,212,-20),(266,222,-160)): fol(x, y, a, 1.8)
    for (x, y, a) in ((424,68,-60),(410,96,20),(396,128,-160),(393,150,30)): fol(x, y, a, .62)
    for x, y, a in ((372,268,20),(424,318,-15),(330,330,40),(468,262,65),(392,372,8)): fol(x, y, a, .5, 18, 36)
    s.risca(''.join(el(x, y, 3.4, 3.4) for x, y in ((520,84),(556,60),(470,60),(540,190),(568,226),(520,250),(556,290),(500,320),(572,350),(478,220))), .5, .5); passaro(s, 196, 236, 1.5); s.traco([(484,146,.4),(530,122,1),(584,98,.4)], 9, .12, .2, 1)
    chao(s, 412, 90, 570, .3, 18)
def c12(s):
    qx, qy = 330, 250
    f = lambda X, Y: np.exp(-((Y-(150+58*np.sin((X-110)/88.)))/(20+24*np.exp(-((X-210)/90.)**2)+20*np.exp(-((X-470)/70.)**2)))**2)*suave(40, 120, X)*(1-suave(540, 600, X))
    B = [b for b in bando(f, 900, 30, 30, 600, 320, 5, (3.4, 7.4), lambda x, y: math.degrees(math.atan2(58/88*math.cos((x-110)/88.), 1))+180, (.35, 1)) if math.hypot(b[0]-qx, b[1]-qy) > 82]; s.risca(''.join(ave(*b) for b in B), 1.8, .25)
    v = [(qx+D*math.cos(math.radians(a)), qy+D*math.sin(math.radians(a))) for a, D in ((-170,62),(-140,64),(-108,58),(-75,60),(-42,64),(-10,60),(28,56))]
    for x, y in v: k = .30; s.risca(f'<path d="M{qx+(x-qx)*.38:.1f} {qy+(y-qy)*.38:.1f}L{qx+(x-qx)*.80:.1f} {qy+(y-qy)*.80:.1f}" stroke="#000" stroke-width="2"/>', .9, .2, True)
    s.risca(''.join(ave(x, y, 9.5, 190+i*13, 1, asa=.4) for i, (x, y) in enumerate(v))+ave(qx, qy, 18, 200, 1, asa=.6), 2, .15, True)
    morro(s, [(20,400),(140,360),(270,384),(410,350),(520,376),(610,356)], 432, .35, 4); capim(s, 90, 420, 8, 120, 5, 1.3, 7); capim(s, 540, 420, 7, 100, 8, 1.1, 6)
CENAS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
def moldura_viva(s, m=26):
    """Nada termina em linha reta na borda: a tinta se esvai no papel."""
    yy, xx = np.mgrid[0:s.H, 0:s.W]/s.k; d_ = np.minimum.reduce([xx, yy, s.w-xx, s.h-yy]); return suave(2, m, d_+(ruido((s.H, s.W), 30*s.k, 9, 3)-.5)*14)
def salva(s, nome, w, h, q=80, pasta=IMG):
    r_, al = s.seca(alfa=True); grava(r_, f'{pasta}/{nome}.webp', al, q, (w, h))
def cena(n):
    s = Papel(620, 446, 1.5, None, 20+n); CENAS[n-1](s); m = moldura_viva(s); s.D *= m; s.R *= m; D, R = s.D.copy(), s.R.copy()
    salva(s, f'cena-{n:02}-pronto', 620, 446)
    s.D = D*.5; s.R = R*.0+0; s.D += R*.28; salva(s, f'cena-{n:02}-traco', 620, 446)
    T = np.clip(D+R, 0, 1.2); G = nd.gaussian_gradient_magnitude(nd.gaussian_filter(T, 1.2), 1.3); s.D = np.clip(G*1.8, 0, .55)+T*.09; s.R = R*0; salva(s, f'cena-{n:02}-tracejado', 620, 446)
    return n
if __name__ == '__main__':
    q = [int(a) for a in sys.argv[1:]] or range(1, 13)
    with ProcessPoolExecutor(4) as ex: print(*ex.map(cena, q))
