"""Móveis, luminárias e peças próprias (desenho genérico, nenhuma grife)."""
from nucleo import *
import nucleo as N

# ---------------------------------------------------------------- varredura estofada
def varre(pts, larg, alt, mat, z=0, r=.06, tampa=.10, topo=None, nome='varre', cheio=0, seg=9, sub=1, incl=0.):
    """Corpo de seção retangular arredondada ao longo de um caminho no plano. larg/alt podem ser função de t (0..1). incl = quanto o topo abre para fora."""
    P = [Vector((p[0], p[1], 0)) for p in pts]; n = len(P); ac = [0]
    for i in range(1, n): ac.append(ac[-1] + (P[i] - P[i - 1]).length)
    L = ac[-1]; st = []
    k = 7; ini = [tampa * (1 - math.cos(PI / 2 * i / k)) for i in range(k)]
    st = ini + [tampa + (L - 2 * tampa) * i / max(8, int(L / .07)) for i in range(max(8, int(L / .07)) + 1)] + [L - x for x in ini[::-1]]
    f = lambda v, t: v(t) if callable(v) else v
    vs, fs = [], []; m = 4 * (seg + 1); cs = rnd.random() * 50
    for d in st:
        i = max(1, min(n - 1, next((j for j in range(1, n) if ac[j] >= d), n - 1))); u = (d - ac[i - 1]) / max(1e-9, ac[i] - ac[i - 1]); c = P[i - 1].lerp(P[i], u)
        def tg(j): return (P[min(n - 1, j + 1)] - P[max(0, j - 1)]).normalized()
        T = tg(i - 1).lerp(tg(i), u).normalized(); nrm = Vector((-T.y, T.x, 0)); t = d / L; W, H = f(larg, t), f(alt, t)
        e = min(1, min(d, L - d) / tampa); enc = tampa * (1 - math.sqrt(max(0, 1 - (1 - e) ** 2))); rr = min(r, W * .49, H * .49); hw, hh = W / 2 - enc * .9, H / 2 - enc * .9; hw = max(hw, .004); hh = max(hh, .004); rr = min(rr, hw, hh)
        for q, (sx, sy, a0) in enumerate(((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))):
            for j in range(seg + 1):
                a = math.radians(a0 + 90 * j / seg); x = sx * (hw - rr) + rr * math.cos(a); y = sy * (hh - rr) + rr * math.sin(a)
                x += cheio * math.copysign(1, x) * max(0, 1 - (y / hh) ** 2) * (abs(x) / hw); zz = z + H / 2 + y; nn = .003 * mnoise.noise(Vector((d * 6 + cs, x * 6, zz * 6)))
                p = c + nrm * (x + incl * (y + H / 2) + nn); vs.append((p.x, p.y, zz + nn))
    for i in range(len(st) - 1):
        for j in range(m): fs.append((i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m))
    fs += [tuple(range(m)), tuple(range((len(st) - 1) * m, len(st) * m))[::-1]]
    fs = [q[::-1] for q in fs]
    return malha(nome, vs, fs, mat, sub=sub)
def arco(cxx, cyy, r, a0, a1, n=40): return [(cxx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cyy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def prisma(pts, h, mat, loc=(0, 0, 0), ch=.004, grao='x', rot=(0, 0, 0)):
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts]); r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in r['geom']:
        if isinstance(v, bmesh.types.BMVert): v.co.z = h
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ed = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6]
    bmesh.ops.bevel(bm, geom=ed, offset=ch, segments=3, profile=.5, affect='EDGES'); me = D.meshes.new('prisma'); bm.to_mesh(me); bm.free(); uvm(me, grao); me.shade_smooth(); me.materials.append(mat)
    o = D.objects.new('prisma', me); m = o.modifiers.new('n', 'WEIGHTED_NORMAL'); return poe(o, loc, rot)
def superelipse(w, d, p=2.6, n=96, org=0., s=0.):
    out = []
    for i in range(n):
        a = 2 * PI * i / n; c, q = math.cos(a), math.sin(a); k = 1 + org * math.sin(2 * a + s) + org * .6 * math.sin(3 * a + 1.3 * s); out.append((math.copysign(abs(c) ** (2 / p), c) * w / 2 * k, math.copysign(abs(q) ** (2 / p), q) * d / 2 * k))
    return out

# ---------------------------------------------------------------- estofados
def sofa(w, mat, d=1.0, nseat=3, bracos=(1, 1), hb=.60, viv=None, almof=(), pe='rodape', alto_ass=.42, larg_b=.22, enc=True, mpe=None, chaise=0, hbr=None):
    """Sofá modular baixo, de frente para -Y, centrado em x, encosto em y=+d/2."""
    mpe = mpe or M_preto(); hbr = hbr or alto_ass + .14; z0 = .07 if pe == 'rodape' else .14
    if pe == 'rodape': caixa(w - .16, d - .16, .08, (0, 0, 0), mpe, .003)
    else:
        for sx in (-1, 1):
            for sy in (-1, 1): cil(.013, z0 + .01, (sx * (w / 2 - .12), sy * (d / 2 - .12), 0), mpe, .002, 24)
            tubo([(sx * (w / 2 - .12), -(d / 2 - .12), z0 - .012), (sx * (w / 2 - .12), (d / 2 - .12), z0 - .012)], .011, mpe, suave=False)
    hbase = .17; bl, br = larg_b * bracos[0], larg_b * bracos[1]
    macio(w, d, hbase, (0, 0, z0), mat, r=.045, coroa=0, ruga=.003, lados=.004, n=30)
    if bracos[0]: macio(larg_b, d, hbr - z0 - .02, (-w / 2 + larg_b / 2, 0, z0 + .02), mat, r=.065, coroa=.012, ruga=.004, vivo=viv, lados=.01)
    if bracos[1]: macio(larg_b, d, hbr - z0 - .02, (w / 2 - larg_b / 2, 0, z0 + .02), mat, r=.065, coroa=.012, ruga=.004, vivo=viv, lados=.01)
    x0, x1 = -w / 2 + bl + .003, w / 2 - br - .003; tb = .20
    macio(x1 - x0, tb, hb - z0 - .02, ((x0 + x1) / 2, d / 2 - tb / 2, z0 + .02), mat, r=.065, coroa=.012, ruga=.004, lados=.006, n=30)
    ws = (x1 - x0) / nseat; ds = d - tb - .0; hs = alto_ass - z0 - hbase + .012
    for i in range(nseat):
        xc = x0 + ws * (i + .5); macio(ws - .008, ds + .02, hs, (xc, -d / 2 + ds / 2 - .012, z0 + hbase - .012), mat, r=.055, coroa=.022, ruga=.006, vivo=viv, lados=.006)
        if enc: macio(ws - .03, .19, .42, (xc + rnd.uniform(-.006, .006), d / 2 - tb - .075, alto_ass + .012), mat, r=.075, coroa=.012, ruga=.010, rot=(-11, 0, rnd.uniform(-1.2, 1.2)), vivo=viv, lados=.022)
    if chaise:
        s = chaise; lx = abs(chaise); xc = (x1 - ws / 2) if s > 0 else (x0 + ws / 2)
        macio(ws + (br if s > 0 else bl), lx, hbase, (xc + (br if s > 0 else -bl) / 2, -d / 2 - lx / 2, z0), mat, r=.045, coroa=0, ruga=.003, lados=.004)
        macio(ws + (br if s > 0 else bl) - .008, lx - .01, hs, (xc + (br if s > 0 else -bl) / 2, -d / 2 - lx / 2 - .01, z0 + hbase - .012), mat, r=.055, coroa=.022, ruga=.006, vivo=viv, lados=.006)
    for (x, wa, ha, m2, gz, sd) in almof:
        travesseiro(wa, ha, (x, d / 2 - tb - .24 - (.10 if enc else 0) + (.06 if ha < .42 else 0), alto_ass + ha * .455), m2, (68, 0, gz), sd)

def poltrona_barril(mat, r=.40, h=.70, mpe=None, almof=None, giro=True, ab=235, mass=None):
    """Poltrona de concha, frente para -Y."""
    mpe = mpe or M_preto(); a0 = 90 - ab / 2
    hf = lambda t: (h - .10) * (.70 + .30 * math.sin(PI * t) ** .8)
    varre(arco(0, 0, r - .055, a0, a0 + ab, 60), .115, hf, mat, z=.10, r=.055, tampa=.06, incl=-.05)
    torno([(0, 0), (r - .13, 0), (r - .10, .03), (r - .10, .26), (r - .125, .30), (r - .2, .318), (0, .325)], mass or mat, (0, -.045, .105), 72)
    if giro: torno([(0, 0), (r - .14, 0), (r - .135, .006), (r - .15, .016), (.06, .022), (.05, .11), (0, .11)], mpe, (0, 0, 0), 64, sub=0)
    if almof: travesseiro(.46, .30, (0, .13, .56), almof, (70, 0, 0), 5)

def poltrona_quadro(mat, mad, w=.74, d=.78, almof=None, viv=None):
    """Poltrona de estrutura de madeira com almofadas soltas, frente para -Y."""
    for sx in (-1, 1):
        x = sx * (w / 2 - .02)
        caixa(.034, .044, .56, (x, -d / 2 + .05, 0), mad, .012, 'z', seg=4); caixa(.034, .044, .60, (x, d / 2 - .12, 0), mad, .012, 'z', seg=4, rot=(-7, 0, 0))
        caixa(.052, d - .02, .026, (x, -.02, .555), mad, .012, 'y', seg=4); caixa(.030, d - .16, .040, (x, -.03, .245), mad, .010, 'y', seg=3)
    for y in (-d / 2 + .09, d / 2 - .16): caixa(w - .06, .030, .045, (0, y, .24), mad, .010, 'x', seg=3)
    for i in range(5): caixa(.03, .018, .50, (-w * .32 + i * w * .16, d / 2 - .10, .28), mad, .007, 'z', rot=(-16, 0, 0))
    caixa(w - .05, .024, .05, (0, d / 2 + .055, .745), mad, .010, 'x', rot=(-16, 0, 0), seg=3)
    macio(w - .09, d - .16, .15, (0, -.05, .285), mat, r=.05, coroa=.022, ruga=.006, rot=(3, 0, 0), vivo=viv); macio(w - .10, .15, .50, (0, d / 2 - .175, .415), mat, r=.055, coroa=.01, ruga=.008, rot=(-15, 0, 0), vivo=viv, lados=.02)
    if almof: travesseiro(.44, .28, (0, d / 2 - .32, .60), almof, (68, 0, 0), 5)

def cadeira(mat, mpe=None, w=.50, ab=170, hb=.80, madeira=None):
    """Cadeira de jantar estofada, frente para -Y."""
    mpe = mpe or M_preto()
    for sx in (-1, 1):
        for sy in (-1, 1):
            tubo([(sx * .175, sy * .17, .43), (sx * .215, sy * .215, 0)], .0105 if not madeira else .015, madeira or mpe, suave=False)
    prisma(superelipse(w, w * .98, 3.2), .012, mpe, (0, 0, .418), .003); macio(w, w * .98, .075, (0, 0, .425), mat, r=.036, coroa=.014, ruga=.003, forma=lambda p, a, b, c: _arred(p, w / 2, w * .49))
    varre(arco(0, -.02, w / 2 - .012, 90 - ab / 2, 90 + ab / 2, 40), .042, lambda t: .20 + .10 * math.sin(PI * t) ** 1.2, mat, z=hb - .30, r=.02, tampa=.03, incl=-.12)
    for a in (55, 125): tubo([(math.cos(math.radians(a)) * (w / 2 - .02), math.sin(math.radians(a)) * (w / 2 - .02) - .02, .40), (math.cos(math.radians(a)) * (w / 2 + .012), math.sin(math.radians(a)) * (w / 2 + .012) - .02, hb - .14)], .009, madeira or mpe, suave=False)
def _arred(p, hx, hy, e=3.4):
    u, v = p.x / hx, p.y / hy; m = max(abs(u), abs(v))
    if m < 1e-6: return p
    k = m / ((abs(u) ** e + abs(v) ** e) ** (1 / e)); k = 1 + (k - 1) * min(1, m) ** 2; return (p.x * k, p.y * k, p.z)
def banqueta(mat, mpe=None, h=.66):
    mpe = mpe or M_preto()
    for sx in (-1, 1):
        for sy in (-1, 1): tubo([(sx * .13, sy * .13, h), (sx * .19, sy * .19, 0)], .010, mpe, suave=False)
    tubo([(-.172, -.172, .22), (.172, -.172, .22), (.172, .172, .22), (-.172, .172, .22)], .007, mpe, fecha=True, suave=False)
    macio(.42, .40, .075, (0, 0, h), mat, r=.036, coroa=.012, ruga=.003, forma=lambda p, a, b, c: _arred(p, .21, .20))
    varre(arco(0, -.02, .195, 10, 170, 40), .04, lambda t: .10 + .10 * math.sin(PI * t) ** 1.2, mat, z=h + .10, r=.019, tampa=.03, incl=-.1)
    for a in (50, 130): tubo([(math.cos(math.radians(a)) * .17, math.sin(math.radians(a)) * .17 - .02, h), (math.cos(math.radians(a)) * .20, math.sin(math.radians(a)) * .20 - .02, h + .2)], .008, mpe, suave=False)

def tapete(w, d, mat, loc=(0, 0, 0), rz=0, h=.018):
    return macio(w, d, h, loc, mat, r=.0085, coroa=.0, ruga=.0025, lados=.004, rot=(0, 0, rz), n=60, nome='tapete')
def cama(w, d, mroupa, mlen, mbase, mcab, manta_m=None, chave='cama', cab=True):
    """Cama com a cabeceira em y=+d/2."""
    caixa(w - .3, d - .3, .10, (0, 0, 0), M_preto()); macio(w + .06, d + .04, .24, (0, 0, .10), mbase, r=.05, coroa=0, ruga=.003, lados=.004)
    col = macio(w, d, .28, (0, 0, .335), mlen, r=.08, coroa=.01, ruga=.003, lados=.004)
    manta(chave, w + .66, d * .72, (0, -d * .14 - .02, .70), mroupa, [col, caixa(w + 1.6, d + 1.6, .02, (0, 0, .13), None)], esp=.028, n=64, rig=.7, quadros=60)
    D.objects.remove([o for o in D.objects if o.name.startswith('caixa') and not o.data.materials][-1])
    for sx in (-1, 1):
        travesseiro(.74, .50, (sx * w * .245, d / 2 - .20, .82), mlen, (60, 0, sx * 2), 11 + sx, 1.1); travesseiro(.72, .48, (sx * w * .24, d / 2 - .37, .79), mroupa, (54, 0, -sx * 3), 13 + sx, 1.1)

# ---------------------------------------------------------------- mesas
def mesa_tambor(r, h, mat, loc=(0, 0, 0), frisos=False):
    if frisos:
        n = 72; pts = []
        for i in range(n * 6): a = 2 * PI * i / (n * 6); k = r - .012 + .009 * abs(math.sin(a * n / 2)); pts.append((k * math.cos(a), k * math.sin(a)))
        prisma(pts, h - .03, mat, loc, .001, 'z')
        torno([(0, 0), (r - .004, 0), (r, .004), (r, .026), (r - .004, .03), (0, .03)], mat, (loc[0], loc[1], loc[2] + h - .03), 96, sub=0)
    else: torno([(0, 0), (r - .03, 0), (r - .012, .006), (r, .03), (r, h - .016), (r - .005, h - .004), (r - .016, h), (0, h)], mat, loc, 96, sub=0)
def mesa_org(w, d, h, mt, mp, loc=(0, 0, 0), rz=0, p=2.4, org=.05, s=.5, esp=.035):
    with em(*loc, rz):
        prisma(superelipse(w, d, p, org=org, s=s), esp, mt, (0, 0, h - esp), .008)
        for x, y in ((-.27, .1), (.27, .14), (.02, -.24)): cil(.045, h - esp, (x * w, y * d * 1.1, 0), mp, .004, 40)
def mesa_ret(w, d, h, mt, mp, loc=(0, 0, 0), rz=0, esp=.03, grao='x'):
    with em(*loc, rz):
        caixa(w, d, esp, (0, 0, h - esp), mt, .004, grao); q = .014
        for sx in (-1, 1):
            tubo([(sx * (w / 2 - .06), -d / 2 + .04, h - esp), (sx * (w / 2 - .06), -d / 2 + .04, q), (sx * (w / 2 - .06), d / 2 - .04, q), (sx * (w / 2 - .06), d / 2 - .04, h - esp)], .011, mp, suave=False)
def mesa_lateral(mt, mp, r=.21, h=.50, loc=(0, 0, 0)):
    torno([(0, 0), (r - .004, 0), (r, .004), (r, .014), (r - .004, .018), (0, .018)], mt, (loc[0], loc[1], loc[2] + h - .018), 72, sub=0); cil(.011, h - .02, (loc[0], loc[1], loc[2] + .008), mp, .001, 24); torno([(0, 0), (r * .68, 0), (r * .69, .004), (r * .66, .010), (0, .012)], mp, loc, 64, sub=0)

# ---------------------------------------------------------------- luminárias
def abajur(loc, W=14, r=.15, h=.52, corpo=None, cup=None, g='cena', nome='Abajur'):
    x, y, z = loc; corpo = corpo or M_latao(); cup = cup or translucido('cupula', '#f3e7d3', 0, .55)
    torno([(0, 0), (.07, 0), (.075, .006), (.07, .014), (.016, .02), (.010, .05), (.009, h - .2), (0, h - .2)], corpo, loc, 48, sub=0)
    c = torno([(r * .80, h), (r, h - .21)], cup, loc, 72, sub=0); m = c.modifiers.new('e', 'SOLIDIFY'); m.thickness = .002
    ponto((x, y, z + h - .11), W, 2700, g, .035); aparelho('luz', nome, (x, y, z + h - .1))
def luminaria_pe(loc, W=22, h=1.55, r=.19, corpo=None, g='cena', arco_=0, rz=0, nome='Luminária de piso'):
    corpo = corpo or M_latao(); cup = translucido('cupula', '#f3e7d3', 0, .55)
    with em(*loc, rz):
        torno([(0, 0), (.14, 0), (.142, .006), (.138, .016), (.012, .02), (0, .02)], corpo, (0, 0, 0), 64, sub=0)
        if arco_:
            tubo([(0, 0, .015), (0, 0, h * .55), (0, 0, h), (arco_ * .35, 0, h + .22), (arco_ * .8, 0, h + .16), (arco_, 0, h - .02)], .0095, corpo, res=16); x = arco_
            torno([(.0, .13), (.05, .128), (.12, .09), (.165, .02), (.17, 0), (.166, 0), (.158, .02), (.115, .084), (.05, .12), (0, .122)], corpo, (x, 0, h - .15), 72)
            torno([(0, .0), (.035, .01), (.048, .04), (.035, .07), (0, .08)], grupo_em('bulbo_' + g, '#ffd9a8', 14, g), (x, 0, h - .125), 32); D.objects[-1] if False else None
            spot((x, 0, h - .13), W * 3, 2700, g, 120, furo=False, r=.05); aparelho('luz', nome, (x, 0, h - .06))
        else:
            tubo([(0, 0, .015), (0, 0, h - .1)], .008, corpo, suave=False); c = torno([(r * .86, h), (r, h - .30)], cup, (0, 0, 0), 72, sub=0); c.modifiers.new('e', 'SOLIDIFY').thickness = .002
            ponto((0, 0, h - .15), W, 2700, g, .04); aparelho('luz', nome, (0, 0, h - .15))
def grupo_em(nome, c, f, g): return emissor(nome, c, f)
def globo(loc, r, W, fio_ate, mat_fio=None, g='luz', K=2800, marca=True):
    """Pendente de globo opalino."""
    o = torno([(r * math.sin(PI * i / 24), -r * math.cos(PI * i / 24)) for i in range(25)], emissor('opalino_' + g, '#ffe0b8', 5), loc, 64); grupo(o, g); o.visible_shadow = False; o.visible_glossy = False
    mf = mat_fio or M_latao(); cil(.018, .035, (loc[0], loc[1], loc[2] + r - .012), mf, .003, 32); tubo([(loc[0], loc[1], loc[2] + r), (loc[0], loc[1], fio_ate)], .0022, M_preto(), suave=False); ponto(loc, W, K, g, r)
    if marca: aparelho('luz', 'Pendente', loc)
def pendente_linear(p0, p1, z, teto, W=60, g='luz', corpo=None, h=.035):
    corpo = corpo or M_preto(); v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x)); c = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    with em(c[0], c[1], z, a):
        caixa(L, .028, h, (0, 0, 0), corpo, .003); f = caixa(L - .01, .020, .002, (0, 0, -.0015), emissor('fita_vista_' + g, '#ffdcb0', 14), 0); grupo(f, g); area((0, 0, -.01), (0, 0, 0), L, .03, W, 2900, g)
        for s in (-1, 1): tubo([(s * L * .42, 0, h), (s * L * .42, 0, teto - z)], .0015, M_preto(), suave=False)
    aparelho('luz', 'Pendente linear', (c[0], c[1], z + .01))
def fita(p0, p1, z, W, g='luz', K=2900, rot=(180, 0, 0), larg=.02, vista_=False):
    """Fita de LED de p0 a p1; rot padrão aponta para cima."""
    v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x))
    with em((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, z, a): return area((0, 0, 0), rot, L, larg, W * L, K, g)

# ---------------------------------------------------------------- arquitetura
def forro_sanca(x0, x1, y0, y1, z, b=(.7, .7, .7, .7), alto=.20, mat=None, W=9, K=2900, g='luz', lados='xXyY', msup=None, esp=.07, ap=True):
    """Forro com sanca aberta: moldura rebaixada (b = larguras x0, x1, y0, y1) e a fita escondida atrás da aba."""
    mat = mat or M_teto(); bx0, bx1, by0, by1 = b; X0, X1, Y0, Y1 = x0 + bx0, x1 - bx1, y0 + by0, y1 - by1
    cx(x0 - .1, x1 + .1, y0 - .1, y1 + .1, z + alto + esp, z + alto + esp + .1, msup or mat, 0)
    if bx0: cx(x0, X0, y0, y1, z, z + esp, mat, .003)
    if bx1: cx(X1, x1, y0, y1, z, z + esp, mat, .003)
    if by0: cx(X0 - .002, X1 + .002, y0, Y0, z, z + esp, mat, .003)
    if by1: cx(X0 - .002, X1 + .002, Y1, y1, z, z + esp, mat, .003)
    q = .13; zf = z + esp + .02; m = .06
    if 'x' in lados and bx0: fita((X0 - q, Y0 - m), (X0 - q, Y1 + m), zf, W, g, K); cx(X0 - .012, X0, Y0, Y1, z + esp - .004, z + esp + .035, mat, .002)
    if 'X' in lados and bx1: fita((X1 + q, Y0 - m), (X1 + q, Y1 + m), zf, W, g, K); cx(X1, X1 + .012, Y0, Y1, z + esp - .004, z + esp + .035, mat, .002)
    if 'y' in lados and by0: fita((X0 - m, Y0 - q), (X1 + m, Y0 - q), zf, W, g, K); cx(X0, X1, Y0 - .012, Y0, z + esp - .004, z + esp + .035, mat, .002)
    if 'Y' in lados and by1: fita((X0 - m, Y1 + q), (X1 + m, Y1 + q), zf, W, g, K); cx(X0, X1, Y1, Y1 + .012, z + esp - .004, z + esp + .035, mat, .002)
def cortina(p0, p1, z0, z1, mat, passo=.13, amp=.055, sd=0, nome='cortina', marca=None):
    """Cortina em onda (wave), do trilho ao chão."""
    v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x)); n = max(12, int(L / passo * 14)); m = 16; vs, fs = [], []
    for i in range(n + 1):
        u = i / n * L
        for j in range(m + 1):
            t = j / m; fz = 2 * PI * u / passo + .55 * mnoise.noise(Vector((u * 1.7 + sd, t * .8, sd))) * (0.3 + t); am = amp * (.80 + .22 * t + .30 * mnoise.noise(Vector((u * 2.3 + sd, t * 1.1, 5 + sd))) * (.3 + t))
            vs.append((u + .012 * math.sin(2 * fz) + .02 * t * mnoise.noise(Vector((u * 3, t, sd + 9))), am * math.sin(fz) + .015 * t * mnoise.noise(Vector((u * 1.2, 0, sd))), z1 - (z1 - z0) * t))
    for i in range(n):
        for j in range(m): fs.append((i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j))
    with em(p0[0], p0[1], 0, a):
        o = malha(nome, vs, fs, mat); uv = o.data.uv_layers[0]
        for l in o.data.loops: k = l.vertex_index; uv.data[l.index].uv = ((k % (m + 1)) / m * (z1 - z0), (k // (m + 1)) / n * L * 1.9)
        caixa(L, .024, .016, (L / 2, 0, z1), M_teto(), .002)
        if marca: aparelho('cortina', marca, (L * .5, 0, z0 + (z1 - z0) * .5))
    return o
def janela(p0, p1, z0, z1, n=3, mat=None, perf=.045, prof=.07, vid=None, port=True, travessa=None):
    """Caixilho fino de p0 a p1 com n folhas; o lado de fora é a esquerda do sentido p0->p1."""
    mat = mat or M_preto(); vid = vid or vidro(); v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x))
    with em(p0[0], p0[1], 0, a):
        for z in ((z0, z1 - perf) + ((travessa,) if travessa else ())): caixa(L, prof, perf, (L / 2, 0, z), mat, .003)
        for i in range(n + 1): caixa(perf, prof, z1 - z0, (L * i / n, 0, z0), mat, .003)
        malha('vidro', [(0, 0, z0), (L, 0, z0), (L, 0, z1), (0, 0, z1)], [(0, 1, 2, 3)], vid, liso=False)
        if port: portal((L / 2, .12, (z0 + z1) / 2), (-90, 0, 0), L, z1 - z0)
def ripado(p0, p1, z0, z1, mat, passo=.045, larg=.028, prof=.022, fundo=None):
    v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x)); n = int(L / passo)
    with em(p0[0], p0[1], 0, a):
        caixa(L, .02, z1 - z0, (L / 2, .01, z0), fundo or mat, 0, 'z')
        for i in range(n): caixa(larg, prof, z1 - z0, ((i + .5) * L / n, -prof / 2, z0), mat, .004, 'z')
def painel(p0, p1, z0, z1, mat, n=4, junta=.003, prof=.03, grao='x', linhas=1, fundo=True):
    """Placas de pedra ou madeira com junta fina; a face olha para a direita do sentido p0->p1 (-Y local)."""
    v = Vector((p1[0] - p0[0], p1[1] - p0[1], 0)); L = v.length; a = math.degrees(math.atan2(v.y, v.x)); w = L / n; h = (z1 - z0) / linhas
    with em(p0[0], p0[1], 0, a):
        if fundo: caixa(L, .01, z1 - z0, (L / 2, .005, z0), liso('junta', '#4a4238', .9), 0)
        for i in range(n):
            for j in range(linhas): caixa(w - junta, prof, h - junta, (w * (i + .5), -prof / 2, z0 + h * j + junta / 2), mat, .0012, grao)

# ---------------------------------------------------------------- aparelhos
def keypad(loc, rz=0, c='#e9e6df', nome='Teclado de cenas', n=4):
    """Placa de cenas, face para -Y local."""
    with em(*loc, rz):
        caixa(.086, .010, .126, (0, -.005, -.063), liso('placa_' + c, c, .35), .0045, seg=3)
        for i in range(n): caixa(.058, .003, .020, (0, -.0108, .042 - i * .027 - .011), liso('tecla_' + c, c, .3), .0014)
        d = caixa(.004, .001, .004, (.022, -.0128, .040 - .004), emissor('pingo', '#ffcf9a', 6), 0); grupo(d, 'luz')
        aparelho('teclado', nome, (0, -.02, 0))
def termostato(loc, rz=0, nome='Termostato'):
    with em(*loc, rz, rx=90):
        torno([(0, 0), (.043, 0), (.045, .004), (.045, .016), (.042, .019), (0, .019)], M_inox(), (0, 0, 0), 64, sub=0); torno([(0, .0), (.038, 0), (.038, .0012), (0, .0014)], liso('vidro_preto', '#0a0a0c', .08), (0, 0, .019), 64, sub=0)
        pts = arco(0, 0, .030, 220, -40, 40); o = tubo([(x, y, .0208) for x, y in pts], .0011, emissor('anel_termo', '#ffb066', 5), suave=False); grupo(o, 'luz')
    aparelho('termostato', nome, (loc[0], loc[1], loc[2]))
def fechadura(loc, rz=0, nome='Fechadura'):
    with em(*loc, rz):
        caixa(.050, .022, .30, (0, -.011, -.15), M_preto(), .008, seg=4); d = caixa(.012, .001, .012, (0, -.0225, .08), emissor('pingo', '#ffcf9a', 6), 0); grupo(d, 'luz')
        tubo([(0, -.02, -.03), (0, -.055, -.03), (-.012, -.062, -.03), (-.13, -.062, -.03)], .008, M_preto(), res=6); aparelho('fechadura', nome, (0, -.03, 0))
def tv(loc, w, rz=0, tela=None, g='cena', forca=1.0, halo=True, nome='Tela', giraU=.2, vz=.45, W=30):
    h = w * 9 / 16
    with em(*loc, rz), em(0, -.045, 0):
        caixa(w + .012, .028, h + .012, (0, -.014, -h / 2 - .006), liso('tv', '#0b0b0d', .25), .003)
        o = malha('tela', [(-w / 2, -.0295, -h / 2), (w / 2, -.0295, -h / 2), (w / 2, -.0295, h / 2), (-w / 2, -.0295, h / 2)], [(0, 1, 2, 3)], mat_tela(tela or 'qwantani_dusk_2_puresky', forca, giraU, vz), liso=False)
        for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): o.data.uv_layers[0].data[i].uv = q
        grupo(o, g); area((0, -.05, 0), (-90, 0, 0), w * .95, h * .9, W * .35, g=g, c=(.9, .75, .8))
        if halo: [area((0, .015, s_ * h * .46), (180 if s_ > 0 else 0, 0, 0), w * .92, .02, W * .12, 2900, 'luz') for s_ in (-1, 1)]
        aparelho('tela', nome, (0, -.04, 0))
def mat_tela(hdr, forca, u0, v0):
    n = f'tela_{hdr}_{forca}'
    if n in N._mats: return N._mats[n]
    m, nt, b, o = N._base(n); L = nt.links.new; uv = _no2(nt, 'ShaderNodeUVMap', uv_map='UV'); mp = _no2(nt, 'ShaderNodeMapping'); mp.inputs['Location'].default_value = (u0, v0, 0); mp.inputs['Scale'].default_value = (.24, .27, 1); L(uv.outputs[0], mp.inputs[0]); i = _no2(nt, 'ShaderNodeTexImage', image=D.images.load(f'{CACHE}/hdr/{hdr}.hdr', check_existing=True)); L(mp.outputs[0], i.inputs[0]); e = _no2(nt, 'ShaderNodeEmission'); e.inputs[1].default_value = forca; L(i.outputs[0], e.inputs[0]); g = _no2(nt, 'ShaderNodeBsdfGlossy'); g.inputs[0].default_value = (.04, .04, .04, 1); g.inputs['Roughness'].default_value = .12; a = _no2(nt, 'ShaderNodeAddShader'); L(e.outputs[0], a.inputs[0]); L(g.outputs[0], a.inputs[1]); L(a.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; N._mats[n] = m; return m
_no2 = N._no

# ---------------------------------------------------------------- objetos
PAL_LIVRO = ('#d8cfc0', '#b9ad9a', '#8a8073', '#ece6da', '#5a5148', '#a3795a', '#3a3a3c', '#c9b799', '#7a3b2c', '#6d7467')
def livro(w, d, e, loc, c, rot=(0, 0, 0)):
    """Livro deitado: capa, lombada e miolo (sem texto)."""
    with em(loc[0], loc[1], loc[2]):
        o1 = caixa(w, d, .003, (0, 0, 0), c, .001, rot=rot); o2 = caixa(w, d, .003, (0, 0, e - .003), c, .001, rot=rot); caixa(w - .008, d - .010, e - .006, (0, 0, .003), liso('miolo', '#e9e1d0', .9, bump=.3, esc=400), 0, rot=rot)
        r = Matrix.Rotation(math.radians(rot[2]), 3, 'Z'); p = r @ Vector((-w / 2 + .002, 0, 0)); caixa(.004, d, e, tuple(p), c, .0015, rot=rot)
def pilha(loc, n=3, rz=0, w=.30, d=.23, pal=PAL_LIVRO):
    z = loc[2]
    for i in range(n):
        e = rnd.uniform(.022, .042); c = rnd.choice(pal); livro(w * (1 - .1 * i) * rnd.uniform(.95, 1), d * (1 - .1 * i), e, (loc[0] + rnd.uniform(-.006, .006), loc[1] + rnd.uniform(-.006, .006), z), liso('capa' + c, c, .6), (0, 0, rz + rnd.uniform(-5, 5))); z += e
    return z
def fila(loc, L, rz=0, pal=PAL_LIVRO, h=(.20, .29), inclina=True):
    """Livros em pé ao longo de X, lombada para -Y."""
    with em(*loc, rz):
        x = 0
        while x < L - .05:
            e, H, d = rnd.uniform(.016, .046), rnd.uniform(*h), rnd.uniform(.15, .19); c = liso('capa_' + (k := rnd.choice(pal)), k, .62); y = d / 2
            caixa(e, d - .006, H - .006, (x + e / 2, y + .003, .003), liso('miolo', '#e9e1d0', .9), 0); caixa(.0025, d, H, (x + .0012, y, 0), c, .0008); caixa(.0025, d, H, (x + e - .0012, y, 0), c, .0008); caixa(e, .006, H, (x + e / 2, .003, 0), c, .0025, seg=3)
            if rnd.random() < .3: caixa(e + .0004, .0005, .006, (x + e / 2, -.0002, H * .82), M_latao(), 0)
            x += e + .0012
VASO = {'bojo': [(0, 0), (.05, 0), (.058, .004), (.095, .07), (.105, .13), (.085, .20), (.045, .25), (.030, .275), (.034, .30), (.036, .302), (.028, .298), (.024, .27), (0, .10)],
        'alto': [(0, 0), (.06, 0), (.066, .005), (.075, .15), (.072, .30), (.050, .38), (.045, .40), (.040, .398), (.040, .37), (0, .2)],
        'tigela': [(0, 0), (.05, 0), (.055, .006), (.12, .04), (.165, .075), (.168, .078), (.162, .078), (.11, .046), (0, .018)],
        'ovo': [(0, 0), (.05, 0), (.06, .005), (.10, .09), (.098, .16), (.065, .22), (.058, .235), (.053, .233), (.055, .21), (0, .1)],
        'cilindro': [(0, 0), (.055, 0), (.06, .005), (.06, .20), (.057, .205), (.052, .2), (.052, .02), (0, .02)]}
def vaso(tipo, loc, mat, s=1.): 
    with em(*loc, s=s): return torno(VASO[tipo], mat, n=72)
def galhos(loc, n=9, h=.6, mat=None, flor=None, sd=1, abre=.5):
    """Ramos secos com botões: traço fino, sem repetição."""
    q = random.Random(sd); mat = mat or liso('galho', '#5d4a37', .8); flor = flor or liso('botao', '#efe6d4', .8)
    for i in range(n):
        a = 2 * PI * i / n + q.uniform(-.4, .4); t = q.uniform(.15, 1) * abre; H = h * q.uniform(.7, 1.05); pts = [(0, 0, -.08)]; x = y = 0
        for k in range(1, 6): x += math.cos(a) * t * H / 5 * (k / 3) + q.uniform(-.012, .012); y += math.sin(a) * t * H / 5 * (k / 3) + q.uniform(-.012, .012); pts.append((x, y, H * k / 5))
        tubo(pts, .0018, mat, loc=loc)
        for k in range(16):
            u = q.uniform(.35, 1) * 5; j = min(4, int(u)); f = u - j; p = Vector(pts[j]).lerp(Vector(pts[j + 1]), f); p += Vector([q.uniform(-.018, .018) for _ in range(3)]); r = q.uniform(.005, .010); torno([(0, -r), (r * .8, -r * .5), (r, .1 * r), (r * .6, r * .8), (0, r)], flor, (loc[0] + p.x, loc[1] + p.y, loc[2] + p.z), 8, sub=0)
def vaso_planta(loc, r, h, mat, forma='reto'):
    p = [(0, 0), (r * .82, 0), (r * .86, .01), (r, h - .012), (r - .004, h), (r - .02, h), (r - .024, h - .05), (0, h - .05)] if forma == 'reto' else [(0, 0), (r * .55, 0), (r * .62, .01), (r * .95, h * .35), (r, h * .55), (r * .88, h * .92), (r * .82, h), (r * .78, h), (r * .8, h - .06), (0, h - .06)]
    torno(p, mat, loc, 72, sub=0); t = torno([(r * .9, 0), (r * .5, .012), (0, .008)], liso('terra', '#2e241b', .95, bump=1, esc=70), (loc[0], loc[1], loc[2] + h - .055), 40)
def pachira(loc, s=1., rz=0, r=.20, h=.36, mat=None, v='d', forma='reto'):
    vaso_planta(loc, r, h, mat or liso('vaso_claro', '#d9d2c6', .7, bump=.15, esc=90), forma); modelo('pachira_aquatica_01', [f'pachira_aquatica_01_leaves_{v}', f'pachira_aquatica_01_bark_{v}'], (loc[0], loc[1], loc[2] + h - .06), rz, s)
def folhagem(loc, k='calathea_orbifolia_01', v='a', s=1., rz=0, r=.17, h=.26, mat=None, forma='bojo'):
    if r: vaso_planta(loc, r, h, mat or liso('vaso_claro', '#d9d2c6', .7, bump=.15, esc=90), forma)
    n = {'calathea_orbifolia_01': f'calathea_orbifolia_01_{v}', 'fern_02': f'fern_02_{v}', 'anthurium_botany_01': f'anthurium_botany_01_{v}'}[k]; modelo(k, [n], (loc[0], loc[1], loc[2] + (h - .06 if r else 0)), rz, s)
def folha_grande(L, W, mat, curva_=.5, fenda=0, loc=(0, 0, 0), rot=(0, 0, 0), sd=0):
    """Folha larga (tipo banana-de-jardim) com nervura e leve ondulação."""
    n, m = 26, 8; vs, fs = [], []
    for i in range(n + 1):
        t = i / n; w = W * math.sin(PI * min(1, t ** .72)) ** .75 * (1 if t < .98 else .4); a = curva_ * t * t * 1.5; x = L * t * math.cos(a * .8); z = L * (t * math.sin(.35) * 1.2 - curva_ * t * t * .8)
        for j in range(-m, m + 1): u = j / m; vs.append((x, w / 2 * u, z + abs(u) * w * .16 + .006 * math.sin(t * 46 + abs(u) * 3 + sd) * abs(u) - (.02 if j == 0 else 0) * W))
    k = 2 * m + 1
    for i in range(n):
        for j in range(2 * m): fs.append((i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1))
    return malha('folha', vs, fs, mat, loc=loc, rot=rot)
def strelitzia(loc, h=1.7, n=9, sd=1, vr=.22, vh=.40, mat=None, vz=True):
    q = random.Random(sd); mf = N.translucido_folha(); mt = liso('talo', '#5b7a3c', .5)
    if vz: vaso_planta(loc, vr, vh, mat or liso('vaso_claro', '#d9d2c6', .7, bump=.15, esc=90))
    z0 = loc[2] + (vh - .06 if vz else 0)
    for i in range(n):
        a = 360 * i / n * 1.0 + q.uniform(-22, 22); H = h * q.uniform(.45, .95); ab = q.uniform(.08, .30) * H; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); b = (loc[0] + c * .05, loc[1] + s * .05, z0); t = (loc[0] + c * ab, loc[1] + s * ab, z0 + H * .62)
        tubo([b, (loc[0] + c * ab * .35, loc[1] + s * ab * .35, z0 + H * .33), t], .008, mt); folha_grande(H * q.uniform(.40, .52), H * q.uniform(.17, .23), mf, q.uniform(.35, .95), loc=t, rot=(q.uniform(-18, 18), -q.uniform(28, 55), a), sd=i)

def piso_placas(x0, x1, y0, y1, mat, L=1.2, W=1.2, j=.002, z=0, desloc=0, sela=.25):
    cx(x0 - sela, x1 + sela, y0 - sela, y1 + sela, z - .05, z - .004, liso('rejunte', '#a89d8c', .9), 0); nx = int(math.ceil((x1 - x0) / L)) + 1; ny = int(math.ceil((y1 - y0) / W))
    for b in range(ny):
        for a in range(-1, nx):
            xa = x0 + a * L + (desloc * L if b % 2 else 0); u0, u1 = max(x0, xa), min(x1, xa + L); v0, v1 = y0 + b * W, min(y1, y0 + (b + 1) * W)
            if u1 - u0 > .02 and v1 - v0 > .02: cx(u0 + j / 2, u1 - j / 2, v0 + j / 2, v1 - j / 2, z - .02, z, mat, .0008, seg=1)
def piso_tabuas(x0, x1, y0, y1, mat, w=.20, L=2.2, eixo='x', z=0):
    """Assoalho de tábuas largas, cada uma com o seu desenho e tom."""
    u0, u1, v0, v1 = (x0, x1, y0, y1) if eixo == 'x' else (y0, y1, x0, x1); cx(x0 - .25, x1 + .25, y0 - .25, y1 + .25, z - .05, z - .004, liso('fresta', '#2b2018', .9), 0); b = 0; v = v0
    while v < v1 - .01:
        u = u0 - rnd.random() * L; ve = min(v1, v + w)
        while u < u1:
            l = L * rnd.uniform(.75, 1.15); a, c = max(u0, u), min(u1, u + l)
            if c - a > .02: cx(*((a, c, v, ve) if eixo == 'x' else (v, ve, a, c)), z - .02, z, mat, .0016, eixo, seg=1)
            u += l
        v += w
def quadro_relevo(loc, w, h, rz, c='#e4dccd', mold=None, sd=1):
    """Painel autoral em relevo de gesso, com moldura fina."""
    with em(*loc, rz):
        n = 110; m = int(n * h / w); vs, fs = [], []
        for i in range(n + 1):
            for j in range(m + 1):
                x, y = (i / n - .5) * w, (j / m - .5) * h; d = math.hypot(x + w * .18, y + h * .30); q = math.hypot(x - w * .32, y - h * .22); e = min(d, q * 1.25); r = .010 * (.5 + .5 * math.sin(e * 48)) * min(1, e * 6) + .0015 * mnoise.noise(Vector((x * 9, y * 9, sd))); vs.append((x, -.028 - r, y))
        for i in range(n):
            for j in range(m): fs.append((i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1))
        malha('relevo', vs, fs, liso('gesso', c, .92)); mo = mold or tex('mold', 'oak_veneer_01', 1.2, val=.8)
        for s in (-1, 1): caixa(.018, .048, h + .036, (s * (w / 2 + .009), -.024, -h / 2 - .018), mo, .002, 'z'); caixa(w, .048, .018, (0, -.024, (h / 2 if s > 0 else -h / 2 - .018)), mo, .002, 'x')
def porta(loc, rz, mat, w=.95, h=2.45, trava=True):
    """Porta lisa de piso a verga, face para -Y local."""
    with em(*loc, rz):
        caixa(w, .04, h, (0, -.02, 0), mat, .003, 'z')
        for s in (-1, 1): caixa(.03, .05, h + .03, (s * (w / 2 + .018), -.022, 0), M_preto(), .003)
        caixa(w + .066, .05, .03, (0, -.022, h + .003), M_preto(), .003)
        if trava: fechadura((w / 2 - .09, -.04, 1.08))
def sofa_curvo(cxx, cyy, r, a0, a1, mat, base=None, n=3, viv=None):
    """Sofá em arco; o assento olha para o centro. r = raio da linha do assento."""
    varre(arco(cxx, cyy, r, a0, a1, 70), .86, .05, base or M_preto(), z=.02, r=.01, tampa=.05); varre(arco(cxx, cyy, r + .02, a0, a1, 70), .98, .20, mat, z=.07, r=.05, tampa=.10)
    varre(arco(cxx, cyy, r + .39, a0, a1, 70), .22, lambda t: .56 + .07 * math.sin(PI * t) ** .7, mat, z=.13, r=.10, tampa=.14, incl=-.10)
    for i in range(n): b0 = a0 + (a1 - a0) * i / n; b1 = a0 + (a1 - a0) * (i + 1) / n; g = .25; varre(arco(cxx, cyy, r - .085, b0 + g, b1 - g, 40), .74, .175, mat, z=.262, r=.060, tampa=.055, cheio=.01)
def bandeja(loc, mat, r=.19):
    torno([(0, 0), (r - .01, 0), (r, .004), (r, .022), (r - .004, .024), (r - .008, .022), (r - .010, .008), (0, .008)], mat, loc, 72, sub=0)
def cobogo_luz(*a, **k): pass
def banheira(w, d, h, mat, loc=(0, 0, 0), rz=0, agua=True):
    """Banheira solta de borda fina."""
    P = 64; aneis = [(.80, .74, 0), (.82, .76, .004), (.86, .82, h * .25), (.94, .93, h * .7), (.995, .99, h - .008), (1, 1, h - .002), (.995, .99, h), (.965, .93, h), (.955, .92, h - .006), (.90, .84, h * .62), (.80, .70, h * .28), (.60, .50, .13), (.0, .0, .12)]; vs, fs = [], []
    for a, b, z in aneis: vs += [(x, y, z) for x, y in superelipse(w * max(a, 1e-3), d * max(b, 1e-3), 2.5, P)]
    for i in range(len(aneis) - 1):
        for k in range(P): fs.append((i * P + k, i * P + (k + 1) % P, (i + 1) * P + (k + 1) % P, (i + 1) * P + k))
    with em(*loc, rz):
        malha('banheira', vs, fs, mat, sub=1)
        if agua: prisma(superelipse(w * .925, d * .88, 2.5), .002, vidro('agua_ban', (.90, .965, .97, 1)), (0, 0, h * .74), .0005)
def toalha(loc, rz=0, n=3, mat=None, w=.36, d=.26):
    for i in range(n): macio(w, d, .055, (loc[0], loc[1], loc[2] + i * .052), mat, r=.026, coroa=.004, ruga=.004, rot=(0, 0, rz + i), n=16)
def torneira(loc, rz, mat, h=.28, av=.16, r=.011):
    with em(*loc, rz): cil(.024, .006, (0, 0, 0), mat, .001, 32); tubo([(0, 0, 0), (0, 0, h * .6), (0, 0, h), (0, -av * .5, h + .02), (0, -av, h), (0, -av, h - .05)], r, mat, res=12); tubo([(.03, 0, .03), (.06, 0, .035), (.09, 0, .04)], r * .6, mat)
def garrafa(loc, rot, c, s=1.):
    torno([(0, 0), (.034, 0), (.037, .004), (.037, .19), (.030, .215), (.0145, .245), (.0135, .30), (.015, .302), (.015, .315), (0, .316)], liso('gar' + c, c, .12, brilho=.7), loc, 24, rot=rot, sub=0)
