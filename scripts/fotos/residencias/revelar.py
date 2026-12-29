"""Revelação: do EXR linear (3 grupos de luz) para as camadas que se somam com mix-blend-mode: screen."""
import os, sys, json, numpy as np, OpenEXR, cv2
from PIL import Image, ImageFilter
def ler(p):
    out = {}
    for parte in OpenEXR.File(p).parts:
        for k, v in parte.channels.items():
            k = k if k in ('base', 'luz', 'cena') else parte.name()
            if k in ('base', 'luz', 'cena'): out[k] = np.maximum(np.nan_to_num(v.pixels[..., :3].astype(np.float32)), 0)
    return out
def brilho(a, q=.05):           # halo suave nas fontes de luz, em luz linear
    h, w = a.shape[:2]; s = w / 1600; b = sum(cv2.GaussianBlur(np.minimum(a, 12), (0, 0), k * s) * p for k, p in ((4, .5), (18, .3), (60, .2))); return a * (1 - q) + b * q
def curva(x, a=1.18, meio=.18):
    m = x.mean(-1, keepdims=True); x = x * .93 + m * .07; b = meio ** a * (1 / meio - 1); y = x ** a; y = y / (y + b); y = np.minimum(1, y * 1.03)
    return np.where(y <= .0031308, y * 12.92, 1.055 * np.maximum(y, 1e-8) ** (1 / 2.4) - .055)
def camadas(exr, ganhos, nitidez=.35):
    """ganhos: {'base': 1.0 ou (r,g,b), ...}. Devolve as camadas em ponto flutuante e a soma."""
    e = ler(exr); g = {k: brilho(e[k]) * np.float32(ganhos.get(k, 1.)) * np.array((1, 1, 1) if k == 'base' else (.95, 1, 1.09), np.float32) for k in e}
    ac = g['base'] * 0; T = []
    for k in ('base', 'luz', 'cena'): ac = ac + g[k]; T.append(curva(ac))
    if nitidez:
        s = T[2].shape[1] / 1600; nt = []
        for t in T: nt.append(np.clip(t + nitidez * (t - cv2.GaussianBlur(t, (0, 0), 1.1 * s)), 0, 1))
        T = [nt[0], np.maximum(nt[1], nt[0]), None]; T[2] = np.maximum(nt[2], T[1])
    B = T[0]; L = 1 - (1 - T[1]) / np.maximum(1 - T[0], .04); C = 1 - (1 - T[2]) / np.maximum(1 - T[1], .04)
    # onde a imagem já está clara a divisão inventa brilho: nenhuma camada passa do que a luz dela daria sozinha
    L = np.minimum(L, curva(g['luz']) * 1.12 + .012); C = np.minimum(C, curva(g['cena']) * 1.12 + .012)
    w = np.clip((.985 - B.max(-1, keepdims=True)) / .14, 0, 1); w = w * w * (3 - 2 * w); L = L * w; C = C * w      # quase branco não soma mais nada
    T[2] = 1 - (1 - np.clip(B, 0, 1)) * (1 - np.clip(L, 0, 1)) * (1 - np.clip(C, 0, 1))
    return {'base': np.clip(B, 0, 1), 'luz': np.clip(L, 0, 1), 'cena': np.clip(C, 0, 1)}, T[2]
def pil(a, seed=1):
    r = np.random.default_rng(seed); return Image.fromarray(np.clip(a * 255 + r.triangular(-.7, 0, .7, a.shape[:2])[..., None] + .5, 0, 255).astype(np.uint8))
def tela(ims):
    a = np.zeros((*ims[0].size[::-1], 3))
    for i in ims: a = 1 - (1 - a) * (1 - np.asarray(i.convert('RGB')) / 255.)
    return Image.fromarray((a * 255 + .5).astype(np.uint8))
def gravar(im, p, kb, q=90, avif=True):
    while True:
        im.save(p + '.webp', quality=q, method=6)
        if os.path.getsize(p + '.webp') <= kb * 1024 or q <= 60: break
        q -= 3
    if avif:
        qa = 74
        while True:
            im.save(p + '.avif', quality=qa, speed=5)
            if os.path.getsize(p + '.avif') <= .85 * os.path.getsize(p + '.webp') or qa <= 50: break
            qa -= 4
    return q
