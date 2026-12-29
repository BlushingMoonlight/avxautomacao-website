"""Albamar (ilustrativo): varanda integrada, madeira clara, verde e o meio da tarde na praia."""
from moveis import *
def _mats():
    return dict(carv=tex('carv_claro', 'oak_veneer_01', 1.5, c='#b59c7c', mist=0.16, relevo=.25, var=.10), forro=tex('forro_mad', 'oak_veneer_01', 1.5, c='#ab967a', mist=0.16, relevo=.25, var=.14), piso=liso('cimento', '#cfc8bc', .38, bump=.03, esc=40), piso2=marmore('granilite', '#d3ccbf', '#b8ad9c', '#cbc3b5', .33, 1.2, .25), algod=tex('algod', 'rough_linen', 0.85, c='#e6dfd1', veludo=.15, var=.03), verde=tex('verde', 'rough_linen', 0.76, c='#7f8b66', veludo=.2), palha=tex('palha', 'wool_boucle', .4, c='#c7ab7e', relevo=1.5, plano=True), voil=translucido('voil_a', '#f6f2e9', .28, .55), corda=tex('corda', 'poly_wool_herringbone', .12, c='#bca888', relevo=1.5))
def _fora(rz, ox, oy, alt=17):
    V = vista(alt=alt, rz=rz, k=.45, nevoa='#d3dfe6', L=5200, fn=.95, mar=('#1f6b80', '#63b7b0'), acesas=0, cidade=False, origem=(ox, oy), c0=46, c1=-.12, c2=.00024, y1=1500, morro=('#365232', '#567549')); ceu('kloofendal_48d_partly_cloudy_puresky', 1.25, .55, gira=200, teto=9)
    q = random.Random(2); base = None        # copas das árvores da orla
    with em(ox, oy, -alt, rz):
        base = modelo('jacaranda_tree', ['jacaranda_tree_LOD1'], (0, 0, 0), 0, .42)[0]; L_ = []
        for x, y, s, a in ((-26, 34, .42, 20), (4, 40, .46, 130), (30, 46, .40, 250), (-52, 50, .40, 80), (54, 60, .44, 10), (18, 66, .42, 190), (-14, 60, .38, 300)):
            o = base.copy(); bpy.context.scene.collection.objects.link(o); xx = costa(y, V) + 46 + (x + 60) * .55; o.matrix_world = N._M[-1] @ Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Scale(s, 4) if False else N._M[-1] @ Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Scale(s * 1.9, 4); o.lightgroup = 'base'
        D.objects.remove(base)
    return V
def cadeira_corda(m):
    for sx in (-1, 1):
        for sy in (-1, 1): tubo([(sx * .20, sy * .19, .44), (sx * .235, sy * .225, 0)], .014, m['carv'], suave=False)
    macio(.50, .48, .06, (0, 0, .43), m['algod'], r=.028, coroa=.012, ruga=.003, forma=lambda p, a, b, c: _arr(p)); 
    for k in range(9): z = .56 + k * .027; tubo([(x, y, z) for x, y in arco(0, -.03, .262 + .0012 * k, 5, 175, 24)], .0085, m['corda'])
    for a in (6, 60, 120, 174): x, y = math.cos(math.radians(a)) * .262, math.sin(math.radians(a)) * .262 - .03; tubo([(x * .92, y * .92, .42), (x, y, .80)], .010, m['carv'], suave=False)
def _arr(p):
    from moveis import _arred
    return _arred(p, .25, .24)
def sala():
    m = _mats(); X, Y, YV, Z = 7.4, 5.8, 8.7, 2.8; _fora(6, 3.6, 8)
    piso_placas(-.05, X, -.6, YV, m['piso2'], 1.5, 1.5)
    cx(-.3, 0, -.6, YV, 0, Z + .4, M_branco(), 0); cx(X, X + .3, -.6, YV, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -.9, -.6, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -.9, YV, Z + .28, Z + .4, M_teto(), 0)
    # forro de réguas que segue até a varanda, solto das paredes, com a luz na folga
    w = .118; n = int((X - .9) / w)
    for i in range(n): cx(.45 + i * w, .45 + (i + 1) * w - .008, -.6, YV - .05, Z, Z + .02, m['forro'], .0025, 'y', seg=1)
    cx(.45, X - .45, -.6, YV - .05, Z + .021, Z + .05, liso('sombra', '#3a2c1d', .9), 0)
    for x, r in ((.33, 0), (X - .33, 0)): fita((x, -.5), (x, YV - .15), Z + .09, 6.5, 'luz', 3000)
    # caixilho recolhido e varanda
    cx(0, X, Y - .05, Y + .05, Z - .06, Z + .02, M_branco(), .003); 
    for x in (.04, .10, .16): janela((x, Y - .1), (x + .001, Y + .95), 0, Z - .06, 1, port=False, perf=.035, mat=liso('alum', '#d8d5cf', .4, .4), prof=.03) if False else None
    janela((0, Y), (1.25, Y), 0, Z - .05, 1, port=False, mat=liso('alum', '#cfcac2', .4, .3)); janela((X - 1.25, Y), (X, Y), 0, Z - .05, 1, port=False, mat=liso('alum', '#cfcac2', .4, .3)); portal((X / 2, YV + .1, 1.5), (-90, 0, 0), X, Z)
    malha('guarda', [(0, YV - .06, .05), (X, YV - .06, .05), (X, YV - .06, 1.08), (0, YV - .06, 1.08)], [(0, 1, 2, 3)], vidro('vidro_guarda', (.93, .965, .95, 1)), liso=False); caixa(X, .05, .03, (X / 2, YV - .06, 1.08), liso('alum', '#cfcac2', .4, .3), .008)
    cortina((.12, Y - .26), (1.35, Y - .26), .012, Z, m['voil'], .11, .065, 1, 'cortina_voil', 'Cortina'); cortina((X - 1.35, Y - .26), (X - .12, Y - .26), .012, Z, m['voil'], .11, .065, 6, 'cortina_voil', 'Cortina')
    # varanda: mesa e verde
    with em(3.75, 7.25, 0, 0):
        prisma(superelipse(2.1, .98, 3.0), .038, m['carv'], (0, 0, .712), .010); [torno([(0, 0), (.20, 0), (.205, .01), (.10, .22), (.09, .36), (.14, .70), (0, .712)], m['carv'], (s * .55, 0, 0)) for s in (-1, 1)]
        for x, y, a in ((-.55, -.72, 180), (.55, -.72, 176), (-.55, .74, 2), (.55, .74, -4), (-1.32, 0, 88), (1.32, 0, -91)):
            with em(x, y, 0, a): cadeira_corda(m)
        vaso('tigela', (.0, 0, .75), liso('cer_v', '#e9e2d4', .8, bump=.2), 1.05); [modelo('lemon', None, (dx, dy, .785 + dz), a, 1.) for dx, dy, dz, a in ((-.05, .02, 0, 10), (.045, .035, 0, 120), (.01, -.055, 0, 240), (.0, .01, .05, 60))]
        globo((0, 0, 1.78), .17, 12, Z, M_latao(), 'luz'); tubo([(0, 0, 1.95), (0, 0, Z)], .0065, M_preto(), suave=False); cil(.055, .03, (0, 0, Z - .03), M_preto(), .003)
    for i, x in enumerate(np.linspace(.5, X - .5, 9)): folhagem((x, YV - .36, 0), ['fern_02', 'anthurium_botany_01', 'calathea_orbifolia_01'][i % 3], ['b', 'a', 'a'][i % 3], 1.05, i * 67, .0 if 0 else .19, .38, liso('floreira', '#d6cebf', .8, bump=.15), 'reto') if x > X - 1.8 or 1.2 < x < 1.8 else None
    # estar
    tapete(4.4, 3.2, tex('tapete_a', 'wool_boucle', .45, c='#ddd2bd', relevo=1.6, veludo=.3, plano=True), (3.65, 3.1, 0))
    with em(1.05, 3.05, 0, 90): sofa(3.0, m['algod'], .98, 3, bracos=(1, 1), viv=m['algod'], almof=((-1.0, .5, .5, m['verde'], 5, 1), (-.58, .54, .34, m['palha'], -5, 2), (1.0, .5, .5, m['palha'], -4, 3)))
    for y, a in ((2.15, -84), (3.75, -98)):
        with em(5.55, y, .018, a): poltrona_quadro(m['algod'], m['carv'], viv=m['algod'])
    mesa_org(1.15, .95, .32, m['carv'], m['carv'], (3.3, 3.2, .018), 20, 2.2, .06); mesa_org(.62, .52, .42, m['piso2'], m['piso2'], (3.85, 2.42, .018), 70, 2.2, .05, 1.2, .03)
    pilha((3.2, 3.42, .338), 2, 60, pal=('#ece6da', '#6d7467', '#c9b799')); vaso('ovo', (3.45, 3.0, .338), liso('cer_v2', '#7c8568', .5, bump=.1), .9); folhagem((3.45, 3.0, .50), 'calathea_orbifolia_01', 'c', .75, 0, 0) if False else galhos((3.45, 3.0, .52), 8, .42, sd=8, flor=liso('botv', '#a9b58a', .8))
    painel((0, -.6), (0, 1.35), 0, Z, m['carv'], 3, grao='z', fundo=False); 
    with em(X, 4.0, 0, -90): caixa(2.9, .40, .34, (0, -.20, .22), m['carv'], .006, 'x'); [caixa(.003, .002, .32, (x, -.4005, .23), M_preto(), 0) for x in (-.725, 0, .725)]; ripado((-1.45, 0), (1.45, 0), .56, Z, m['carv'], .05, .032, .02); fita((-1.45, -.30), (1.45, -.30), Z - .01, 4.5, 'cena', 2800, (0, 0, 0), .02); vaso('alto', (-1.15, -.2, .56), liso('cer_v', '#e9e2d4', .8, bump=.2), .85); fila((.75, -.28, .56), .42, 0, ('#ece6da', '#6d7467', '#c9b799', '#a3795a')); fita((-1.4, -.2), (1.4, -.2), .215, 5, 'cena', 2800, (0, 0, 0), .02)
    strelitzia((6.72, 6.45, 0), 2.1, 10, 7, .23, .42, liso('floreira', '#d6cebf', .8, bump=.15))
    mesa_lateral(m['carv'], M_latao(), .21, .50, (.60, 4.86, 0)); abajur((.60, 4.86, .5), 14, .15, .48, liso('cer_v', '#e9e2d4', .8, bump=.2)); keypad((0.031, .9, 1.25), 90); termostato((X, 1.0, 1.4), -90)
    for x, y in ((1.55, 8.1), (5.85, 8.1), (.95, 7.2), (6.45, 7.2)): spot((x, y, .03), 12, 2700, 'cena', 100, alvo=(.2 if x < 3 else X - .2, y + .2, 1.6), furo=False)
    for x in (1.6, 3.7, 5.8):
        for y in (.8, 2.6, 4.4): spot((x, y, Z), 20, 3000, 'luz', 72)
    sol((.42, -.70, -.62), 5.5, .55, 5000)
    return dict(cam=camera((3.95, -.35, 1.28), (3.62, 8, 1.14), 22, foco=4.6, f=6.3), pe=camera((3.72, .95, 1.30), (3.62, 8, 1.12), 32, foco=4.0, f=6.3, nome='pe'), foco=(3.6, 5.5, 1.1),
        ganhos=dict(base=1.45, luz=.6, cena=1.2), alt='Sala ilustrativa integrada à varanda: forro e móveis de madeira clara, muito verde e a praia no meio da tarde.')
def dois():
    """Cozinha com ilha."""
    m = _mats(); X, Y, Z = 6.6, 4.6, 2.75; _fora(70, 0, 3)
    pt = marmore('quartzo', '#ebe6dc', '#b9a88d', '#ded7ca', .16, 1.3, .55); of = liso('laca', '#dfe0d2', .42, bump=.01); sal = liso('laca_verde', '#8a9279', .45, bump=.01)
    piso_placas(-.05, X, -2.2, Y, m['piso2'], 1.5, 1.5); cx(X, X + .3, -2.2, Y, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -2.5, -2.2, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, Y, Y + .3, 0, Z + .4, M_branco(), 0); forro_sanca(0, X, -2.2, Y, Z, (.5, .5, .5, .78), W=4.5, K=3000)
    janela((0, -2.2), (0, 3.6), 0, Z, 4, perf=.04, mat=liso('alum', '#cfcac2', .4, .3)); cx(-.3, .0, 3.6, Y, 0, Z + .4, M_branco(), 0); cx(-.25, 0, -2.2, Y, Z - .02, Z + .4, M_teto(), 0); cortina((.24, 2.75), (.24, 3.55), .012, Z, m['voil'], .11, .055, 3, 'cortina_voil', 'Cortina')
    # bancada do fundo
    yb = Y - .62; cx(.05, 4.55, yb + .05, Y, 0, .10, M_preto(), 0)
    for i in range(6): a = .05 + i * .75; [cx(a + .0015, a + .7485, yb, yb + .02, z0, z1, sal, .0025) for z0, z1 in ((.10, .36), (.364, .62), (.624, .86))]
    cx(.05, 4.55, yb + .02, Y, .10, .87, sal, 0); cx(.03, 4.56, yb - .02, Y, .88, .92, pt, .004); painel((.03, Y - .001), (4.56, Y - .001), .92, 1.62, pt, 2, prof=.015, fundo=False)
    cx(.05, 4.55, Y - .32, Y, 1.62, 1.65, m['carv'], .003, 'x'); fita((.1, Y - .10), (4.5, Y - .10), 1.612, 9, 'cena', 2900, (0, 0, 0), .015); cx(.05, 4.55, Y - .32, Y, 2.05, 2.08, m['carv'], .003, 'x'); fita((.1, Y - .10), (4.5, Y - .10), 2.042, 5, 'cena', 2900, (0, 0, 0), .015)
    for i, x in enumerate(np.linspace(.3, 4.3, 9)):
        c = liso('lc%d' % (i % 3), ('#e9e2d4', '#7c8568', '#c7ab7e')[i % 3], .55, bump=.1)
        if i in (2, 6): folhagem((x, Y - .17, 1.65), 'fern_02', 'd', .42, i * 40, .065, .11, c)
        elif i in (0, 4): [torno([(0, 0), (.06, 0), (.10, .028), (.105, .034), (.10, .034), (.055, .006), (0, .006)], c, (x, Y - .17, 1.65 + k * .012), 48, sub=0) for k in range(6)]
        elif i == 8: fila((x - .15, Y - .27, 1.65), .32, 0, ('#ece6da', '#6d7467', '#c9b799'), (.20, .26))
        else: vaso(('ovo', 'bojo', 'cilindro')[i % 3], (x, Y - .17, 1.65), c, .75)
        if i % 2: vaso(('tigela', 'alto', 'ovo')[i % 3], (x, Y - .17, 2.08), liso('lc%d' % ((i + 1) % 3), ('#e9e2d4', '#7c8568', '#c7ab7e')[(i + 1) % 3], .55, bump=.1), .75)
    caixa(.78, .46, .006, (3.25, Y - .30, .92), liso('cooktop', '#0c0c0e', .06, brilho=.7), .003); [tubo(arco(3.25 + dx, Y - .30 + dy, r, 0, 354, 40), .0006, liso('aro', '#55555a', .5), suave=False).location for dx, dy, r in ()]
    for dx, dy, r in ((-.22, .08, .09), (-.20, -.13, .07), (.18, 0, .12)): t = tubo([(3.25 + dx + r * math.cos(a), Y - .30 + dy + r * math.sin(a), .9262) for a in np.linspace(0, 6.1, 40)], .0007, liso('aro', '#6a6a70', .5), fecha=True)
    # torre de madeira com fornos
    cx(4.60, X, yb, Y, 0, Z, m['carv'], .003, 'z'); [cx(x, x + .003, yb - .0005, yb + .01, .1, Z, M_preto(), 0) for x in (5.25, 5.92)]
    for z, h in ((.80, .58), (1.42, .44)): cx(4.655, 5.205, yb - .022, yb, z, z + h, liso('forno', '#0d0d0f', .07, brilho=.7), .004); tubo([(4.72, yb - .05, z + h - .09), (5.14, yb - .05, z + h - .09)], .008, M_inox(), suave=False); [tubo([(xx, yb - .05, z + h - .09), (xx, yb - .02, z + h - .09)], .006, M_inox(), suave=False) for xx in (4.76, 5.10)]
    for x in (5.29, 5.96): tubo([(x, yb - .035, 1.0), (x, yb - .035, 1.55)], .007, M_latao(), suave=False)
    # ilha
    ix0, ix1, iy0, iy1 = 1.15, 4.35, 1.35, 2.45; cx(ix0, ix1, iy0, iy1, .88, .93, pt, .005); cx(ix0, ix0 + .05, iy0, iy1, 0, .88, pt, .005, 'y'); cx(ix1 - .05, ix1, iy0, iy1, 0, .88, pt, .005, 'y'); cx(ix0 + .05, ix1 - .05, iy0 + .34, iy1 - .02, .0, .88, m['carv'], .002, 'z'); ripado((ix0 + .06, iy0 + .335), (ix1 - .06, iy0 + .335), .03, .875, m['carv'], .046, .030, .02); fita((ix0 + .08, iy0 + .30), (ix1 - .08, iy0 + .30), .872, 5, 'cena', 2800, (0, 0, 0), .015)
    for x in (1.70, 2.40, 3.10, 3.80):
        with em(x, 1.18, 0, 180 + rnd.uniform(-7, 7)): banqueta(m['algod'], M_latao())
    torneira((2.35, 2.22, .93), 0, M_latao(), .30, .20); cx(2.0, 2.70, 1.72, 2.12, .924, .9305, liso('cuba', '#8f8a80', .3, .8), .003)
    modelo('wooden_bowl_01', None, (3.35, 1.85, .93), 0, 1.1); [modelo('lemon', None, (3.35 + dx, 1.85 + dy, .962 + dz), a, 1.) for dx, dy, dz, a in ((-.06, .02, 0, 10), (.05, .045, 0, 120), (.012, -.07, 0, 240), (0, .0, .055, 60))]
    caixa(.42, .26, .022, (1.62, 1.95, .93), m['carv'], .008, 'x', rot=(0, 0, 12)); vaso('alto', (3.95, 2.10, .93), liso('lc1', '#7c8568', .55, bump=.1), .75); galhos((3.95, 2.10, 1.2), 9, .45, sd=8, flor=liso('botv', '#a9b58a', .8))
    for x in (1.95, 2.75, 3.55): globo((x, 1.88, 1.78), .115, 14, Z + .2, M_latao(), 'luz')
    strelitzia((.62, 4.05 - .3, 0), 2.0, 9, 4, .20, .40, liso('floreira', '#d6cebf', .8, bump=.15))
    keypad((X, 2.2, 1.25), -90); termostato((X, 1.6, 1.4), -90)
    for x in (1.2, 3.0, 4.8): spot((x, 3.3, Z), 20, 3000, 'luz', 66); spot((x, -.3, Z), 18, 3000, 'luz', 72)
    sol((.74, .30, -.52), 5.0, .55, 5000)
    return dict(cam=camera((5.85, -1.55, 1.42), (2.35, 3.4, 1.12), 25, foco=4.2, f=6.3), pe=camera((5.2, -1.75, 1.42), (2.6, 3.4, 1.14), 32, foco=4.2, f=6.3, nome='pe'), foco=(2.9, 2.0, 1.0), ganhos=dict(base=1, luz=.9, cena=1.2),
        alt='Cozinha ilustrativa: ilha de pedra clara com frente ripada, armários verde-sálvia, prateleiras iluminadas e o sol da tarde.')
