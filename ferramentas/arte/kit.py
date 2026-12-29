"""Base das ementas da próxima leva: desenho chapado em SVG -> imagem -> material próprio de cada curso -> WebP."""
import numpy as np, io, os
from PIL import Image
import resvg_py
from scipy import ndimage as nd
from scipy.spatial import cKDTree
def svg(w, h, miolo, vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">{miolo}</svg>'
def raster(w, h, miolo, esc=2, vb=None):
    """RGBA em ponto flutuante 0..1, sem alfa pré-multiplicado."""
    W, H = round(w*esc), round(h*esc)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{vb or f"0 0 {w} {h}"}">{miolo}</svg>'
    b = bytes(resvg_py.svg_to_bytes(svg_string=s))
    return np.asarray(Image.open(io.BytesIO(b)).convert('RGBA')).astype(np.float32)/255
def hexa(c): c = c.lstrip('#'); return np.array([int(c[i:i+2], 16) for i in (0, 2, 4)], np.float32)/255
def ruido(sh, esc, seed=0, oit=4):
    """Ruído suave 0..1, com várias oitavas."""
    r = np.random.default_rng(seed); o = np.zeros(sh, np.float32); a = 1; t = 0
    for _ in range(oit):
        g = r.random((max(2, int(sh[0]/esc)+3), max(2, int(sh[1]/esc)+3))).astype(np.float32)
        yy, xx = np.mgrid[0:sh[0], 0:sh[1]].astype(np.float32)
        o += a*nd.map_coordinates(g, [yy/esc, xx/esc], order=3, mode='nearest'); t += a; a *= .5; esc = max(1.2, esc/2)
    o /= t; return (o-o.min())/(o.max()-o.min()+1e-9)
def entorta(img, amp, esc, seed=0):
    """Desloca a imagem com ruído: a mão não faz linha perfeita."""
    h, w = img.shape[:2]; dy = (ruido((h, w), esc, seed, 3)-.5)*2*amp; dx = (ruido((h, w), esc, seed+1, 3)-.5)*2*amp
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    if img.ndim == 2: return nd.map_coordinates(img, [yy+dy, xx+dx], order=1, mode='nearest')
    return np.stack([nd.map_coordinates(img[..., k], [yy+dy, xx+dx], order=1, mode='nearest') for k in range(img.shape[2])], -1)
def suave(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def mistura(a, b, m): return a*(1-m[..., None]) + b*m[..., None]
def grava(rgb, arq, alfa=None, q=84, tam=None):
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    x = np.clip(rgb, 0, 1)
    if alfa is not None: x = np.dstack([x, np.clip(alfa, 0, 1)])
    im = Image.fromarray((x*255+.5).astype(np.uint8))
    if tam: im = im.resize(tam, Image.LANCZOS)
    im.save(arq, **({'quality': q, 'method': 5} if arq.endswith('webp') else {}))
    return im
def folha(arqs, saida, col=4, lado=360, fundo=(238, 232, 220)):
    """Prancha para conferir."""
    ims = [Image.open(a).convert('RGBA') for a in arqs]; lin = -(-len(ims)//col)
    p = Image.new('RGBA', (col*lado, lin*lado), fundo+(255,))
    for i, m in enumerate(ims):
        m.thumbnail((lado-12, lado-12)); p.alpha_composite(m, ((i % col)*lado+(lado-m.width)//2, (i//col)*lado+(lado-m.height)//2))
    p.convert('RGB').save(saida)
