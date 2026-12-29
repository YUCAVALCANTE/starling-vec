"""Personagens, retratos, selos, ícones da mesa, caixas de nove fatias, varetas do rolo, papel e paisagens dos quatro atos."""
import sys, os
from concurrent.futures import ProcessPoolExecutor
from cenas import *
from cenas import P as ponto
RET = {'starling': (8, 38, 200), 'garca': (118, 0, 190), 'tico': (170, 20, 150)}
def limpa(s, m): s.D *= m; s.R *= m
def corpo(q):
    c = q if q in ('normal', 'pisca', 'feliz', 'preocupa') else None
    if c: s = Papel(480, 460, 1.5, (-10, 0, 480, 460), 3); starling(s, 20, 10, 1.0, True, c); limpa(s, moldura_viva2(s)); salva(s, 'starling'+('' if c == 'normal' else '-'+c), 480, 460, 86)
    if q == 'garca': s = Papel(340, 440, 1.5, None, 7); s.traco([(20,418,.5),(160,408,1),(330,420,.3)], 20, .5, .5, 1.5); garca(s, 20, 14, .98); capim(s, 300, 424, 5, 110, 6, 1.1, 6); salva(s, 'garca', 340, 440, 86)
    if q == 'tico': s = Papel(380, 400, 1.5, None, 7); andorinha(s, 40, 62, .98); salva(s, 'tico', 380, 400, 86)
def moldura_viva2(s):
    yy, xx = np.mgrid[0:s.H, 0:s.W]/s.k; return suave(0, 26, np.minimum(xx, s.w-xx))
def retrato(a):
    q, c = a; x, y, l = {'starling': (0, 26, 200), 'garca': (150, 14, 176), 'tico': (176, 22, 156)}[q]
    s = Papel(200, 200, 2, (x, y, l, l), 5); cx, cy, r = x+l/2, y+l/2, l/2
    s.mancha([(cx+r*.93*math.cos(k*.785+.2)*(1+.03*(k % 3)), cy+r*.93*math.sin(k*.785+.2)*(1+.03*(k % 2))) for k in range(8)], .13, 3, 4, .5, borda=.6)
    if q == 'starling': starling(s, 14, 4, .92, False, c or 'normal')
    if q == 'garca': garca(s, 24, 14, 1.0)
    if q == 'tico': andorinha(s, 0, 0, 1.)
    yy, xx = np.mgrid[0:s.H, 0:s.W]/s.k; limpa(s, 1-suave(r*.93, r*.99, np.hypot(xx-r, yy-r))); salva(s, f'retrato-{q}'+(f'-{c}' if c else ''), 200, 200, 88)
# caixas: contornos de pincel, cada estado tem um gesto próprio (a cor não decide nada)
def retang(s, b, w, t, seco, falhas=(), jit=2.):
    W, H = 200, 120; r = np.random.default_rng(int(b*7+w*10)); j = lambda: r.normal(0, jit*.35)
    L = [[(b-3,b+j(),.8),(W*.35,b+j(),1),(W*.7,b+j(),.95),(W-b+2,b+j(),.8)], [(W-b+j(),b-3,.8),(W-b+j(),H*.5,1),(W-b+j(),H-b+2,.9)], [(W-b+3,H-b+j(),.8),(W*.6,H-b+j(),1),(W*.3,H-b+j(),.95),(b-2,H-b+j(),.7)], [(b+j(),H-b+3,.9),(b+j(),H*.5,1),(b+j(),b-2,.7)]]
    for i, q in enumerate(L): s.traco(q, w, t, seco, .2)
def caixa(n):
    s = Papel(200, 120, 2, None, 6); b = 8
    if n == 'cx-linha': retang(s, b, 2.6, 1.0, .12)
    if n == 'cx-forte': retang(s, b, 5.5, 1.9, .2)
    if n == 'cx-certa': retang(s, b-2, 5.5, 1.9, .05); retang(s, b+7, 1.8, 1.4, 0)
    if n == 'cx-errada':
        for q in ([(6,8),(194,8)], [(192,6),(192,114)], [(194,112),(6,112)], [(8,114),(8,6)]):
            (x0, y0), (x1, y1) = q; L_ = math.hypot(x1-x0, y1-y0); k = 9 if L_ > 150 else 5
            for i in range(k): u, v = (i+.14)/k, (i+.80)/k; s.traco([(x0+(x1-x0)*u,y0+(y1-y0)*u,1),(x0+(x1-x0)*v,y0+(y1-y0)*v,.8)], 5, 1.7, .15, .2)
    if n == 'cx-pontos': s.risca(''.join(el(x, y, 2, 2) for x in np.linspace(8, 192, 25) for y in (8, 112))+''.join(el(x, y, 2, 2) for y in np.linspace(8, 112, 14)[1:-1] for x in (8, 192)), 1.3, .3)
    if n == 'btn-tinta':
        for i in range(6): y = 14+i*18.4; s.traco([(13+3*(i % 2),y,1),(70,y-.8,1),(140,y+.6,1),(184-4*((i+1) % 2),y,1)], 26, 2.2, .06, .3)
        s.D = np.maximum(s.D, 1.7*suave(6, 9, np.minimum.reduce([(np.mgrid[0:s.H, 0:s.W]/s.k)[1], 200-(np.mgrid[0:s.H, 0:s.W]/s.k)[1], (np.mgrid[0:s.H, 0:s.W]/s.k)[0], 120-(np.mgrid[0:s.H, 0:s.W]/s.k)[0]])))
    if n == 'btn-linha': retang(s, 7, 4.2, 1.7, .3); s.D += .05*suave(6, 9, np.minimum.reduce([(np.mgrid[0:s.H, 0:s.W]/s.k)[1], 200-(np.mgrid[0:s.H, 0:s.W]/s.k)[1], (np.mgrid[0:s.H, 0:s.W]/s.k)[0], 120-(np.mgrid[0:s.H, 0:s.W]/s.k)[0]]))
    if n == 'btn-tinta':  # cor única, igual ao fundo do botão no CSS; só a borda é irregular
        a = np.clip(1-np.exp(-s.D*2.2), 0, 1); grava(np.ones((s.H, s.W, 3))*hexa('#1e1c1e'), f'{IMG}/{n}.webp', np.clip(a*1.12, 0, 1), 92, (400, 240)); return
    salva(s, n, 400, 240, 88)
def pincelada(_):
    """O botão cheio é uma pincelada só, cortada em entrada, meio e saída: as três fatias saem do mesmo desenho e se sobrepõem, sem fresta."""
    W, H, k = 300, 60, 4; h, w = H*k, W*k; yy, xx = np.mgrid[0:h, 0:w]/k; on = lambda sd, e: (np.interp(np.arange(w)/k, np.linspace(0, W, e), np.random.default_rng(sd).random(e))-.5)
    cima, baixo = 3.5+2.6*on(1, 26), H-3.8+2.6*on(2, 22); cx = 21; r_ = 27
    a = suave(-.5, .5, yy-cima)*suave(-.5, .5, baixo-yy); esq = np.where(xx < cx, np.hypot((xx-cx)/19.5, (yy-H/2+1)/27.5)-1-.05*np.sin(yy*.5), -1); a *= suave(-.03, .03, -esq)
    cer = nd.gaussian_filter1d(np.random.default_rng(5).random(h), 2.2*k/2); cer = (cer-cer.min())/(cer.max()-cer.min()); arco = 16*np.abs((np.arange(h)/k-H/2)/(H/2))**2.4; fim = W-3-arco-20*cer; a *= suave(-.7, .7, fim[:, None]-xx)
    fio = nd.gaussian_filter1d(np.random.default_rng(8).random(h), 1.1*k/2); fio = (fio-fio.min())/(fio.max()-fio.min()); a *= 1-suave(.60, .74, fio)[:, None]*suave(W-40, W-14, xx)*.9
    im = Image.fromarray((np.dstack([np.ones((h, w, 3))*hexa('#1e1c1e'), np.clip(a, 0, 1)])*255).astype(np.uint8)).resize((W*3, H*3), Image.LANCZOS)
    for n, x0, x1 in (('ini', 0, 40), ('meio', 40, 250), ('fim', 250, 300)): im.crop((x0*3, 0, x1*3, H*3)).save(f'{IMG}/btn-{n}.webp', lossless=True)
    s = Papel(240, 80, 2, None, 9); s.mancha([(5,6,1),(120,4),(235,6,1),(237,40),(235,74,1),(120,76),(5,75,1),(3,40)], 1.9, .5, 1.4, .45, borda=.25); s.reserva(Lx([(12,12,1),(228,11,1),(229,68,1),(11,69,1)], '#000', 1.6, fechada=True, n=2), .75, .3); salva(s, 'carimbo', 480, 160, 88)
def barra(n):
    """Uma barra do histograma: pincelada de baixo para cima, seca no topo. A tela mostra só o começo dela, na largura da barra."""
    s = Papel(60, 640, 2, None, 21+n); s.traco([(30,652,1),(29+n,330,1),(31-n,120,1),(30,7,.9)], 48, 1.25, .5, .6); salva(s, f'barra-{n}', 60, 640, 84)
def vareta(_):
    """A vareta de madeira que segura o rolo: três fatias na horizontal."""
    s = Papel(600, 44, 2, None, 4); y = 22
    s.traco([(14,y,1),(300,y,1),(586,y,1)], 20, 1.45, .10, .3); s.traco([(30,y-5,1),(300,y-5,1),(570,y-5,1)], 3, .5, .4, .3); s.traco([(30,y+6,1),(300,y+6.5,1),(570,y+6,1)], 4, .8, .3, .3)
    for x in (12, 588): s.mancha([(x-9,y-14),(x+9,y-14),(x+11,y),(x+9,y+14),(x-9,y+14),(x-11,y)], 2.1, .4, .8, .3, borda=.3)
    for x in (30, 570): s.traco([(x,y-11,1),(x,y+11,1)], 5, 1.8, 0, .2)
    salva(s, 'vareta', 1200, 88, 86)
def papel(_):
    H = W = 900
    def tile(esc, sd): n = ruido((H+200, W+200), esc, sd, 4); a = np.linspace(0, 1, 200)[:, None]; n = np.vstack([n[:200]*a+n[H:H+200]*(1-a), n[200:H]]); b = a.T; return np.hstack([n[:, :200]*b+n[:, W:W+200]*(1-b), n[:, 200:W]])
    f = (tile(9, 1)-.5)*.035+(tile(120, 2)-.5)*.05; im = hexa('#efe9da')*(1+f[..., None]); r = random.Random(3)
    fib = raster(W, H, ''.join(Lx([(x,y),(x+r.uniform(-30,30),y+r.uniform(-14,14)),(x+r.uniform(-60,60),y+r.uniform(-30,30))], '#8a7f68', r.uniform(.6,1.3), f'opacity="{r.uniform(.12,.4):.2f}"') for x, y in ((r.uniform(70,830), r.uniform(50,850)) for _ in range(110))), 1); grava(im*(1-fib[..., 3:]*.5)+fib[..., :3]*fib[..., 3:]*.5, f'{IMG}/papel.webp', q=72)
def ato(n):
    """O chão de cada parte: uma faixa comprida e diluída no pé do rolo, sem texto nem cena por cima."""
    W, H = 1240, 170; s = Papel(W, H, 1.3, None, 40+n)
    if n == 1:
        morro(s, [(-20,96),(220,60),(430,92),(680,50),(900,88),(1100,58),(1260,92)], 170, .16, 3); s.traco([(-20,140,.6),(500,126,1),(1260,140,.5)], 22, .4, .5, 3, seed=3); [capim(s, x, 140, 8, h_, x, .7, 6) for x, h_ in ((90,110),(660,56),(1150,120))]
    if n == 2: morro(s, [(-40,110),(140,50),(300,84),(430,40),(640,96),(800,46),(960,20),(1110,70),(1280,100)], 170, .3, 4); morro(s, [(-40,140),(220,96),(460,130),(720,100),(980,128),(1280,104)], 200, .3, 8)
    if n == 3:
        f = lambda X, Y: np.exp(-((Y-(72+26*np.sin(X/150.)))/(11+12*np.sin(X/97.)**2))**2)*suave(40, 200, X)*(1-suave(1040, 1200, X)); B = bando(f, 900, 30, 10, 1210, 130, 8, (3, 7), lambda x, y: math.degrees(math.atan2(26/150*math.cos(x/150.), 1)), (.3, .9)); s.risca(''.join(ave(*b) for b in B), .8, .4); s.traco([(-20,150,.4),(600,140,1),(1260,150,.4)], 18, .35, .5, 3)
    if n == 4:
        s.traco([(-20,146,.6),(640,136,1),(1260,146,.5)], 20, .4, .5, 3)
        for x, sg in ((120,1),(210,-1),(1040,1),(1130,-1)):
            haste = lambda y: x+sg*(6*(148-y)/62 if y > 86 else 6+12*(86-y)/52); s.traco([(x-26,150,.1),(x-8,143,.9),(x+10,143,.9),(x+28,150,.1)], 9, .7, .2, .6); capim(s, x, 148, 5, 24, x, .7, 5)
            s.traco([(x,148,1),(x+6*sg,86,.8),(x+18*sg,34,.4)], 8, .7, .2, .5)
            for j in range(4): y = 112-j*24; g_ = 1 if j % 2 else -1; u = haste(y); s.traco([(u-g_*2,y+1,.5),(u+g_*20,y-2,1),(u+g_*50,y+12,.05)], 13, .7, .2, .4)
    yy = np.mgrid[0:s.H, 0:s.W][0]/s.k; limpa(s, suave(0, 14, yy)*suave(0, 26, H-yy)); salva(s, f'ato-{n}', 1240, 170, 74)
# selos: carimbo quadrado de tinta, com o desenho em papel
def icone(s, n):
    """Desenho do selo em volta de 0,0 (raio 46), em SVG preto para virar reserva."""
    B = lambda *q: ''.join(ave(x, y, t, a, 1, asa=.5) for x, y, t, a in q); L_ = lambda p, w=5, **k: Lx(p, '#000', w, **k)
    est = lambda x, y, e: g(F([(-15,-10),(-9,-17),(0,-16),(9,-6),(26,20),(20,22),(8,16),(0,17),(-9,10),(-12,0)], '#000')+F([(-13,-13),(-28,-8,1),(-13,-6)], '#000')+L_([(-2,14),(-3,27)], 2.6)+L_([(5,14),(5,27)], 2.6), x, y, e)
    return {'primeira': L_([(-36,28),(-10,4),(12,-6),(38,-30)], 15)+el(-28, -22, 5), 'ato-1': L_([(-34,18),(-8,0),(34,-24)], 20)+L_([(-30,36),(30,36)], 5), 'ato-2': F([(-44,30),(-24,-8),(-12,-30,1),(4,-4),(18,12),(28,0),(44,30)], '#000')+L_([(-40,40),(40,40)], 4), 'ato-3': B((-20,-18,15,-20),(18,-26,13,-15),(2,8,18,-25),(-26,28,12,-20),(28,20,13,-20)), 'ato-4': F([(-34,-38,1),(34,-38,1),(34,38,1),(-34,38,1)], '#000'),
        'cacador': f'<circle cx="-6" cy="-8" r="24" fill="none" stroke="#000" stroke-width="7"/>'+L_([(12,10),(34,34)], 10)+B((-6,-8,12,-20)), 'provas': L_([(-30,4),(-10,26),(34,-26)], 11), 'transferir': L_([(-36,18),(-10,-18),(30,-10)], 7)+F([(20,-28,1),(44,-8,1),(16,6,1)], '#000')+el(-36, 20, 8), 'calibrado': L_([(0,-34),(0,30)], 6)+L_([(-34,-22),(34,-22)], 6)+F([(-46,2,1),(-22,2,1),(-34,16)], '#000')+F([(46,2,1),(22,2,1),(34,16)], '#000')+L_([(-34,-22),(-34,2)], 3)+L_([(34,-22),(34,2)], 3)+L_([(-16,34),(16,34)], 7),
        'revisao': L_([(-26,16),(-32,-8),(-12,-30),(16,-26),(30,-4)], 7)+F([(18,-10,1),(42,-8,1),(30,12,1)], '#000')+L_([(26,20),(6,34),(-18,28)], 7), 'sequencia': ''.join(F([(x,22),(x-9,8),(x,-26+abs(x)*.3,1),(x+9,8)], '#000') for x in (-28,0,28))+L_([(-40,34),(40,34)], 5), 'projeto': est(-2, -4, 1.45), 'oficina': L_([(-34,34),(4,-4)], 9)+F([(0,-10),(14,-34),(38,-38,1),(34,-14),(12,2)], '#000')+B((-24,-20,13,-20))}[n]
SELOS = 'primeira ato-1 ato-2 ato-3 ato-4 cacador provas transferir calibrado revisao sequencia projeto oficina'.split()
def selo(n):
    s = Papel(120, 120, 2, (-60, -60, 120, 120), 60+SELOS.index(n)); k = SELOS.index(n); v = [(-52,-50,1),(0,-53),(51,-51,1),(53,2),(51,52,1),(-2,53),(-51,50,1),(-53,-2)]
    if k in (0, 7, 9, 10): v = [(54*math.cos(a*.785), 54*math.sin(a*.785)) for a in range(8)]
    s.mancha(v, 1.8, .7, 1.8, .45, borda=.25)
    m = icone(s, n)
    if n == 'ato-4': s.reserva(m, .97, .2); s.risca(Lx([(-24,-24),(24,-24)], '#000', 4)+Lx([(-24,-6),(24,-6)], '#000', 4)+Lx([(-24,12),(8,12)], '#000', 4)+ave(18, 24, 9, -20, 1), 1.7, .2)
    else: s.reserva(m, .97, .2)
    if k not in (0, 7, 9, 10): s.reserva(Lx([(-45,-43,1),(44,-44,1),(44,44,1),(-44,43,1)], '#000', 1.6, fechada=True, n=2), .8, .3)
    os.makedirs(IMG+'/selos', exist_ok=True); salva(s, f'selos/{n}', 240, 240, 88)
def mesa(n):
    """Os seis objetos da mesa de estudo."""
    s = Papel(120, 120, 2, (-60, -60, 120, 120), 80)
    if n == 'diario': s.mancha([(-44,-30,1),(0,-22,1),(0,40,1),(-44,32,1)], .1, .4, .8, .3, borda=1); s.mancha([(44,-30,1),(0,-22,1),(0,40,1),(44,32,1)], .1, .4, .8, .3, borda=1); s.traco([(-46,32,.8),(-20,34,1),(0,41,1),(20,34,1),(46,32,.7)], 6, 1.8, .15, .3); s.traco([(-46,-30,.8),(-46,32,.8)], 3.5, 1.5, .1, .3); s.traco([(46,-30,.8),(46,32,.8)], 3.5, 1.5, .1, .3); s.traco([(0,-22,.8),(0,38,.8)], 3, 1.2, .1, .3); [s.traco([(-36,-12+i*12,1),(-10,-7+i*12,.5)], 4, 1.1, .3, .3) for i in range(3)]; s.risca(ave(20, 0, 11, -20, 1)+ave(30, 16, 7, -20, 1), 1.8, .2)
    if n == 'revisao':
        for i, (a, t) in enumerate(((-16,.10),(2,.10),(20,.06))): c, n_ = math.cos(math.radians(a)), math.sin(math.radians(a)); q = [(x*c-y*n_+i*7-7, x*n_+y*c) for x, y in ((-24,-36),(24,-36),(24,36),(-24,36))]; s.reserva(F([p+(1,) for p in q], '#000'), 1, .2); s.mancha([p+(1,) for p in q], t, .3, .8, .3, borda=.3); s.risca(Lx([p+(1,) for p in q], '#000', 3, fechada=True, n=2), 1.6, .3)
        s.risca(ave(8, 0, 19, 0, 1), 1.9, .2)
    if n == 'oficina': tinteiro(s, 0, 26, .62); pincel(s, -14, 16, -58, .32); pincel(s, 14, 18, -38, .25)
    if n == 'conquistas': s.mancha([(-24,-4,1),(24,-6,1),(26,42,1),(-25,43,1)], 1.8, .6, 1.4, .4, borda=.2); s.mancha([(-14,-8),(-12,-34),(0,-46),(12,-34),(14,-8)], .75, .5, 1, .3, borda=.4); s.reserva(ave(0, 20, 10, -20, 1), .95, .2); s.reserva(Lx([(-19,1,1),(20,0,1),(21,37,1),(-19,38,1)], '#000', 1.4, fechada=True, n=2), .8, .2)
    if n == 'estorninho': starling(s, -50, -48, .24, True)
    if n == 'certificado': s.mancha([(-30,-38,1),(30,-38,1),(30,36,1),(-30,36,1)], .07, .3, .8, .3, borda=.8); s.traco([(-42,-40,1),(42,-40,1)], 9, 1.8, .1, .3); s.traco([(-42,38,1),(42,38,1)], 9, 1.8, .1, .3); [s.traco([(-18,-20+i*11,1),(18-i*6,-20+i*11,.6)], 4, 1.1, .3, .3) for i in range(3)]; s.mancha([(6,12,1),(22,12,1),(22,28,1),(6,28,1)], 1.8, .4, .8, .3); s.reserva(ave(14, 20, 5.5, -20, 1), .9, .1)
    if n == 'estorninho': s.D *= 1
    os.makedirs(IMG+'/mesa', exist_ok=True); salva(s, f'mesa/{n}', 240, 240, 88)
def logo(_):
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype(os.environ.get('FONTE', '/tmp/ft/cg700.ttf'), 452); s = Papel(550, 130, 4, None, 5); i = Image.new('L', (s.W, s.H), 0); ImageDraw.Draw(i).text((40, 356), 'Starling.vec', font=f, fill=255, anchor='ls'); M = np.asarray(i, np.float32)/255
    print('logo', i.getbbox(), s.W); b = nd.gaussian_filter(entorta(M, 2.2, 26, 3), 1.6); s.D += b*(1.55+(ruido((s.H, s.W), 120, 4, 4)-.5)*1.5)+.35*np.clip(b-nd.gaussian_filter(b, 9), 0, 1); x0, _, x1, _ = i.getbbox()
    salva(s, 'logo', 1100, 260, 88)
def bando_(_):
    """O murmúrio da abertura: atravessa a página inteira, com a consulta e as sete vizinhas em vermelho."""
    W, H = 1500, 620; s = Papel(W, H, 1.2, None, 12); qx, qy = 905, 330
    morro(s, [(-60,560),(120,500),(300,600),(470,620),(690,606),(850,520),(1080,430),(1300,486),(1560,440)], 640, .17, 3); morro(s, [(-60,610),(240,620),(560,630),(740,606),(900,556),(1120,585),(1560,530)], 660, .2, 6)
    s.D *= suave(600, 800, (np.mgrid[0:s.H, 0:s.W]/s.k)[1])  # os morros começam à direita do texto
    c = lambda X: 84+20*np.sin((X-1000)/95.)+112*np.exp(-((X-880)/135.)**2)  # mergulha até a consulta e sobe, deixando o céu livre para o Starling
    f = lambda X, Y: np.exp(-((Y-c(X))/(24+20*np.exp(-((X-880)/120.)**2)+24*np.exp(-((X-1240)/150.)**2)+10*np.exp(-((X-720)/90.)**2)))**2)*suave(640, 780, X)*(1-suave(1430, 1500, X)*.8)
    ru = lambda a, b: math.degrees(math.atan2(float(c(a+2)-c(a-2)), 4))+180; livre = lambda B, d_: [b for b in B if math.hypot(b[0]-qx, b[1]-qy) > d_ and (b[0] > 790 or b[1] < 250) and not (b[0] > 960 and b[1] > 262)]
    s.risca(''.join(ave(*b) for b in livre(bando(f, 2100, 640, 10, 1500, 480, 3, (3, 6), ru, (.18, .5)), 104)), 1.1, .5); s.risca(''.join(ave(*b) for b in livre(bando(lambda a, b: f(a, b)**1.6, 1150, 660, 10, 1500, 480, 9, (5, 10), ru, (.6, 1))+bando(lambda a, b: .4*(b < 440), 55, 700, 20, 1480, 440, 4, (4, 7.5), ru, (.4, .8)), 108)), 1.9, .25)
    v = [(qx+D*math.cos(math.radians(a)), qy+D*math.sin(math.radians(a))) for a, D in ((-172,76),(-146,92),(-120,72),(-94,94),(-68,72),(-42,92),(-14,76))]
    s.risca(''.join(f'<path d="M{qx+(x-qx)*.36:.1f} {qy+(y-qy)*.36:.1f}L{qx+(x-qx)*.82:.1f} {qy+(y-qy)*.82:.1f}" stroke="#000" stroke-width="1.8"/>' for x, y in v), .9, .2, True); s.reserva(''.join(el(x, y, 11, 9) for x, y in v), 1, .3)
    s.risca(''.join(ave(x, y, 11, 196+(i*37) % 40-20, 1, asa=.35+.1*(i % 4)) for i, (x, y) in enumerate(v))+ave(qx, qy, 20, 200, 1, asa=.62), 2, .15, True)
    yy, xx = np.mgrid[0:s.H, 0:s.W]/s.k; limpa(s, suave(0, 60, xx)*suave(0, 60, W-xx)*suave(0, 40, H-yy)); salva(s, 'bando', W, H, 78)
def og(_):
    from PIL import ImageDraw, ImageFont; W, H = 1200, 630; im = Image.new('RGB', (W, H), '#f3eddf'); p = Image.open(f'{IMG}/papel.webp').convert('RGB')
    for x in range(0, W, p.width):
        for y in range(0, H, p.height): im.paste(p, (x, y))
    def cola(n, w, x, y): i = Image.open(f'{IMG}/{n}.webp').convert('RGBA'); i = i.resize((w, round(i.height*w/i.width)), Image.LANCZOS); im.paste(i, (x, y), i)
    cola('bando', 1340, -104, 34); cola('starling', 430, 745, 205); cola('logo', 440, 56, 150); D_ = ImageDraw.Draw(im); f = ImageFont.truetype(os.environ.get('FONTE_TX', '/tmp/ft/fig500.ttf'), 34)
    for i, l_ in enumerate(('Um jogo para aprender', 'bancos de dados vetoriais')): D_.text((66, 290+i*44), l_, font=f, fill='#1e1c1e')
    im.save(f'{IMG}/og.jpg', quality=86, optimize=True)
def icones(_):
    s = Papel(232, 232, 4.5, (0, 28, 232, 232), 3); starling(s, 14, 0, 1.0, False); r_, al = s.seca(alfa=True); c = hexa('#f6f3ea')*(1-al[..., None])+r_*al[..., None]; im = Image.fromarray((np.clip(c, 0, 1)*255).astype(np.uint8))
    for n, t in (('icone-512', 512), ('icone-192', 192), ('apple-touch-icon', 180), ('favicon-32', 32)): im.resize((t, t), Image.LANCZOS).save(f'{IMG}/{n}.png', optimize=True)
T = {'barra': (barra, [0, 1, 2]), 'pincelada': (pincelada, [0]), 'corpo': (corpo, ['normal', 'pisca', 'feliz', 'preocupa', 'garca', 'tico']), 'retrato': (retrato, [('starling', ''), ('starling', 'feliz'), ('starling', 'preocupa'), ('garca', ''), ('tico', '')]), 'caixa': (caixa, ['cx-linha', 'cx-forte', 'cx-certa', 'cx-errada', 'cx-pontos', 'btn-linha']), 'vareta': (vareta, [0]), 'papel': (papel, [0]), 'ato': (ato, [1, 2, 3, 4]), 'selo': (selo, SELOS), 'mesa': (mesa, 'diario revisao oficina conquistas estorninho certificado'.split()), 'logo': (logo, [0]), 'icones': (icones, [0]), 'bando': (bando_, [0]), 'og': (og, [0])}
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex:
        F_ = [ex.submit(T[k][0], a) for k in (sys.argv[1:] or [k for k in T if k != 'og']) for a in T[k][1]]; [f.result() for f in F_]
    if not sys.argv[1:]: og(0)
