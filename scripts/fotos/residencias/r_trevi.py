"""Trevi (ilustrativo): apartamento urbano no Batel, nogueira, estante de fora a fora, tapete e chuva lá fora."""
from moveis import *
def _mats():
    return dict(piso=tex('espinha', 'herringbone_parquet', 1.9, c='#66503d', mist=0.12, rug_max=.66, relevo=.5, brilho=.3), noz=tex('noz_c', 'american_walnut_veneer', 1.5, c='#6b5544', mist=0.14, relevo=.2, var=.07), verde=tex('garrafa_v', 'velour_velvet', .5, c='#46604f', veludo=.7, relevo=.5), couro=tex('conhaque', 'fabric_leather_01', .65, c='#76583f', mist=0.12, rug=.8, relevo=.6), la=tex('la_c', 'wool_boucle', .32, c='#d3c4ab', relevo=1.3, veludo=.3, plano=True), most=tex('ferrug', 'rough_linen', 0.76, c='#a65a30', veludo=.3), pare=liso('parede_c', '#cdbfa9', .9, bump=.05, esc=120), pes=tex('cort_c', 'rough_linen', 0.76, c='#a99a84', veludo=.2), lin=translucido('voil_c', '#ece3d3', .15, .5))
def _fora(rz, ox, oy, alt=22):
    V = vista(alt=alt, rz=rz, k=.62, nevoa='#a9b3bb', L=420, fn=.55, lado_mar=False, praia=False, acesas=.12, forca=.8, origem=(ox, oy), alt_pred=(16, 78), dist_min=170, densidade=1.0, paredes=('#8a8782', '#7c7a78', '#948c82', '#9a9791', '#6e7175', '#80675a'), morro=('#4a5a50', '#5a6a5e'), seed=9); ceu('kloofendal_overcast_puresky', .50, .80, gira=0, teto=3, tint=(.80, .92, 1.10))
    with em(ox, oy, -alt, rz):
        q = random.Random(3); base = modelo('jacaranda_tree', ['jacaranda_tree_LOD1'], (0, 0, 0), 0, 1)[0]
        for i in range(12): o = base.copy(); bpy.context.scene.collection.objects.link(o); o.matrix_world = N._M[-1] @ Matrix.Translation((-75 + i * 14 + q.uniform(-4, 4), q.uniform(34, 88), 0)) @ Matrix.Rotation(q.uniform(0, 6), 4, 'Z') @ Matrix.Scale(q.uniform(.7, 1.0), 4); o.lightgroup = 'base'
        D.objects.remove(base)
    return V
def gotas(p0, p1, z0, z1, n=900, sd=1):
    """Gotas e escorridos no lado de fora do vidro."""
    q = random.Random(sd); vs, fs = [], []; S, K = 10, 4
    for i in range(n):
        u, z = q.random(), q.uniform(z0, z1); r = q.uniform(.0012, .0042) * (1 if q.random() < .85 else 1.5); al = 1 if q.random() < .93 else q.uniform(6, 26); x = p0[0] + (p1[0] - p0[0]) * u; b = len(vs)
        for j in range(K):
            a = PI / 2 * j / (K - 1)
            for k in range(S): c = 2 * PI * k / S; zz = math.sin(c); vs.append((x + r * math.cos(a) * math.cos(c), p0[1] + .006 + r * .55 * math.sin(a), z + r * math.cos(a) * zz * (al if zz > 0 else 1)))
        for j in range(K - 1):
            for k in range(S): fs.append((b + j * S + k, b + (j + 1) * S + k, b + (j + 1) * S + (k + 1) % S, b + j * S + (k + 1) % S))
    o = malha('gotas', vs, fs, vidro_solido('vidro_gota')); o.lightgroup = 'base'; return o
def estante(L, H, m, cols=5, sd=2, prof=.34, bx=.62, luz='cena'):
    """Estante de nogueira de fora a fora, frente para -Y, x de 0 a L."""
    q = random.Random(sd); w = L / cols; e = .032; caixa(L, .015, H, (L / 2, -.008, 0), m['noz'], 0, 'z'); caixa(L, prof + .06, bx - .06, (L / 2, -(prof + .06) / 2, .06), m['noz'], .003, 'x'); caixa(L, prof, .06, (L / 2, -prof / 2 + .03, 0), M_preto(), 0)
    for i in range(cols * 2): caixa(w / 2 - .004, .018, bx - .09, (w / 4 + i * w / 2, -(prof + .068), .075), m['noz'], .002, 'z')
    caixa(L, prof + .09, .03, (L / 2, -(prof + .09) / 2, bx), m['noz'], .003, 'x')
    for i in range(cols + 1): caixa(e, prof, H - bx - .03, (min(L - e / 2, max(e / 2, i * w)), -prof / 2, bx + .03), m['noz'], .002, 'z')
    caixa(L, prof, .10, (L / 2, -prof / 2, H - .10), m['noz'], .002, 'x'); zs = [bx + .03] + [bx + .03 + (H - bx - .13) * k / 4 for k in (1, 2, 3)]; vao = (H - bx - .13) / 4 - e
    for i in range(cols):
        for k, z in enumerate(zs):
            xa = i * w + e / 2 + .01
            if k: caixa(w - e, prof - .01, e, ((i + .5) * w, -prof / 2, z - e), m['noz'], .002, 'x')
            area(((i + .5) * w, -.035, z + vao - .01), (12, 0, 0), w - .08, .012, 1.5, 2700, luz); t = q.random(); W = w - e - .03; r0 = rnd.getstate(); base = z + .002
            if t < .55: fila((xa, -prof + .10, base), W * q.uniform(.55, .96), 0, h=(vao * .55, vao * .86))
            elif t < .72: fila((xa + W * .42, -prof + .10, base), W * .5, 0, h=(vao * .55, vao * .84)); vaso(q.choice(['ovo', 'bojo', 'cilindro']), (xa + W * .18, -.17, base), liso(q.choice(['ca1', 'ca2']), q.choice(['#cfc4b2', '#5b4a3c']), .7, bump=.2), vao / .40)
            elif t < .86: z2 = pilha((xa + W * .35, -.18, base), 3, 0, .27, .20); vaso('tigela', (xa + W * .35, -.18, z2), M_latao(), .55); vaso('alto', (xa + W * .80, -.17, base), liso('ca3', '#8d9a86', .6, bump=.15), vao / .52)
            else: vaso(q.choice(['bojo', 'ovo']), (xa + W * .3, -.17, base), liso('ca4', '#e2d8c6', .8, bump=.2), vao / .36); vaso('cilindro', (xa + W * .7, -.17, base), liso('ca5', '#46423c', .6), vao / .42)
def sala():
    m = _mats(); X, Y, Z = 6.0, 4.9, 2.72; _fora(28, 3, 5)
    cx(-.7, X + .3, -.8, Y + .3, -.03, 0, m['piso'], 0); cx(X, X + .3, -.5, Y, 0, Z + .4, m['pare'], 0); cx(-.7, X + .3, -.8, -.5, 0, Z + .4, m['pare'], 0); cx(-.75, -.45, -.8, Y + .3, 0, Z + .4, m['pare'], 0)
    # parede com três janelas em requadro de nogueira
    ja = [(.55, 1.75), (2.35, 3.55), (4.15, 5.35)]; z0, z1 = .48, 2.42; xs = [-.5] + [v for j in ja for v in j] + [X + .3]
    for i in range(0, 8, 2): cx(xs[i], xs[i + 1], Y, Y + .30, 0, Z + .4, m['pare'], 0)
    for a, b in ja:
        cx(a, b, Y, Y + .30, 0, z0, m['pare'], 0); cx(a, b, Y, Y + .30, z1, Z + .4, m['pare'], 0); janela((a, Y + .22), (b, Y + .22), z0, z1, 1, perf=.05); gotas((a, Y + .22), (b, Y + .22), z0, z1, 700, int(a * 10))
        for q in ((a - .035, a + .018), (b - .018, b + .035)): cx(q[0], q[1], Y - .02, Y + .2, z0 - .035, z1 + .035, m['noz'], .003, 'z')
        for q in ((z0 - .035, z0 + .012), (z1 - .012, z1 + .035)): cx(a, b, Y - .03, Y + .2, q[0], q[1], m['noz'], .003, 'x')
    forro_sanca(-.45, X, -.5, Y, Z, (.65, .45, .6, .45), W=5.5, K=2700)
    with em(-.42, -.45, 0, 90): estante(Y + .40, Z, m, 5)
    cx(-.4, X, Y - .015, Y, 0, .10, m['pare'], .002)
    cortina((.12, Y - .14), (.50, Y - .14), .012, Z, m['pes'], .10, .045, 1); cortina((1.86, Y - .14), (2.26, Y - .14), .012, Z, m['pes'], .10, .045, 2, marca='Cortina'); cortina((3.64, Y - .14), (4.06, Y - .14), .012, Z, m['pes'], .10, .045, 3)
    tapete(3.5, 2.7, tex('tapete_c', 'poly_wool_herringbone', .55, c='#b9a68a', mist=0.08, relevo=1.6, veludo=.2), (2.75, 2.75, 0), 0); 
    with em(2.95, 4.05, 0, 0): sofa(2.55, m['verde'], .95, 2, viv=m['verde'], pe='metal', mpe=M_latao(), alto_ass=.43, almof=((-.80, .5, .5, m['most'], 5, 1), (-.42, .52, .34, m['la'], -5, 2), (.82, .5, .5, m['la'], -4, 3)))
    with em(1.05, 2.35, .018, 62): poltrona_quadro(m['couro'], m['noz'], .74, .78, m['la'])
    mesa_org(1.10, .74, .36, m['noz'], m['noz'], (2.95, 2.65, .018), 4, 2.5, .04); pilha((2.72, 2.70, .378), 3, 14); vaso('bojo', (3.22, 2.62, .378), liso('ca4', '#e2d8c6', .8, bump=.2), .75); galhos((3.22, 2.62, .58), 7, .40, sd=5, flor=liso('bot_c', '#c98a4f', .8))
    cil(.036, .085, (2.95, 2.46, .378), liso('xic', '#ded3c0', .5), .006); luminaria_pe((.55, 3.45, 0), 20, 1.62, .21, M_latao()); mesa_lateral(m['noz'], M_latao(), .21, .52, (4.55, 4.2, 0)); abajur((4.55, 4.2, .52), 13, .16, .5, liso('base_ab', '#5b4a3c', .5, bump=.1))
    manta('trevi', .95, 1.5, (3.95, 3.80, .86), tex('manta_c', 'knitted_fleece', .4, c='#c8b494', relevo=1.2, veludo=.4), [o for o in D.objects if o.name.startswith('macio')][-12:], rot=(0, 0, 4), n=44, esp=.007, quadros=60)
    keypad((5.68, Y, 1.25), 0, '#d9cfbf'); termostato((3.85, Y, 1.45), 0) if False else None
    for x, y in ((1.3, .8), (3.0, .8), (4.7, .8), (1.3, 2.4), (4.6, 2.6)): spot((x, y, Z), 11, 2700, 'luz', 64, furo=False)
    return dict(cam=camera((5.35, -.25, 1.28), (1.75, 4.2, 1.14), 23, foco=4.6, f=2.2), pe=camera((4.9, -.35, 1.30), (1.75, 4.1, 1.16), 31, foco=4.6, f=2.2, nome='pe'), foco=(2.9, 3.9, .8),
        ganhos=dict(base=1.7, luz=1.2, cena=1.25), alt='Sala ilustrativa urbana e aconchegante: estante de nogueira, sofá verde, poltrona de couro, tapete e a chuva na janela.')
def dois():
    """Jardim de inverno: varanda fechada com vista para a chuva."""
    m = _mats(); X, Y, Z = 2.9, 5.2, 2.7; _fora(62, 0, 2)
    tj = tex('tijolo_c', 'stone_tile_wall', 1.3, c='#a08d78', mist=0.12, relevo=.8); fe = M_preto()
    piso_tabuas(0, X, -1.2, Y, m['noz'], .14, 1.8, 'y'); cx(X, X + .3, -1.2, Y, 0, Z + .4, m['pare'], 0); cx(-.3, X + .3, Y, Y + .3, 0, Z + .4, tj, 0); cx(-.3, X + .3, -1.5, -1.2, 0, Z + .4, m['pare'], 0); cx(-.3, X + .3, -1.5, Y + .3, Z + .1, Z + .3, M_teto(), 0)
    w = .13; [cx(.10 + i * w, .10 + (i + 1) * w - .008, -1.2, Y, Z, Z + .02, m['noz'], .002, 'y', seg=1) for i in range(int((X - .2) / w))]; cx(.1, X - .15, -1.2, Y, Z + .021, Z + .05, liso('sombra', '#241a12', .9), 0); fita((X - .10, -1), (X - .10, Y - .05), Z + .05, 6, 'luz', 2700, (0, 0, 0), .03); cx(0, .10, -1.2, Y, Z - .06, Z + .1, fe, .003)
    # caixilho de ferro em quadros e gotas
    janela((0, -1.2), (0, Y), .0, Z - .06, 6, perf=.045, prof=.06); [cx(-.03, .03, -1.2, Y, z, z + .028, fe, .002, 'y') for z in (.52, 1.55)]
    with em(0, 0, 0, 90): gotas((-1.2 + .0, 0), (Y, 0), .05, Z - .1, 5200, 3)
    # parede do fundo: prateleiras com luz
    for z in (.95, 1.45, 1.95): cx(.55, X - .25, Y - .24, Y, z, z + .032, m['noz'], .003, 'x'); fita((.6, Y - .05), (X - .3, Y - .05), z - .004, 5, 'cena', 2700, (0, 0, 0), .012)
    fila((.62, Y - .22, .982), .75, 0); vaso('ovo', (1.62, Y - .13, .982), liso('ca4', '#e2d8c6', .8, bump=.2), .85); folhagem((2.25, Y - .13, .982), 'fern_02', 'd', .55, 40, .08, .13, liso('vaso_c', '#4b443d', .7, bump=.2)); fila((1.35, Y - .22, 1.482), .9, 0); folhagem((.80, Y - .13, 1.482), 'calathea_orbifolia_01', 'c', .75, 80, .09, .14, liso('ca4', '#e2d8c6', .8, bump=.2)); folhagem((2.2, Y - .13, 1.982), 'fern_02', 'a', .62, 10, .09, .13, liso('ca3', '#8d9a86', .6, bump=.15)); vaso('bojo', (1.55, Y - .13, 1.982), liso('ca2', '#5b4a3c', .7, bump=.2), .85); pilha((.95, Y - .13, 1.982), 3, 5, .24, .18)
    cx(.55, X - .25, Y - .36, Y, .30, .56, m['noz'], .005, 'x'); [cx(x, x + .003, Y - .3612, Y - .36, .31, .55, M_preto(), 0) for x in (1.23, 1.92)]; modelo('wicker_basket_02', ['wicker_basket_02_base'], (.85, Y - .19, .56), 0, 1.); vaso('tigela', (2.2, Y - .19, .56), M_latao(), .8)
    # canto de leitura
    tapete(2.0, 2.5, tex('tapete_c', 'poly_wool_herringbone', .55, c='#b9a68a', mist=0.08, relevo=1.6, veludo=.2), (1.55, 2.95, 0), 0)
    with em(1.95, 3.30, .018, -38): poltrona_quadro(m['couro'], m['noz'], .80, .82, m['la'], m['couro'])
    with em(1.18, 2.52, .018, -38): macio(.56, .46, .14, (0, 0, .26), m['couro'], r=.05, coroa=.02, vivo=m['couro']); [tubo([(sx * .20, sy * .15, .27), (sx * .24, sy * .19, 0)], .013, m['noz'], suave=False) for sx in (-1, 1) for sy in (-1, 1)]
    manta('trevi_pe', .55, 1.0, (1.18, 2.52, .52), tex('manta_c', 'knitted_fleece', .4, c='#c8b494', relevo=1.2, veludo=.4), [o for o in D.objects if o.name.startswith('macio')][-1:] + [caixa(5, 5, .02, (1.5, 2.5, -.0), None)], rot=(0, 0, 52), n=34, esp=.008, quadros=55); D.objects.remove([o for o in D.objects if o.name.startswith('caixa') and not o.data.materials][-1])
    luminaria_pe((2.55, 4.05, 0), 26, 1.62, .20); mesa_lateral(m['noz'], M_latao(), .20, .50, (2.52, 2.62, .0)); pilha((2.50, 2.66, .50), 2, 20, .24, .17); cil(.036, .085, (2.56, 2.52, .50), liso('xic', '#ded3c0', .5), .006)
    strelitzia((.48, 4.45, 0), 2.1, 9, 3, .21, .40, liso('vaso_c', '#4b443d', .7, bump=.2)); pachira((.42, 1.75, 0), 1.0, 120, .19, .34, liso('ca4', '#e2d8c6', .8, bump=.2)); folhagem((.42, 3.30, 0), 'calathea_orbifolia_01', 'a', .95, 30, .17, .28, liso('ca3', '#8d9a86', .6, bump=.15)); folhagem((.38, 2.0, 0), 'fern_02', 'c', .8, 70, .16, .44, liso('vaso_c', '#4b443d', .7, bump=.2)) if False else None
    for y in (1.2, 2.6, 4.0): globo((.62, y, 2.16), .075, 5, Z, M_latao(), 'luz', marca=y == 2.6)
    keypad((X, 1.35, 1.25), -90, '#d9cfbf'); quadro_relevo((X, 2.95, 1.62), 1.05, 1.35, -90, '#d2c3aa', m['noz']); [spot((X - .42, y, Z), 16, 2700, 'luz', 50, alvo=(X, y, 1.4)) for y in (2.95, .9)]; painel((X, 5.2), (X, -1.2), 0, .92, m['noz'], 9, grao='z', prof=.022, fundo=False); cx(X - .05, X, -1.2, 5.2, .92, .95, m['noz'], .003, 'y')
    return dict(cam=camera((2.15, -.95, 1.32), (1.12, 5.2, 1.10), 24, foco=4.2, f=2.5), pe=camera((2.15, -1.0, 1.34), (1.30, 5.2, 1.16), 32, foco=4.2, f=2.5, nome='pe'), foco=(1.9, 3.3, .7), ganhos=dict(base=1.7, luz=1.2, cena=1.1),
        alt='Jardim de inverno ilustrativo: poltrona de couro, plantas, livros com luz e a chuva escorrendo no vidro.')
