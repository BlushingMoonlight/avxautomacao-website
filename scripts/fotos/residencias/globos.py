"""Uso: python3 globos.py <residencia> <deitada|pe> <amostras> <saida-sem-extensao>
Só os pendentes da sala, apagados: vidro opalino iluminado pela luz de fora. Renderiza o recorte em volta deles, na câmera e nos pixels
da imagem final. O grupo 'base' traz o vidro; o grupo 'cena' vira a máscara (emissão 1 só para a câmera)."""
import sys, os, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nucleo as N, moveis
from nucleo import *
from bpy_extras.object_utils import world_to_camera_view as wv
r, asp, am, out = sys.argv[1:5]; G = []
def globo(loc, r_, W, fio, mat_fio=None, g='luz', K=2800, marca=True):
    a = set(D.objects); orig(loc, r_, W, fio, mat_fio, g, K, marca); o = next(x for x in D.objects if x not in a and x.data and getattr(x.data, 'materials', None) and x.data.materials[0].name.startswith('opalino')); G.append((o, r_))
orig = moveis.globo; m = importlib.import_module('r_' + r.replace('-', '_')); m.globo = globo
sc = novo(); d = m.sala(); cam = d['cam'] if asp == 'deitada' else d['pe']; W, H = (1600, 1000) if asp == 'deitada' else (900, 1200)
mt, nt, b, o = N._base('opalino_apagado'); L = nt.links.new
b.inputs['Base Color'].default_value = cor('#efece6'); b.inputs['Roughness'].default_value = .22; b.inputs['Specular IOR Level'].default_value = .5
t = N._no(nt, 'ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = cor('#efece6'); x = N._no(nt, 'ShaderNodeMixShader'); x.inputs[0].default_value = .45; L(b.outputs[0], x.inputs[1]); L(t.outputs[0], x.inputs[2])
lw = N._no(nt, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mr = N._no(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); mr.inputs[1].default_value = .55; mr.inputs[2].default_value = 1; mr.inputs[4].default_value = .38; L(lw.outputs['Facing'], mr.inputs[0])      # a borda do vidro, mais grossa, escurece
pr = N._no(nt, 'ShaderNodeBsdfDiffuse'); pr.inputs[0].default_value = cor('#55534f'); y = N._no(nt, 'ShaderNodeMixShader'); L(mr.outputs[0], y.inputs[0]); L(x.outputs[0], y.inputs[1]); L(pr.outputs[0], y.inputs[2])
lp = N._no(nt, 'ShaderNodeLightPath'); e = N._no(nt, 'ShaderNodeEmission'); L(lp.outputs['Is Camera Ray'], e.inputs[1]); s = N._no(nt, 'ShaderNodeAddShader'); L(y.outputs[0], s.inputs[0]); L(e.outputs[0], s.inputs[1]); L(s.outputs[0], o.inputs[0]); mt.cycles.emission_sampling = 'NONE'
for q in list(D.objects):
    if q.type == 'LIGHT' and q.lightgroup != 'base': D.objects.remove(q)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100; bpy.context.view_layer.update(); xs, ys = [], []
for q in D.objects:
    if q.lightgroup in ('luz', 'cena'): q.lightgroup = 'luz'
for q, raio in G:
    q.data.materials[0] = mt; q.lightgroup = 'cena'; c = q.matrix_world.translation; p = wv(sc, cam, c); rr = raio / p.z * cam.data.lens / 36
    if p.z > 0: xs += [p.x - rr, p.x + rr]; ys += [p.y - rr * W / H, p.y + rr * W / H]
mg = .03; configurar(W, H, int(am), .01); R_ = sc.render; R_.use_border = R_.use_crop_to_border = True
x0, x1, y0, y1 = max(0, min(xs) - mg), min(1, max(xs) + mg), max(0, min(ys) - mg), min(1, max(ys) + mg); px = [int(x0 * W), int(x1 * W), int(y0 * H), int(y1 * H)]
R_.border_min_x, R_.border_max_x, R_.border_min_y, R_.border_max_y = (px[0] + .01) / W, (px[1] + .01) / W, (px[2] + .01) / H, (px[3] + .01) / H
json.dump({'x0': px[0], 'topo': H - px[3], 'W': W, 'H': H, 'base': d['ganhos']['base']}, open(out + '.json', 'w')); print(px, flush=True); renderizar(cam, out)
