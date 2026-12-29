"""Uso: python3 compor_globos.py <pasta-dos-recortes> <final-original> <final> [residencia...]
Troca, na camada -base, só os pixels dos globos pelo vidro opalino apagado do globos.py."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revelar as R
from PIL import Image
GANHO = {'sky-tower': 2.6, 'yachthouse': 1.1, 'albamar': 1.5}      # ajuste de exposição só do vidro
ex, ori, fim = sys.argv[1:4]
for n in sys.argv[4:] or GANHO:
    for a, suf in (('deitada', ''), ('pe', '-pe')):
        p = f'{ex}/{n}-{a}'; j = json.load(open(p + '.json')); e = R.ler(p + '.exr'); h, w = e['base'].shape[:2]; y0, x0 = j['topo'], j['x0']; sl = (slice(y0, y0 + h), slice(x0, x0 + w))
        m = np.clip(e['cena'].mean(-1, keepdims=True), 0, 1); im = np.asarray(Image.open(f'{ori}/{n}-sala-base{suf}.webp').convert('RGB')) / 255.
        cheio = np.pad(e['base'], ((y0, j['H'] - y0 - h), (x0, j['W'] - x0 - w), (0, 0)), 'edge'); cz = cheio.mean(-1, keepdims=True); mc = np.zeros((j['H'], j['W'], 1), np.float32); mc[sl] = m
        vid = (cheio * .55 + cz * .45) * GANHO[n]; novo = R.curva((cheio * (1 - mc) + vid * mc) * j['base'])[sl]      # vidro branco puxa menos a cor da sala
        r = np.ones((5, 5), np.uint8); mm = cv2.GaussianBlur(cv2.dilate((m > .01).astype(np.float32), r), (0, 0), 1.0)[..., None]; mm = np.maximum(mm, m)
        # fora do vidro o recorte é a mesma cena; a borda mistura em 2 a 3 pixels
        out = im.copy(); out[sl] = im[sl] * (1 - mm) + novo * mm; g = R.pil(out)
        R.gravar(g, f'{fim}/{n}-sala-base{suf}', 130 if a == 'deitada' else 80, q=92)
        s = R.tela([Image.open(f'{fim}/{n}-sala-{k}{suf}.webp') for k in ('base', 'luz', 'cena')]); s.save(f'{fim}/{n}-sala{suf}-composta.jpg', quality=88)
        print(n, a, 'vidro', (out[sl] * (m > .95)).sum((0, 1)) / max(1, (m > .95).sum()), 'dif fora', float(np.abs((im[sl] - novo) * (mm < .001)).mean()))
