"""Uso: python3 so_pontos.py <residencia> <sala|dois> <saida.json>. Só recalcula os aparelhos, o foco e o texto, sem renderizar."""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
from bpy_extras.object_utils import world_to_camera_view as wv
r, amb, out = sys.argv[1:4]; sc = novo(); d = getattr(importlib.import_module('r_' + r.replace('-', '_')), amb)(); bpy.context.view_layer.update(); J = {}
for a, W, H, c in (('deitada', 1600, 1000, d['cam']), ('pe', 900, 1200, d['pe'])):
    p = pontos(c, W, H); f = wv(sc, c, Vector(d['foco'])); J[a] = {'ganhos': d['ganhos'], 'foco': {'x': round(f.x * 100, 1), 'y': round((1 - f.y) * 100, 1)}, 'aparelhos': p, 'alt': d['alt']}
json.dump(J, open(out, 'w'), ensure_ascii=False, indent=1)
