"""Núcleo comum das residências ilustrativas da AVX: materiais, malhas, janela, sanca, cortina, vista e render.
Tudo em metros. As malhas têm UV em metros; o grão da madeira segue o eixo pedido em `grao`."""
import bpy, bmesh, math, os, sys, json, random, contextlib
import numpy as np
from mathutils import Matrix, Vector, noise as mnoise
AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('RES_CACHE', os.path.expanduser('~/.cache/avx-residencias'))
rnd = random.Random(7)
PI = math.pi
_M = [Matrix.Identity(4)]
APAR = []          # aparelhos: (tipo, nome, ponto no mundo)
_mats = {}
D = bpy.data

# ------------------------------------------------------------------ base
def novo(seed=7):
    bpy.ops.wm.read_homefile(use_empty=True)
    _mats.clear(); APAR.clear(); rnd.seed(seed); _M[:] = [Matrix.Identity(4)]
    sc = bpy.context.scene; sc.world = D.worlds.new('w')
    vl = bpy.context.view_layer
    for g in ('base', 'luz', 'cena'): vl.lightgroups.add(name=g)
    return sc

@contextlib.contextmanager
def em(x=0, y=0, z=0, rz=0, rx=0, ry=0, s=1):
    """Posiciona tudo o que for criado dentro do bloco."""
    m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Rotation(math.radians(rx), 4, 'X') @ Matrix.Rotation(math.radians(ry), 4, 'Y') @ Matrix.Scale(s, 4)
    _M.append(_M[-1] @ m)
    try: yield
    finally: _M.pop()

def poe(o, loc=(0, 0, 0), rot=(0, 0, 0)):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    r = Matrix.Rotation(math.radians(rot[2]), 4, 'Z') @ Matrix.Rotation(math.radians(rot[1]), 4, 'Y') @ Matrix.Rotation(math.radians(rot[0]), 4, 'X')
    o.matrix_world = _M[-1] @ Matrix.Translation(loc) @ r
    return o

def aparelho(tipo, nome, p): APAR.append((tipo, nome, tuple(_M[-1] @ Vector(p))))

def uvm(me, grao='x', off=None):
    """UV em metros por projeção de caixa; U corre no eixo do grão."""
    if off is None: off = (rnd.random() * 3, rnd.random() * 3)
    uv = me.uv_layers.new(name='UV') if not me.uv_layers else me.uv_layers[0]
    n = len(me.loops); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    vi = np.empty(n, int); me.loops.foreach_get('vertex_index', vi)
    pn = np.empty(len(me.polygons) * 3); me.polygons.foreach_get('normal', pn); pn = pn.reshape(-1, 3)
    lt = np.empty(len(me.polygons), int); me.polygons.foreach_get('loop_total', lt)
    ax = np.repeat(np.abs(pn).argmax(1), lt); g = 'xyz'.index(grao)
    p = co[vi]; out = np.empty((n, 2))
    for a in range(3):
        o = [i for i in range(3) if i != a]
        if g in o: u, v = g, [i for i in o if i != g][0]
        else: u, v = o
        m = ax == a; out[m, 0] = p[m, u] + off[0]; out[m, 1] = p[m, v] + off[1]
    uv.data.foreach_set('uv', out.ravel())

def malha(nome, vs, fs, mat=None, liso=True, grao='x', uv=True, loc=(0, 0, 0), rot=(0, 0, 0), sub=0):
    me = D.meshes.new(nome); me.from_pydata([tuple(v) for v in vs], [], fs); me.validate(); me.update()
    if uv: uvm(me, grao)
    if liso: me.shade_smooth()
    o = D.objects.new(nome, me)
    if mat: me.materials.append(mat)
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    return poe(o, loc, rot)

def caixa(w, d, h, loc=(0, 0, 0), mat=None, ch=.004, grao='x', rot=(0, 0, 0), seg=2, nome='caixa', off=None):
    """Caixa com a base no chão (z=0 da origem) e quina chanfrada."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = (v.co.x * w, v.co.y * d, (v.co.z + .5) * h)
    c = min(ch, .45 * min(w, d, h))
    if c > 0: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=c, segments=seg, profile=.5, affect='EDGES')
    me = D.meshes.new(nome); bm.to_mesh(me); bm.free(); uvm(me, grao, off)
    me.shade_smooth()
    o = D.objects.new(nome, me)
    if c > 0:
        m = o.modifiers.new('n', 'WEIGHTED_NORMAL'); m.keep_sharp = False
    if mat: me.materials.append(mat)
    return poe(o, loc, rot)

def cx(x0, x1, y0, y1, z0, z1, mat, ch=.004, grao='x', **k):
    return caixa(x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, z0), mat, ch, grao, **k)

def torno(perfil, mat, loc=(0, 0, 0), n=64, rot=(0, 0, 0), sub=1, nome='torno'):
    """Peça torneada: perfil [(raio, z)...]."""
    vs, fs = [], []; m = len(perfil)
    for i in range(n):
        a = 2 * PI * i / n
        for r, z in perfil: vs.append((max(r, 1e-4) * math.cos(a), max(r, 1e-4) * math.sin(a), z))
    for i in range(n):
        for j in range(m - 1):
            a, b = i * m + j, ((i + 1) % n) * m + j; fs.append((a, b, b + 1, a + 1))
    return malha(nome, vs, fs, mat, loc=loc, rot=rot, sub=sub, grao='z')

def cil(r, h, loc, mat, ch=.004, n=64, rot=(0, 0, 0)):
    c = min(ch, r * .4, h * .4)
    p = [(0, 0), (r - c, 0), (r - c * .3, c * .3), (r, c), (r, h - c), (r - c * .3, h - c * .3), (r - c, h), (0, h)]
    return torno(p, mat, loc, n, rot, sub=0)

def tubo(pts, r, mat, fecha=False, loc=(0, 0, 0), rot=(0, 0, 0), res=8, suave=True):
    cu = D.curves.new('tubo', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.resolution_u = res; cu.use_fill_caps = True
    s = cu.splines.new('NURBS' if suave else 'POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = fecha; s.use_endpoint_u = True; s.order_u = 3
    cu.materials.append(mat); o = D.objects.new('tubo', cu)
    return poe(o, loc, rot)

def macio(w, d, h, loc, mat, r=.06, coroa=.02, ruga=.004, rot=(0, 0, 0), vivo=None, n=22, lados=.012, nome='macio', grao='x', forma=None):
    """Almofada estruturada: cantos redondos, coroa, leve enrugado e vivo (cordão) na costura."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=n, use_grid_fill=True)
    H = Vector((w / 2, d / 2, h / 2)); r = min(r, min(H) * .98); inn = H - Vector((r, r, r)); s = rnd.random() * 90
    def mp(t, L):      # concentra vértices nas quinas
        return math.copysign(1 - (1 - abs(t)) ** 1.25, t) * L
    for v in bm.verts:
        p = Vector((mp(v.co.x, H.x), mp(v.co.y, H.y), mp(v.co.z, H.z)))
        q = Vector([max(-inn[i], min(inn[i], p[i])) for i in range(3)])
        dd = p - q
        if dd.length > 1e-6: p = q + dd.normalized() * r if dd.length > r * .2 else p
        ex, ey, ez = p.x / H.x, p.y / H.y, p.z / H.z
        n0 = dd.normalized() if dd.length > 1e-6 else Vector((0, 0, 1))
        p.z += math.copysign(coroa, p.z) * max(0, (1 - ex ** 4)) * max(0, (1 - ey ** 4)) * (abs(ez) ** 2)
        p.x += math.copysign(lados, p.x) * (1 - ey ** 2) * (1 - ez ** 2) * (abs(ex) ** 6)
        p.y += math.copysign(lados, p.y) * (1 - ex ** 2) * (1 - ez ** 2) * (abs(ey) ** 6)
        f = mnoise.fractal(Vector((p.x * 5 + s, p.y * 5, p.z * 5)), 1, 2, 3) * ruga
        borda = max(abs(ex), abs(ey)) ** 5
        f += borda * ruga * 1.3 * mnoise.noise(Vector((p.x * 24 + s, p.y * 24, p.z * 9)))
        p += n0 * f
        if forma: p = Vector(forma(p, ex, ey, ez))
        v.co = p + Vector((0, 0, H.z))
    me = D.meshes.new(nome); bm.to_mesh(me); bm.free(); uvm(me, grao); me.shade_smooth()
    me.materials.append(mat); o = D.objects.new(nome, me); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = 1
    poe(o, loc, rot)
    if vivo:
        for zz in ((1, -1) if h > .1 else (1,)):
            pts = []; rr = r * .72; W, Dp = H.x - r + rr, H.y - r + rr
            for cxx, cyy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
                for k in range(7):
                    a = math.radians(a0 + 15 * k); pts.append((cxx * (H.x - r) + rr * math.cos(a), cyy * (H.y - r) + rr * math.sin(a), H.z + zz * (H.z - r + r * .70) ))
            t = tubo(pts, .0035, vivo, fecha=True); t.matrix_world = o.matrix_world
    return o

# ------------------------------------------------------------------ simulação de tecido (com cache)
def _gravar(ch, me):
    os.makedirs(CACHE + '/sim', exist_ok=True)
    co = np.array([v.co[:] for v in me.vertices], np.float32); f = [list(p.vertices) for p in me.polygons]
    np.savez_compressed(f'{CACHE}/sim/{ch}.npz', co=co, f=np.array(f, np.int32))
def _ler(ch):
    p = f'{CACHE}/sim/{ch}.npz'
    if os.path.exists(p):
        z = np.load(p); return z['co'], z['f']

def _simular(o, quadros):
    sc = bpy.context.scene; o.modifiers['c'].point_cache.frame_end = quadros + 1
    for f in range(1, quadros + 1): sc.frame_set(f)
    me = D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); sc.frame_set(1); return me

def travesseiro(w, h, loc, mat, rot=(0, 0, 0), seed=0, cheio=1., vivo=None):
    """Almofada solta: dois panos costurados, inflados na simulação de tecido."""
    ch = f'trav2_{w:.2f}_{h:.2f}_{seed}_{cheio:.1f}'; r = _ler(ch)
    if r is None:
        q = random.Random(seed); n = 34; m = max(12, int(n * h / w)); bm = bmesh.new(); G = {}
        for sd in (0, 1):
            for i in range(n + 1):
                for j in range(m + 1):
                    b = i in (0, n) or j in (0, m)
                    if sd and b: G[1, i, j] = G[0, i, j]; continue
                    u_, v_ = i / n * 2 - 1, j / m * 2 - 1; q_ = max(abs(u_), abs(v_)) / max(1e-6, (abs(u_) ** 9 + abs(v_) ** 9) ** (1 / 9)); x, y = u_ * q_ * w / 2, v_ * q_ * h / 2
                    z = 0 if b else (.004 if sd == 0 else -.004) + q.uniform(-.0015, .0015)
                    G[sd, i, j] = bm.verts.new((x, y, z))
        for sd in (0, 1):
            for i in range(n):
                for j in range(m):
                    a = [G[sd, i, j], G[sd, i + 1, j], G[sd, i + 1, j + 1], G[sd, i, j + 1]]
                    bm.faces.new(a if sd == 0 else a[::-1])
        me = D.meshes.new('t'); bm.to_mesh(me); bm.free(); o = D.objects.new('t', me); bpy.context.scene.collection.objects.link(o)
        c = o.modifiers.new('c', 'CLOTH'); s = c.settings; s.quality = 6; s.mass = .3; s.tension_stiffness = s.compression_stiffness = 25; s.shear_stiffness = 8
        s.bending_stiffness = .15; s.use_pressure = True; s.uniform_pressure_force = 5.5 * cheio * (.45 / max(w, h)); s.effector_weights.gravity = 0; s.air_damping = 4
        s.tension_damping = 12
        d = _simular(o, 45); D.objects.remove(o); _gravar(ch, d); r = _ler(ch)
    co, f = r
    return malha('travesseiro', co, [tuple(x) for x in f.tolist()], mat, loc=loc, rot=rot, sub=1)

def manta(ch, w, d, loc, mat, colisores, rot=(0, 0, 0), n=60, quadros=70, esp=.006, rig=.3, pinos=None):
    """Tecido solto que cai sobre os colisores (manta, edredom)."""
    r = _ler('manta_' + ch); mw = _M[-1] @ Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rot[2]), 4, 'Z')
    if r is None:
        m = int(n * d / w); q = random.Random(ch)
        vs = [((i / n - .5) * w, (j / m - .5) * d, q.uniform(-.002, .002) + .004 * math.sin(j * .5)) for i in range(n + 1) for j in range(m + 1)]
        fs = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]
        me = D.meshes.new('m'); me.from_pydata([mw @ Vector(v) for v in vs], [], fs); o = D.objects.new('m', me); bpy.context.scene.collection.objects.link(o)
        tmp = []
        dg = bpy.context.evaluated_depsgraph_get()
        for k in colisores:
            km = D.meshes.new_from_object(k.evaluated_get(dg)); km.transform(k.matrix_world); ko = D.objects.new('col', km); bpy.context.scene.collection.objects.link(ko)
            cm = ko.modifiers.new('k', 'COLLISION'); ko.collision.thickness_outer = .008; ko.collision.cloth_friction = 25; tmp.append(ko)
        c = o.modifiers.new('c', 'CLOTH'); s = c.settings; s.quality = 7; s.mass = .35; s.tension_stiffness = s.compression_stiffness = 18; s.bending_stiffness = rig; s.air_damping = 1.5
        c.collision_settings.distance_min = .008; c.collision_settings.collision_quality = 3; c.collision_settings.friction = 25; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .006
        e = _simular(o, quadros); [D.objects.remove(t) for t in tmp]; D.objects.remove(o); e.transform(mw.inverted()); _gravar('manta_' + ch, e); r = _ler('manta_' + ch)
    co, f = r; o = malha('manta', co, [tuple(x) for x in f.tolist()], mat, uv=True)
    o.matrix_world = mw
    s = o.modifiers.new('e', 'SOLIDIFY'); s.thickness = esp; s.offset = 1
    s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
    # UV pela grade (não estica nas dobras)
    n1 = n + 1; m1 = len(co) // n1; uv = o.data.uv_layers[0]
    for l in o.data.loops: uv.data[l.index].uv = ((l.vertex_index // m1) / n * w, (l.vertex_index % m1) / (m1 - 1) * d)
    return o

# ------------------------------------------------------------------ materiais
def _no(nt, t, **k):
    n = nt.nodes.new(t)
    for a, v in k.items():
        if a.startswith('i_'): n.inputs[a[2:].replace('_', ' ')].default_value = v
        else: setattr(n, a, v)
    return n
def cor(h):
    """#rrggbb para linear."""
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
def _base(nome):
    m = D.materials.new(nome); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    b = _no(nt, 'ShaderNodeBsdfPrincipled'); o = _no(nt, 'ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0])
    return m, nt, b, o
def liso(nome, c, rug=.5, metal=0, brilho=.5, verniz=0, veludo=0, bump=0, esc=60):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); b.inputs['Base Color'].default_value = cor(c); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = brilho; b.inputs['Coat Weight'].default_value = verniz; b.inputs['Coat Roughness'].default_value = .08
    b.inputs['Sheen Weight'].default_value = veludo
    if bump:
        t = _no(nt, 'ShaderNodeTexCoord'); n = _no(nt, 'ShaderNodeTexNoise', i_Scale=esc, i_Detail=5); bp = _no(nt, 'ShaderNodeBump', i_Strength=bump, i_Distance=.004)
        nt.links.new(t.outputs['Object'], n.inputs[0]); nt.links.new(n.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    _mats[nome] = m; return m
_media = {}
def _img(tex, mapa, dado=False):
    for e in ('jpg', 'png'):
        p = f'{CACHE}/tex/{tex}/{mapa}.{e}'
        if os.path.exists(p):
            i = D.images.load(p, check_existing=True)
            if dado: i.colorspace_settings.name = 'Non-Color'
            return i
def tex(nome, t, esc=1., c=None, sat=1., val=1., rug=1., rug_max=None, relevo=.4, gira=0, veludo=0, brilho=.5, mist=0., verniz=0, var=0., plano=False):
    """Material de textura. esc = metros por repetição; c = tinta (o desenho da textura vira só variação); mist = quanto da cor original fica."""
    if nome in _mats: return _mats[nome]
    if t == 'oak_veneer_01': gira += 90      # nessa textura o grão corre em V
    m, nt, b, o = _base(nome); L = nt.links.new
    uv = _no(nt, 'ShaderNodeUVMap', uv_map='UV'); mp = _no(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / esc, 1 / esc, 1); mp.inputs['Rotation'].default_value = (0, 0, math.radians(gira)); L(uv.outputs[0], mp.inputs[0])
    d = _img(t, 'Diffuse'); ti = _no(nt, 'ShaderNodeTexImage', image=d); L(mp.outputs[0], ti.inputs[0])
    hs = _no(nt, 'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat if c is None else mist; hs.inputs['Value'].default_value = val; L(ti.outputs[0], hs.inputs['Color']); out = hs.outputs[0]
    tecido = t in ('rough_linen', 'poly_wool_herringbone', 'knitted_fleece', 'velour_velvet')
    if plano:                                # só o relevo da textura vira variação de tom (tira o xadrez)
        di = _no(nt, 'ShaderNodeTexImage', image=_img(t, 'Displacement', True)); L(mp.outputs[0], di.inputs[0]); mr = _no(nt, 'ShaderNodeMapRange'); mr.inputs[1].default_value = .25; mr.inputs[2].default_value = .75; mr.inputs[3].default_value = .62; mr.inputs[4].default_value = 1.16; L(di.outputs[0], mr.inputs[0])
        sc = _no(nt, 'ShaderNodeVectorMath', operation='SCALE'); sc.inputs[0].default_value = cor(c)[:3]; L(mr.outputs[0], sc.inputs['Scale']); out = sc.outputs[0]
    elif c is not None:
        if t not in _media:
            px = np.empty(len(d.pixels), np.float32); d.pixels.foreach_get(px); px = px.reshape(-1, 4)[::97, :3]
            lin = np.where(px <= .04045, px / 12.92, ((px + .055) / 1.055) ** 2.4); _media[t] = float(lin.max(1).mean() if tecido else (lin @ [.2126, .7152, .0722]).mean())
        k = cor(c); mx = _no(nt, 'ShaderNodeVectorMath', operation='SCALE'); L(out, mx.inputs[0]); mx.inputs['Scale'].default_value = 1 / _media[t]; gm = _no(nt, 'ShaderNodeGamma'); L(mx.outputs[0], gm.inputs[0]); gm.inputs[1].default_value = 2.0 if tecido else 1.0
        my = _no(nt, 'ShaderNodeVectorMath', operation='MULTIPLY'); L(gm.outputs[0], my.inputs[0]); my.inputs[1].default_value = k[:3]; out = my.outputs[0]
    if var:
        oi = _no(nt, 'ShaderNodeObjectInfo'); mr = _no(nt, 'ShaderNodeMapRange'); mr.inputs[3].default_value = 1 - var; mr.inputs[4].default_value = 1 + var; L(oi.outputs['Random'], mr.inputs[0])
        mv = _no(nt, 'ShaderNodeVectorMath', operation='SCALE'); L(out, mv.inputs[0]); L(mr.outputs[0], mv.inputs['Scale']); out = mv.outputs[0]
    L(out, b.inputs['Base Color'])
    r = _img(t, 'Rough', True)
    if r and rug_max is None:
        ri = _no(nt, 'ShaderNodeTexImage', image=r); L(mp.outputs[0], ri.inputs[0]); mu = _no(nt, 'ShaderNodeMath', operation='MULTIPLY', use_clamp=True); mu.inputs[1].default_value = rug; L(ri.outputs[0], mu.inputs[0]); L(mu.outputs[0], b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value = rug_max or .6
    nn = _img(t, 'nor_gl', True)
    if nn and relevo:
        ni = _no(nt, 'ShaderNodeTexImage', image=nn); L(mp.outputs[0], ni.inputs[0]); nm = _no(nt, 'ShaderNodeNormalMap', uv_map='UV'); nm.inputs['Strength'].default_value = relevo; L(ni.outputs[0], nm.inputs['Color']); L(nm.outputs[0], b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value = veludo; b.inputs['Sheen Roughness'].default_value = .4; b.inputs['Specular IOR Level'].default_value = brilho
    b.inputs['Coat Weight'].default_value = verniz; b.inputs['Coat Roughness'].default_value = .12
    _mats[nome] = m; return m

def travertino(nome='travertino', c1='#d9cbb6', c2='#c3b096', c3='#e8dfd0', rug=.42, poros=1., esc=1., verniz=0):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; uv = _no(nt, 'ShaderNodeUVMap', uv_map='UV')
    mp = _no(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55 / esc, 5 / esc, 1); L(uv.outputs[0], mp.inputs[0])
    n = _no(nt, 'ShaderNodeTexNoise', i_Scale=1.6, i_Detail=9, i_Roughness=.62, i_Distortion=.5); L(mp.outputs[0], n.inputs[0])
    r = _no(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .34; e[0].color = cor(c2); e[1].position = .66; e[1].color = cor(c3); k = e.new(.5); k.color = cor(c1); L(n.outputs[0], r.inputs[0])
    mp2 = _no(nt, 'ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (14 / esc, 70 / esc, 1); L(uv.outputs[0], mp2.inputs[0])
    n2 = _no(nt, 'ShaderNodeTexNoise', i_Scale=1.5, i_Detail=3); L(mp2.outputs[0], n2.inputs[0])
    n3 = _no(nt, 'ShaderNodeTexNoise', i_Scale=.9, i_Detail=2); L(mp.outputs[0], n3.inputs[0])
    ad = _no(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); ad.inputs[1].default_value = .45; L(n3.outputs[0], ad.inputs[0]); L(n2.outputs[0], ad.inputs[2])
    p = _no(nt, 'ShaderNodeMapRange'); p.inputs[1].default_value = .885; p.inputs[2].default_value = .93; L(ad.outputs[0], p.inputs[0])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA'); mu = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); mu.inputs[1].default_value = .55 * poros; L(p.outputs[0], mu.inputs[0]); L(mu.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = cor('#7d6a52'); L(mx.outputs[2], b.inputs['Base Color'])
    bp = _no(nt, 'ShaderNodeBump', invert=True, i_Strength=.5 * poros, i_Distance=.002); L(p.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = rug; b.inputs['Coat Weight'].default_value = verniz; _mats[nome] = m; return m

def marmore(nome, fundo='#e9e6e1', veio='#8d8780', nuvem='#d6d2cb', rug=.12, esc=1., forca=.8, veio2=None):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; uv = _no(nt, 'ShaderNodeUVMap', uv_map='UV'); mp = _no(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / esc,) * 3; mp.inputs['Rotation'].default_value = (0, 0, .6); L(uv.outputs[0], mp.inputs[0])
    n = _no(nt, 'ShaderNodeTexNoise', i_Scale=.9, i_Detail=7, i_Roughness=.55, i_Distortion=.4); L(mp.outputs[0], n.inputs[0])
    r = _no(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .35; e[0].color = cor(nuvem); e[1].position = .62; e[1].color = cor(fundo); L(n.outputs[0], r.inputs[0]); out = r.outputs[0]
    for esc2, larg, f, c in ((.55, .016, forca, veio), (1.5, .007, forca * .6, veio2 or veio)):
        d = _no(nt, 'ShaderNodeTexNoise', i_Scale=esc2, i_Detail=8, i_Roughness=.52, i_Distortion=.35); L(mp.outputs[0], d.inputs[0])
        s = _no(nt, 'ShaderNodeMath', operation='SUBTRACT'); s.inputs[1].default_value = .5; L(d.outputs[0], s.inputs[0]); a = _no(nt, 'ShaderNodeMath', operation='ABSOLUTE'); L(s.outputs[0], a.inputs[0])
        q = _no(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); q.inputs[1].default_value = 0; q.inputs[2].default_value = larg; q.inputs[3].default_value = f; q.inputs[4].default_value = 0; L(a.outputs[0], q.inputs[0])
        md = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(q.outputs[0], md.inputs[0]); L(n.outputs[0], md.inputs[1])
        x = _no(nt, 'ShaderNodeMix', data_type='RGBA'); L(md.outputs[0], x.inputs[0]); L(out, x.inputs[6]); x.inputs[7].default_value = cor(c); out = x.outputs[2]
    L(out, b.inputs['Base Color']); b.inputs['Roughness'].default_value = rug; _mats[nome] = m; return m

def translucido(nome, c='#f1ece2', transp=.35, transl=.5, trama=True):
    """Cortina leve / cúpula: difusa + translúcida + um pouco vazada."""
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; b.inputs['Base Color'].default_value = cor(c); b.inputs['Roughness'].default_value = .9; b.inputs['Specular IOR Level'].default_value = .1
    t = _no(nt, 'ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = cor(c); a = _no(nt, 'ShaderNodeMixShader'); a.inputs[0].default_value = transl; L(b.outputs[0], a.inputs[1]); L(t.outputs[0], a.inputs[2])
    if transp:
        z = _no(nt, 'ShaderNodeBsdfTransparent'); x = _no(nt, 'ShaderNodeMixShader'); x.inputs[0].default_value = transp; L(a.outputs[0], x.inputs[1]); L(z.outputs[0], x.inputs[2]); a = x
    L(a.outputs[0], o.inputs[0]); _mats[nome] = m; return m

def vidro(nome='vidro', c=(.97, .985, .98, 1), refl=1., chuva=False):
    """Vidro plano: transparente + reflexo (sem cáustica, a luz de fora entra limpa)."""
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; t = _no(nt, 'ShaderNodeBsdfTransparent'); t.inputs[0].default_value = c
    g = _no(nt, 'ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .0; f = _no(nt, 'ShaderNodeFresnel'); f.inputs[0].default_value = 1.45; mu = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); mu.inputs[1].default_value = refl
    lp = _no(nt, 'ShaderNodeLightPath'); cam = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(f.outputs[0], mu.inputs[0]); L(mu.outputs[0], cam.inputs[0]); L(lp.outputs['Is Camera Ray'], cam.inputs[1])
    x = _no(nt, 'ShaderNodeMixShader'); L(cam.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(g.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); _mats[nome] = m; return m
def vidro_solido(nome='vidro_solido', c='#f4f8f6', rug=0.):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); b.inputs['Base Color'].default_value = cor(c); b.inputs['Transmission Weight'].default_value = 1; b.inputs['Roughness'].default_value = rug; b.inputs['IOR'].default_value = 1.45
    lp = _no(nt, 'ShaderNodeLightPath'); t = _no(nt, 'ShaderNodeBsdfTransparent'); t.inputs[0].default_value = cor(c); x = _no(nt, 'ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Shadow Ray'], x.inputs[0]); nt.links.new(b.outputs[0], x.inputs[1]); nt.links.new(t.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); _mats[nome] = m; return m
def emissor(nome, c, f, img=None, amostra=False):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); e = _no(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = cor(c); e.inputs[1].default_value = f; nt.links.new(e.outputs[0], o.inputs[0])
    if not amostra: m.cycles.emission_sampling = 'NONE'
    _mats[nome] = m; return m

# atalhos muito usados
def M_preto(): return liso('metal_preto', '#17171a', .38, .6)
def M_latao(): return liso('latao', '#b08d57', .28, 1)
def M_bronze(): return liso('bronze', '#5c4a3a', .34, 1)
def M_inox(): return liso('inox', '#b9bab8', .25, 1)
def M_branco(): return liso('pintura_branca', '#ebe7e0', .85, bump=.04, esc=180, brilho=.25)
def M_teto(): return liso('teto', '#efece6', .9, brilho=.2)

# ------------------------------------------------------------------ luz
def grupo(o, g): o.lightgroup = g; return o
def _K(t):   # cor da luz pela temperatura (aprox., linear)
    t /= 100; r = 255 if t <= 66 else 329.7 * (t - 60) ** -.1332; g = 99.47 * math.log(t) - 161.12 if t <= 66 else 288.12 * (t - 60) ** -.0755
    b = 255 if t >= 66 else (0 if t <= 19 else 138.52 * math.log(t - 10) - 305.04); c = [(max(0, min(255, x)) / 255) ** 2.2 for x in (r, g, b)]; return tuple(x * .62 + .38 * (.30 * c[0] + .59 * c[1] + .11 * c[2]) for x in c)
def area(loc, rot, w, h, W, K=3000, g='luz', c=None, espalha=180, cam=False):
    l = D.lights.new('area', 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; l.energy = W; l.color = c or _K(K); l.spread = math.radians(espalha)
    o = poe(D.objects.new('area', l), loc, rot); o.visible_camera = cam; o.visible_glossy = False; return grupo(o, g)
def ponto(loc, W, K=2800, g='cena', r=.03, c=None):
    l = D.lights.new('ponto', 'POINT'); l.energy = W; l.shadow_soft_size = r; l.color = c or _K(K); o = poe(D.objects.new('ponto', l), loc); o.visible_camera = False; o.visible_glossy = False; return grupo(o, g)
def spot(loc, W, K=3000, g='luz', ang=60, alvo=None, r=.02, blend=.7, furo=True, z_teto=None):
    l = D.lights.new('spot', 'SPOT'); l.energy = W; l.spot_size = math.radians(ang); l.spot_blend = blend; l.shadow_soft_size = r; l.color = _K(K)
    o = poe(D.objects.new('spot', l), loc)
    if alvo is not None:
        v = Vector(alvo) - Vector(loc); o.matrix_world = _M[-1] @ Matrix.Translation(loc) @ v.to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    o.visible_camera = False; o.visible_glossy = False; grupo(o, g)
    if furo:
        z = loc[2]
        torno([(.040, .0), (.047, -.003), (.0475, .001)], M_teto(), (loc[0], loc[1], z + .012), 32, sub=0)
        torno([(.040, .0), (.030, .004), (.0001, .004)], liso('furo_luz', '#0d0c0b', .5), (loc[0], loc[1], z + .0135), 32, sub=0)
        d = torno([(.026, -.0), (.0001, -.0)], emissor('facho_' + g, '#ffe2bd', 9), (loc[0], loc[1], z + .016), 32, sub=0); grupo(d, g)
    return o
def sol(dirv, W, ang=.6, K=5200, g='base'):
    l = D.lights.new('sol', 'SUN'); l.energy = W; l.angle = math.radians(ang); l.color = _K(K); o = D.objects.new('sol', l); poe(o); o.matrix_world = Vector(dirv).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); return grupo(o, g)
def ceu(hdr, forca=1., cam=.35, gira=0, teto=12., tint=(1, 1, 1), g='base', baixa=0.):
    w = bpy.context.scene.world; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); L = nt.links.new
    tc = _no(nt, 'ShaderNodeTexCoord'); mp = _no(nt, 'ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, baixa, math.radians(gira)); L(tc.outputs['Generated'], mp.inputs[0])
    e = _no(nt, 'ShaderNodeTexEnvironment', image=D.images.load(f'{CACHE}/hdr/{hdr}.hdr')); L(mp.outputs[0], e.inputs[0])
    mi = _no(nt, 'ShaderNodeVectorMath', operation='MINIMUM'); mi.inputs[1].default_value = (teto,) * 3; L(e.outputs[0], mi.inputs[0]); ml = _no(nt, 'ShaderNodeVectorMath', operation='MULTIPLY'); ml.inputs[1].default_value = tint; L(mi.outputs[0], ml.inputs[0])
    lp = _no(nt, 'ShaderNodeLightPath'); mr = _no(nt, 'ShaderNodeMapRange'); mr.inputs[3].default_value = forca; mr.inputs[4].default_value = forca * cam; L(lp.outputs['Is Camera Ray'], mr.inputs[0])
    b = _no(nt, 'ShaderNodeBackground'); L(ml.outputs[0], b.inputs[0]); L(mr.outputs[0], b.inputs[1]); o = _no(nt, 'ShaderNodeOutputWorld'); L(b.outputs[0], o.inputs[0]); w.lightgroup = g; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
def portal(loc, rot, w, h):
    o = area(loc, rot, w, h, 1, g='base'); o.data.cycles.is_portal = True; return o

# ------------------------------------------------------------------ vista (mar, praia, cidade, morros)
def _ext(nt, sh, o, k, nevoa, L0, forca_n):
    """Exterior: escurece só para a câmera (k) e aplica a névoa da distância."""
    L = nt.links.new; lp = _no(nt, 'ShaderNodeLightPath'); cd = _no(nt, 'ShaderNodeCameraData')
    dv = _no(nt, 'ShaderNodeMath', operation='DIVIDE'); dv.inputs[1].default_value = -L0; L(cd.outputs['View Distance'], dv.inputs[0]); ex = _no(nt, 'ShaderNodeMath', operation='EXPONENT'); L(dv.outputs[0], ex.inputs[0]); inv = _no(nt, 'ShaderNodeMath', operation='SUBTRACT'); inv.inputs[0].default_value = 1; L(ex.outputs[0], inv.inputs[1])
    pr = _no(nt, 'ShaderNodeBsdfTransparent'); pr.inputs[0].default_value = (0, 0, 0, 1); a = _no(nt, 'ShaderNodeMixShader'); mc = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); mc.inputs[1].default_value = 1 - k; L(lp.outputs['Is Camera Ray'], mc.inputs[0]); L(mc.outputs[0], a.inputs[0]); L(sh, a.inputs[1]); L(pr.outputs[0], a.inputs[2])
    e = _no(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = cor(nevoa); e.inputs[1].default_value = forca_n; x = _no(nt, 'ShaderNodeMixShader'); L(inv.outputs[0], x.inputs[0]); L(a.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
def mat_ext(nome, V, c, c2=None, esc=.02, rug=.8, bump=0):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); b.inputs['Base Color'].default_value = cor(c); b.inputs['Roughness'].default_value = rug; L = nt.links.new
    if c2:
        t = _no(nt, 'ShaderNodeTexCoord'); n = _no(nt, 'ShaderNodeTexNoise', i_Scale=esc, i_Detail=8, i_Roughness=.65); r = _no(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .38; e[1].position = .62; e[0].color = cor(c); e[1].color = cor(c2); L(t.outputs['Object'], n.inputs[0]); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Base Color'])
        if bump: bp = _no(nt, 'ShaderNodeBump', i_Strength=1, i_Distance=bump); L(n.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    _ext(nt, b.outputs[0], o, V['k'], V['nevoa'], V['L'], V['fn']); m.cycles.emission_sampling = 'NONE'; _mats[nome] = m; return m
def mat_predio(nome, V, parede, vid='#26323b', acesas=.3, forca=2., and_=3.05, vao=2.6, cheio=.72, alto=.62):
    """Fachada genérica: laje, vidro e janelas acesas ao acaso, sem copiar prédio nenhum."""
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; uv = _no(nt, 'ShaderNodeUVMap', uv_map='UV'); dv = _no(nt, 'ShaderNodeVectorMath', operation='DIVIDE'); dv.inputs[1].default_value = (vao, and_, 1); L(uv.outputs[0], dv.inputs[0])
    fr = _no(nt, 'ShaderNodeVectorMath', operation='FRACTION'); L(dv.outputs[0], fr.inputs[0]); fl = _no(nt, 'ShaderNodeVectorMath', operation='FLOOR'); L(dv.outputs[0], fl.inputs[0]); sp = _no(nt, 'ShaderNodeSeparateXYZ'); L(fr.outputs[0], sp.inputs[0])
    va = _no(nt, 'ShaderNodeTexWhiteNoise', noise_dimensions='3D'); L(fl.outputs[0], va.inputs[0]); vl_ = _no(nt, 'ShaderNodeMapRange'); vl_.inputs[3].default_value = cheio * .40; vl_.inputs[4].default_value = min(.95, cheio * 1.12); L(va.outputs[0], vl_.inputs[0])   # largura varia de vão para vão
    lx = _no(nt, 'ShaderNodeMath', operation='LESS_THAN'); L(vl_.outputs[0], lx.inputs[1]); L(sp.outputs[0], lx.inputs[0]); ly = _no(nt, 'ShaderNodeMath', operation='LESS_THAN'); ly.inputs[1].default_value = alto; L(sp.outputs[1], ly.inputs[0]); jm = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(lx.outputs[0], jm.inputs[0]); L(ly.outputs[0], jm.inputs[1])
    ge = _no(nt, 'ShaderNodeNewGeometry'); sn = _no(nt, 'ShaderNodeSeparateXYZ'); L(ge.outputs['True Normal'], sn.inputs[0]); pl = _no(nt, 'ShaderNodeMath', operation='LESS_THAN'); pl.inputs[1].default_value = .5; L(sn.outputs[2], pl.inputs[0]); j2 = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(jm.outputs[0], j2.inputs[0]); L(pl.outputs[0], j2.inputs[1])
    mx = _no(nt, 'ShaderNodeMix', data_type='RGBA'); L(j2.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = cor(parede); mx.inputs[7].default_value = cor(vid); L(mx.outputs[2], b.inputs['Base Color'])
    mr = _no(nt, 'ShaderNodeMapRange'); mr.inputs[3].default_value = .7; mr.inputs[4].default_value = .08; L(j2.outputs[0], mr.inputs[0]); L(mr.outputs[0], b.inputs['Roughness'])
    oi = _no(nt, 'ShaderNodeObjectInfo'); wn = _no(nt, 'ShaderNodeTexWhiteNoise', noise_dimensions='4D'); L(fl.outputs[0], wn.inputs[0]); L(oi.outputs['Random'], wn.inputs[1]); gt = _no(nt, 'ShaderNodeMath', operation='LESS_THAN'); gt.inputs[1].default_value = acesas; L(wn.outputs[0], gt.inputs[0])
    lit = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(gt.outputs[0], lit.inputs[0]); L(j2.outputs[0], lit.inputs[1]); s2 = _no(nt, 'ShaderNodeSeparateColor'); L(wn.outputs[1], s2.inputs[0]); pw = _no(nt, 'ShaderNodeMath', operation='POWER'); pw.inputs[1].default_value = 2.6; L(s2.outputs[1], pw.inputs[0]); q = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(lit.outputs[0], q.inputs[0]); L(pw.outputs[0], q.inputs[1]); q2 = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); q2.inputs[1].default_value = forca / max(V['k'], .05); L(q.outputs[0], q2.inputs[0])
    rp = _no(nt, 'ShaderNodeValToRGB'); e = rp.color_ramp.elements; e[0].color = cor('#ffa552'); e[1].color = cor('#c9dcf2'); e[1].position = 1; a_ = e.new(.45); a_.color = cor('#ffd3a0'); a_ = e.new(.78); a_.color = cor('#fff0dc'); L(s2.outputs[2], rp.inputs[0]); L(rp.outputs[0], b.inputs['Emission Color']); L(q2.outputs[0], b.inputs['Emission Strength'])
    _ext(nt, b.outputs[0], o, V['k'], V['nevoa'], V['L'], V['fn']); m.cycles.emission_sampling = 'NONE'; _mats[nome] = m; return m

def costa(y, V): return V['c0'] + V['c1'] * y - V['c2'] * y * y
def vista(alt=80, rz=0, k=.35, nevoa='#cfd8de', L=2600, fn=.8, mar=('#1f4a58', '#2f7f86'), noite=False, acesas=.05, forca=2., cidade=True, c0=70, c1=.05, c2=.00030, y0=-200, y1=2600, ondas=1., morro=('#3c5a3c', '#5a7450'), densidade=1., seed=3, dist_min=130, paredes=('#d8d4cc', '#c4c0ba', '#b9b2a6', '#e4e0d8', '#8f9294'), lado_mar=True, praia=True, alt_pred=(35, 130), rua=False, origem=(0, 0)):
    """Baía inventada: mar à esquerda, praia curva, torres atrás dela e morros. O observador olha para +Y (gire com rz)."""
    V = dict(k=k, nevoa=nevoa, L=L, fn=fn, c0=c0, c1=c1, c2=c2); q = random.Random(seed); obs = []
    antes = set(D.objects)
    with em(origem[0], origem[1], -alt, rz):
        if lado_mar:
            m, nt, b, o = _base('mar'); Lk = nt.links.new
            t = _no(nt, 'ShaderNodeTexCoord'); cs = _no(nt, 'ShaderNodeAttribute', attribute_name='dist')
            r = _no(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = cor(mar[1]); e[1].color = cor(mar[0]); e[1].position = .5; Lk(cs.outputs['Fac'], r.inputs[0])
            n = _no(nt, 'ShaderNodeTexNoise', i_Scale=.045, i_Detail=8, i_Roughness=.6); mp = _no(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, .45, 1); Lk(t.outputs['Object'], mp.inputs[0]); Lk(mp.outputs[0], n.inputs[0]); bp = _no(nt, 'ShaderNodeBump', i_Strength=.55 * ondas, i_Distance=3); Lk(n.outputs[0], bp.inputs['Height']); Lk(bp.outputs[0], b.inputs['Normal'])
            sn = _no(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); sn.inputs[1].default_value = .05; sn.inputs[2].default_value = -.025; Lk(n.outputs[0], sn.inputs[0]); ad = _no(nt, 'ShaderNodeMath', operation='ADD'); Lk(cs.outputs['Fac'], ad.inputs[0]); Lk(sn.outputs[0], ad.inputs[1])
            fo = _no(nt, 'ShaderNodeValToRGB'); e = fo.color_ramp.elements; e[0].position = 0; e[0].color = (1, 1, 1, 1); e[1].position = .02; e[1].color = (0, 0, 0, 1)
            for p, v in ((.034, 0), (.038, .8), (.046, 0), (.062, 0), (.066, .5), (.072, 0)): x = e.new(p); x.color = (v, v, v, 1)
            Lk(ad.outputs[0], fo.inputs[0]); mx = _no(nt, 'ShaderNodeMix', data_type='RGBA'); Lk(fo.outputs[0], mx.inputs[0]); Lk(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = cor('#e8eeee'); Lk(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .16; b.inputs['Specular IOR Level'].default_value = .5
            _ext(nt, b.outputs[0], o, k, nevoa, L * 1.6, fn); m.cycles.emission_sampling = 'NONE'
            ds = [0, 4, 8, 12, 17, 23, 30, 40, 60, 100, 160, 260, 500, 1200, 3000, 9000, 30000]; ys = [-6000, -2500, -1000] + list(range(y0 - 200, y1 + 1200, 60)) + [y1 + 2500, y1 + 8000, y1 + 25000]
            vs, fs, at = [], [], []
            for y in ys:
                yy = min(y, y1 + 600); c = costa(yy, V) if praia else 40000
                if y > y1 + 600: c -= (y - y1 - 600) * 1.4
                for d_ in ds: vs.append((c - d_ if praia else 30000 - d_ * 2.2, y, 0)); at.append(min(1, d_ / 500) if praia else 1)
            nn = len(ds)
            for i in range(len(ys) - 1):
                for j in range(nn - 1): fs.append((i * nn + j, i * nn + j + 1, (i + 1) * nn + j + 1, (i + 1) * nn + j))
            s = malha('mar', vs, fs, m, liso=True); a = s.data.attributes.new('dist', 'FLOAT', 'POINT'); a.data.foreach_set('value', at)
        if praia:
            ar = mat_ext('areia', V, '#d9c7a4', '#cbb68f', .05); ys = list(range(y0 - 800, y1 + 700, 60)); vs, fs = [], []
            for y in ys: c = costa(y, V); vs += [(c + .5, y, .02), (c + 38, y, 1.2), (c + 40, y, 1.6), (c + 62, y, 1.6)]
            for i in range(len(ys) - 1): fs.append((i * 4, i * 4 + 1, i * 4 + 5, i * 4 + 4))
            malha('areia', vs, fs, ar)
            fs2 = [(i * 4 + 1 + j, i * 4 + 2 + j, i * 4 + 6 + j, i * 4 + 5 + j) for i in range(len(ys) - 1) for j in (0, 1)]
            malha('calcada', vs, fs2, mat_ext('calcada', V, '#8d8a84', '#77756f', .08), liso=False)
        ch = mat_ext('chao_cidade', V, '#59605a', '#47553f', .03)
        malha('chao', [(-30000 if not lado_mar else 0, -4000, 0)] * 0 + [(costa(y, V) + 60 + x, y, 1.5) for y in range(y0 - 900, y1 + 700, 100) for x in (0, 9000)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range((y1 - y0 + 1600) // 100 - 1)], ch) if lado_mar else malha('chao', [(-9000, -500, 0), (9000, -500, 0), (9000, 12000, 0), (-9000, 12000, 0)], [(0, 1, 2, 3)], ch)
        # morros
        mm = mat_ext('morro', V, morro[0], morro[1], .012, bump=6)
        def serra(xc, yc, W, Dp, H, sd):
            n1, n2 = 70, 26; vs = []
            for i in range(n1 + 1):
                for j in range(n2 + 1):
                    x, y = (i / n1 - .5) * 2, (j / n2 - .5) * 2; e_ = max(0, 1 - x * x) ** .8 * max(0, 1 - y * y)
                    z = H * e_ * (.55 + .75 * (.5 + .5 * mnoise.fractal(Vector((x * 2.2 + sd, y * 1.4, sd)), .8, 2, 6))); vs.append((xc + x * W / 2, yc + y * Dp / 2, z - 3))
            malha('morro', vs, [(i * (n2 + 1) + j, (i + 1) * (n2 + 1) + j, (i + 1) * (n2 + 1) + j + 1, i * (n2 + 1) + j + 1) for i in range(n1) for j in range(n2)], mm)
        if lado_mar and praia:
            ye = y1; serra(costa(ye, V) + 500, ye + 700, 2600, 1300, 300, 3.); serra(costa(ye, V) - 700, ye + 1500, 2400, 1000, 210, 8.); serra(2600, 1500, 2600, 4200, 420, 5.)
        elif not lado_mar: serra(-1500, 5200, 6000, 1500, 260, 4.); serra(2800, 5600, 5600, 1600, 330, 9.)
        # torres
        if cidade:
            ps = [mat_predio('predio%d' % i, V, c, acesas=acesas * q.uniform(.7, 1.3), forca=forca, vao=q.choice([1.8, 2.6, 3.4, 5]), cheio=q.choice([.62, .78, .9]), alto=q.uniform(.5, .74)) for i, c in enumerate(paredes)]
            y = y0
            while y < y1:
                fil = 5 if lado_mar else 1
                for f in range(fil):
                    if q.random() > (.93 - .1 * f) * densidade: continue
                    x = costa(y, V) + 78 + f * 62 + q.uniform(-8, 8); torre_ = (x, y + q.uniform(-10, 10))
                    if math.hypot(*torre_) < dist_min: continue
                    _torre(torre_, q.uniform(*alt_pred) * (1.12 if f == 0 else 1 - .08 * f), q, ps)
                y += q.uniform(30, 46)
        if not lado_mar:
            ps = [D.materials['predio%d' % i] for i in range(len(paredes))]
            for i in range(int(520 * densidade)):
                y = 110 + 3200 * q.random() ** 1.5; x = q.uniform(-.95, .95) * (y + 160)
                if math.hypot(x, y) < dist_min: continue
                _torre((x, y), q.uniform(*alt_pred) * q.choice([.35, .5, 1, 1]), q, ps)
    for o in set(D.objects) - antes: o.lightgroup = 'base'; o.visible_shadow = False
    return V
def _torre(p, H, q, ps):
    w, d = q.uniform(15, 25), q.uniform(15, 27); m = q.choice(ps); H = round(H / 3.05) * 3.05
    with em(p[0], p[1], 1.5, q.choice([0, 0, 0, 90]) + q.uniform(-7, 7)):
        caixa(w * 1.35, d * 1.25, 9.15, (0, 0, 0), m, ch=0, off=(0, 0)); caixa(w, d, H, (0, 0, 0), m, ch=0 if q.random() < .6 else 2.5, off=(0, 0), seg=3)
        t = q.random()
        if t < .45: caixa(w * .28, d * 1.06, H + 3, (w * q.choice([-.3, .3]), 0, 0), q.choice(ps), ch=0, off=(0, 0))
        caixa(w * .7, d * .7, 6.1, (0, 0, H), m, ch=0, off=(0, 0)); caixa(w * .3, d * .35, 4, (0, 0, H + 6.1), m, ch=0, off=(0, 0))
        if t > .55:                                    # sacadas de verdade nas torres próximas
            if math.hypot(*p) < 900:
                for i in range(3, int(H / 3.05)): caixa(w * .55, 1.6, .9, (w * .1, -d / 2 - .8, i * 3.05 - .25), m, ch=0, off=(0, 2))

# ------------------------------------------------------------------ modelos do Poly Haven
def modelo(k, nomes=None, loc=(0, 0, 0), rz=0, s=1., mat=None, zera=True):
    p = f'{CACHE}/mod/{k}/{k}.blend'
    with D.libraries.load(p) as (a, b): b.objects = [n for n in a.objects if nomes is None or n in nomes]
    os_ = [o for o in b.objects if o and o.type == 'MESH']; out = []
    base = Vector((os_[0].location.x, os_[0].location.y, 0)) if zera and os_ else Vector((0, 0, 0))
    for o in os_:
        mw = Matrix.Translation(o.location - base) @ o.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*o.scale, 1))
        bpy.context.scene.collection.objects.link(o); o.parent = None
        o.matrix_world = _M[-1] @ Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Scale(s, 4) @ mw
        if mat: o.data.materials.clear(); o.data.materials.append(mat)
        out.append(o)
    return out

# ------------------------------------------------------------------ câmera e render
def camera(loc, alvo, lente=26, shift=None, foco=None, f=None, nome='deitada'):
    """Câmera nivelada (prumadas retas): o alvo só dá o rumo; a altura do quadro vai no shift."""
    c = D.cameras.new(nome); o = D.objects.new(nome, c); bpy.context.scene.collection.objects.link(o); v = Vector(alvo) - Vector(loc); c.lens = lente; c.sensor_width = 36; c.sensor_fit = 'HORIZONTAL'
    dz = math.atan2(v.z, math.hypot(v.x, v.y)); v2 = Vector((v.x, v.y, 0)); o.location = loc; o.rotation_euler = v2.to_track_quat('-Z', 'Y').to_euler()
    c.shift_y = (math.tan(dz) * lente / 36) if shift is None else shift; c.clip_start = .05; c.clip_end = 60000
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = foco or v.length
    return o

def configurar(w, h, amostras, limiar=.035):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = amostras; cy.use_adaptive_sampling = True; cy.adaptive_threshold = limiar; cy.adaptive_min_samples = 12
    cy.use_denoising = False; cy.max_bounces = 9; cy.diffuse_bounces = 4; cy.glossy_bounces = 4; cy.transmission_bounces = 6; cy.transparent_max_bounces = 16; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; cy.sample_clamp_direct = 40; cy.blur_glossy = .6; cy.use_light_tree = True
    sc.render.threads_mode = 'AUTO'; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.resolution_percentage = 100; sc.render.use_persistent_data = False; sc.render.film_transparent = False
    sc.view_settings.view_transform = 'Raw' if 'Raw' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'
    bpy.context.view_layer.cycles.denoising_store_passes = True

def renderizar(cam, saida):
    """Um render com os três grupos de luz separados, sem denoise; grava <saida>.cru.exr em luz linear (o limpar.py faz o denoise)."""
    sc = bpy.context.scene; sc.camera = cam; nt = D.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = nt; sc.render.use_compositing = True
    rl = nt.nodes.new('CompositorNodeRLayers'); rl.scene = sc
    fo = nt.nodes.new('CompositorNodeOutputFile'); fo.directory = os.path.dirname(saida); fo.file_name = os.path.basename(saida) + '.cru'
    fo.format.media_type = 'MULTI_LAYER_IMAGE'; fo.format.file_format = 'OPEN_EXR_MULTILAYER'; fo.format.color_depth = '16'; fo.format.exr_codec = 'ZIP'
    for g, p, t in (('base', 'Combined_base', 'RGBA'), ('luz', 'Combined_luz', 'RGBA'), ('cena', 'Combined_cena', 'RGBA'), ('normal', 'Denoising Normal', 'VECTOR'), ('albedo', 'Denoising Albedo', 'RGBA')):
        fo.file_output_items.new(t, g); nt.links.new(rl.outputs[p], fo.inputs[g])
    bpy.ops.render.render(write_still=False)

def pontos(cam, w, h):
    from bpy_extras.object_utils import world_to_camera_view as wv
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = w, h; bpy.context.view_layer.update(); out = []; dg = bpy.context.evaluated_depsgraph_get()
    for t, n, p in APAR:
        q = wv(sc, cam, Vector(p))
        if q.z <= 0 or not (.02 < q.x < .98 and .02 < q.y < .98): continue
        o = cam.location.copy(); d = Vector(p) - o; dist = d.length; d.normalize(); livre = True; ini = o
        for _ in range(8):
            ok, loc, nn, ix, ob, mm = sc.ray_cast(dg, ini, d)
            if not ok or (loc - o).length > dist - .30: break
            mt = ob.material_slots[0].material.name if ob.material_slots and ob.material_slots[0].material else ''
            if 'vidro' in mt or 'voil' in mt: ini = loc + d * .005; continue
            livre = False; break
        if livre: out.append({'tipo': t, 'nome': n, 'x': round(q.x * 100, 1), 'y': round((1 - q.y) * 100, 1)})
    return out

def translucido_folha(nome='folha_verde', c='#3f6b2c', c2='#6f9a3a'):
    if nome in _mats: return _mats[nome]
    m, nt, b, o = _base(nome); L = nt.links.new; uv = _no(nt, 'ShaderNodeUVMap', uv_map='UV'); w = _no(nt, 'ShaderNodeTexWave', i_Scale=14, i_Distortion=1.5); L(uv.outputs[0], w.inputs[0]); mx = _no(nt, 'ShaderNodeMix', data_type='RGBA'); mu = _no(nt, 'ShaderNodeMath', operation='MULTIPLY'); mu.inputs[1].default_value = .35; L(w.outputs[1], mu.inputs[0]); L(mu.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = cor(c); mx.inputs[7].default_value = cor(c2); L(mx.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .38; t = _no(nt, 'ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = cor('#8fb544'); x = _no(nt, 'ShaderNodeMixShader'); x.inputs[0].default_value = .28; L(b.outputs[0], x.inputs[1]); L(t.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); _mats[nome] = m; return m
