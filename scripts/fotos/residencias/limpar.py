"""Uso: python3 limpar.py <saida-sem-extensao>. Denoise (OIDN) de cada grupo de luz, em processo separado para caber na memória.
A imagem é limpa em duas partes com sobra e emenda gradual: inteira, o OIDN a divide por conta própria e deixa uma linha no meio."""
import sys, os, tempfile, numpy as np, OpenEXR, bpy
s = os.path.abspath(sys.argv[1]); tmp = tempfile.mkdtemp(); C = {}
def cab(W, H):
    j = (np.array([0, 0], np.int32), np.array([W - 1, H - 1], np.int32)); return {'type': OpenEXR.scanlineimage, 'compression': OpenEXR.ZIP_COMPRESSION, 'dataWindow': j, 'displayWindow': j}
def ler(p):
    out = {}
    for parte in OpenEXR.File(p).parts:
        cs = parte.channels; v0 = next(iter(cs.values())).pixels; nome = parte.name().split('.')[0]
        if v0.ndim == 3: out[nome] = np.asarray(v0)[..., :3].astype(np.float32)
        else:                                 # a normal vem em canais X, Y e Z soltos
            ks = sorted(k for k in cs if not k.endswith('.A')); out[nome] = np.stack([np.asarray(cs[k].pixels) for k in ks[:3]], -1).astype(np.float32)
    return out
def limpa(C, nome):
    H, W = C['base'].shape[:2]; bpy.ops.wm.read_homefile(use_empty=True); sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 1; c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c
    nt = bpy.data.node_groups.new('limpar', 'CompositorNodeTree'); sc.compositing_node_group = nt; no = {}
    for k, a in C.items():
        p = f'{tmp}/{nome}-{k}.exr'; q = OpenEXR.File(cab(W, H), {'RGB': a.copy(order='C')}); q.write(p); q.close() if hasattr(q, 'close') else None; n = nt.nodes.new('CompositorNodeImage'); n.image = bpy.data.images.load(p); n.image.colorspace_settings.name = 'Non-Color'; no[k] = n
    fo = nt.nodes.new('CompositorNodeOutputFile'); fo.directory = tmp; fo.file_name = nome; fo.format.media_type = 'MULTI_LAYER_IMAGE'; fo.format.file_format = 'OPEN_EXR_MULTILAYER'; fo.format.color_depth = '32'; fo.format.exr_codec = 'ZIP'
    for g in ('base', 'luz', 'cena'):
        d = nt.nodes.new('CompositorNodeDenoise'); d.inputs['Prefilter'].default_value = 'Accurate'
        for a, b in (('Image', g), ('Normal', 'normal'), ('Albedo', 'albedo')): nt.links.new(no[b].outputs[0], d.inputs[a])
        fo.file_output_items.new('RGBA', g); nt.links.new(d.outputs[0], fo.inputs[g])
    bpy.ops.render.render(); return ler(f'{tmp}/{nome}.exr')
C = ler(s + '.cru.exr'); H, W = C['base'].shape[:2]; ax = 1 if W > H else 0; N = max(W, H); a, b = int(N * .57), int(N * .43)
if N < 700:                                   # recorte pequeno: limpa inteiro, sem emenda
    A = limpa(C, 'a'); OpenEXR.File([OpenEXR.Part(cab(W, H), {'RGB': A[g].astype(np.float16)}, g) for g in ('base', 'luz', 'cena')]).write(s + '.exr'); sys.exit()
corta = lambda x, i, j: x[:, i:j] if ax else x[i:j]
A = limpa({k: corta(v, 0, a) for k, v in C.items()}, 'a'); B = limpa({k: corta(v, b, N) for k, v in C.items()}, 'b')
m = np.clip((np.arange(N) - (b + 24)) / (a - b - 48), 0, 1).astype(np.float32); m = m[None, :, None] if ax else m[:, None, None]; partes = []
for g in ('base', 'luz', 'cena'):
    x = np.zeros_like(C['base']); y = np.zeros_like(x)
    if ax: x[:, :a] = A[g]; y[:, b:] = B[g]
    else: x[:a] = A[g]; y[b:] = B[g]
    partes.append(OpenEXR.Part(cab(W, H), {'RGB': (x * (1 - m) + y * m).astype(np.float16)}, g))
OpenEXR.File(partes).write(s + '.exr')
