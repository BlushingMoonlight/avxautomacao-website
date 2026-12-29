"""Uso: python3 fazer.py <residencia> <sala|dois> <deitada|pe|ambas> <largura da deitada> <amostras> <saida-sem-extensao>
Grava <saida>.exr (3 grupos de luz) e <saida>.json (ganhos, foco, aparelhos)."""
import sys, os, json, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
r, amb, asp, w, am, out = sys.argv[1:7]; w = int(w); t0 = time.time()
sc = novo(); m = importlib.import_module('r_' + r.replace('-', '_')); d = getattr(m, amb)()
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update(); print('montada', round(time.time() - t0, 1), len(D.objects), flush=True)
for a in (('deitada', 'pe') if asp == 'ambas' else (asp,)):
    W, H = (1600, 1000) if a == 'deitada' else (900, 1200); cam = d['cam'] if a == 'deitada' else d['pe']; o = out.replace('ambas', a); lw = w if a == 'deitada' or w < 1600 and asp == 'pe' and False else round(w * .5625)
    pts = pontos(cam, W, H); f = wv(sc, cam, Vector(d['foco'])); foco = {'x': round(f.x * 100, 1), 'y': round((1 - f.y) * 100, 1)}
    json.dump({'ganhos': d.get('ganhos', {}), 'foco': foco, 'aparelhos': pts, 'alt': d.get('alt', '')}, open(o + '.json', 'w'), ensure_ascii=False, indent=1)
    configurar(lw, round(lw * H / W), int(am)); renderizar(cam, o); print('pronta', o, round(time.time() - t0, 1), flush=True)
