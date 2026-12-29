"""Yachthouse (ilustrativo): fachada em curva, carvalho negro polido, bronze e a cidade ao entardecer."""
from moveis import *
def _mats():
    return dict(piso=tex('piso_esc', 'black_oak_veneer', 1.6, c='#46362a', mist=0.12, rug=.55, relevo=.2, verniz=.35, var=.16), noz=tex('noz_esc', 'smoked_walnut_veneer', 1.7, c='#553f2f', mist=0.14, rug=.6, relevo=.2, verniz=.25), velu=tex('velu', 'poly_wool_herringbone', .30, c='#8d7a68', veludo=.5, relevo=.5), couro=tex('couro', 'fabric_leather_01', .7, c='#7d5238', mist=0.16, rug=.8, relevo=.5), seda=tex('seda', 'rough_linen', 0.76, c='#a8653f', veludo=.4), claro=tex('claro', 'wool_boucle', .3, c='#cbbca6', relevo=1.2, veludo=.3, plano=True), nero=marmore('nero', '#1b1918', '#b59a74', '#2a2624', .10, 1.1, .75, '#8c8782'), bron=M_bronze())
def _fora(rz, ox, oy, cam=.55, gira=168, dmin=300):
    V = vista(alt=112, rz=rz, k=.55, nevoa='#c99a86', L=2500, fn=.40, mar=('#33454f', '#4d6a70'), acesas=.12, forca=1.0, paredes=('#77706b', '#6a6664', '#857a70', '#8d857c', '#5a5a5e'), origem=(ox, oy), c0=60, c1=-.12, c2=.00020, alt_pred=(45, 130), dist_min=dmin, morro=('#26332c', '#35443a')); ceu('rosendal_park_sunset_puresky', .55, cam * .85, gira=gira, teto=14); return V
C, R = (4.6, -4.5), 11.0
def _arcof(a): return (C[0] + R * math.cos(math.radians(a)), C[1] + R * math.sin(math.radians(a)))
def fachada(a0, a1, n, Z):
    P = [_arcof(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    for i in range(n): janela(P[i], P[i + 1], 0, Z, 1, perf=.032, prof=.09)
    return P
def sala():
    m = _mats(); Z = 3.05; _fora(4, 3, 6)
    piso_tabuas(-.1, 9.6, -.4, 6.6, m['piso'], .22, 2.6, 'x'); fachada(116, 62, 9, Z)
    cx(-.4, -.03, -.4, 5.45, 0, Z + .4, M_branco(), 0); cx(-.4, 10, -.7, -.4, 0, Z + .4, m['noz'], 0); cx(9.7, 10, -.7, 6, 0, Z + .4, M_branco(), 0)
    # forro: placa lisa com rasgo em curva junto à fachada
    cx(-.4, 10, -.7, 7.2, Z + .22, Z + .32, M_teto(), 0)
    pin = [(C[0] + (R - .85) * math.cos(math.radians(a)), C[1] + (R - .85) * math.sin(math.radians(a))) for a in np.linspace(118, 60, 60)]
    prisma([(-.4, -.7)] + [p for p in pin] + [(10, -.7)], .07, M_teto(), (0, 0, Z), .003)
    pf = [(C[0] + r * math.cos(math.radians(a)), C[1] + r * math.sin(math.radians(a))) for r, s in ((R - .34, 1), (R + .3, -1)) for a in np.linspace(118, 60, 60)[::s]]; prisma(pf, .07, M_teto(), (0, 0, Z), .003)
    for a in np.linspace(114, 64, 15):
        q = _r = R - .97; p = (C[0] + q * math.cos(math.radians(a)), C[1] + q * math.sin(math.radians(a))); area((p[0], p[1], Z + .10), (180, 0, a - 90), .62, .02, 7, 2800)
    # parede de nogueira com nicho de bar
    ripado((-.0, 5.3), (0, 3.72), 0, Z, m['noz'], .048, .030, .024); ripado((0, 1.22), (0, -.4), 0, Z, m['noz'], .048, .030, .024)
    cx(-.02, .02, 1.22, 3.72, 2.35, Z, m['noz'], .002, 'y'); cx(-.02, .02, 1.22, 3.72, 0, .02, m['noz'], 0)
    cx(-.02, .40, 1.22, 3.72, .10, .86, m['noz'], .003, 'y'); cx(-.02, .43, 1.20, 3.74, .86, .90, m['nero'], .003, 'y')
    for y in (1.85, 2.47, 3.10): cx(.400, .4015, y - .0015, y + .0015, .11, .85, M_preto(), 0)
    cx(-.028, -.005, 1.22, 3.72, .90, 2.35, m['noz'], 0, 'y')
    for z in (1.36, 1.84):
        cx(-.02, .24, 1.24, 3.70, z, z + .022, m['bron'], .002, 'y'); fita((.12, 1.28), (.12, 3.66), z - .004, 6, 'cena', 2700, (0, 0, 0), .015)
    fita((.14, 1.28), (.14, 3.66), 2.335, 7, 'cena', 2700, (0, 0, 0), .015)
    vc, amb = vidro_solido('cristal'), vidro_solido('ambar', '#c98a4a')
    for i in range(7): torno([(0, 0), (.032, 0), (.036, .003), (.040, .09), (.0385, .09), (.034, .012), (0, .012)], vc, (.11, 1.42 + i * .105, 1.382), 32)
    for i, (y, h) in enumerate(((2.5, .24), (2.66, .20), (2.80, .27), (3.3, .22), (3.44, .25))): torno([(0, 0), (.040, 0), (.044, .004), (.045, h * .6), (.016, h * .76), (.014, h), (.0, h)], amb if i % 2 else liso('garrafa', '#1c2620', .1, brilho=.7), (.11, y, 1.382), 32)
    fila((.03, 2.35, 1.862), .75, 90, ('#3a3a3c', '#8a8073', '#5a5148', '#a3795a', '#d8cfc0'), (.18, .27)); vaso('ovo', (.12, 3.2, 1.862), m['bron'], .8); vaso('alto', (.12, 1.55, 1.862), liso('cer_pr', '#23201e', .55), .8)
    bandeja((.2, 1.75, .90), m['bron'], .16); vaso('bojo', (.2, 3.25, .90), liso('cer_cl', '#cfc3b0', .7, bump=.2), .9)
    # estar
    tapete(4.6, 3.9, tex('tapete_y', 'knitted_fleece', .8, c='#6e6156', relevo=1.2, veludo=.3), (4.0, 3.1, 0), 8)
    sofa_curvo(4.35, 2.65, 1.95, 78, 205, m['velu'], n=3)
    for a, w, h, mt, sd in ((95, .5, .5, m['seda'], 1), (112, .52, .34, m['claro'], 2), (180, .5, .5, m['claro'], 3), (192, .46, .46, m['seda'], 1)):
        r_ = 2.10; travesseiro(w, h, (4.35 + r_ * math.cos(math.radians(a)), 2.65 + r_ * math.sin(math.radians(a)), .43 + h * .45), mt, (66, 0, a - 90), sd)
    torno([(0, 0), (.50, 0), (.505, .005), (.505, .29), (.50, .295), (0, .295)], m['bron'], (4.35, 2.55, .018), 128, sub=0); torno([(0, 0), (.555, 0), (.56, .004), (.56, .026), (.555, .03), (0, .03)], m['nero'], (4.35, 2.55, .313), 128, sub=0)
    mesa_tambor(.27, .46, m['noz'], (5.02, 2.05, .018), True); pilha((4.52, 2.40, .343), 2, 35, pal=('#3a3a3c', '#8a8073', '#d8cfc0')); vaso('tigela', (4.18, 2.68, .343), m['bron'], 1.)
    with em(6.35, 2.75, .0, -98): poltrona_barril(m['couro'], .41, .74, M_bronze())
    luminaria_pe((2.0, 4.72, 0), 20, 1.60, .20, m['bron'], rz=0); vaso_ = strelitzia((.75, 4.75, 0), 2.1, 9, 5, .24, .44, liso('vaso_esc', '#2b2826', .6, bump=.2))
    pes = tex('cort_esc', 'rough_linen', 0.76, c='#7a6a5a', veludo=.2); P0, P1 = _arcof(63.5), _arcof(68.5); cortina((P1[0], P1[1] - .28), (P0[0], P0[1] - .28), .01, Z, pes, .12, .06, 4, marca='Cortina'); P2, P3 = _arcof(114.2), _arcof(110); cortina((P2[0], P2[1] - .30), (P3[0], P3[1] - .30), .01, Z, pes, .12, .06, 3, marca='Cortina')
    cx(-.02, .012, .52, .86, 1.02, 1.48, m['bron'], .002); keypad((.012, .69, 1.32), 90, '#2a2826'); 
    for x, y in ((2.2, .9), (4.2, .9), (6.2, .9), (1.3, 2.5), (1.3, 4.0), (6.6, 3.6)): spot((x, y, Z), 34, 2800, 'luz', 66)
    globos = [(4.0, 2.75, 1.92, .11), (4.55, 2.35, 2.12, .14), (4.62, 2.9, 1.72, .09)]
    for x, y, z, r in globos: globo((x, y, z), r, 9, Z + .02, m['bron'], 'luz', marca=r > .13)
    return dict(cam=camera((7.55, .15, 1.30), (2.35, 4.95, 1.20), 23, foco=5, f=2.2), pe=camera((7.3, .1, 1.30), (3.0, 4.75, 1.16), 30, foco=5, f=2.2, nome='pe'), foco=(3.4, 3.8, .8),
        ganhos=dict(base=1.1, luz=2.0, cena=1.6), alt='Sala ilustrativa em andar alto: fachada de vidro em curva, sofá em arco, parede de nogueira escura com bar iluminado e a cidade no entardecer.')
def dois():
    """Sala de jantar com adega."""
    m = _mats(); X, Y, Z = 7.6, 5.0, 2.95; _fora(-46, 3, 5, gira=226, dmin=420)
    piso_tabuas(-.6, X, -.6, Y, m['piso'], .22, 2.6, 'x'); cx(-.9, -.6, -.6, Y, 0, Z + .4, M_branco(), 0); cx(-.9, X + .3, -.9, -.62, 0, Z + .4, m['noz'], 0); painel((X, -.6), (-.6, -.6), 0, Z, m['noz'], 7, grao='z', prof=.02, fundo=False); cx(X + .03, X + .3, -.9, Y, 0, Z + .4, M_branco(), 0)
    forro_sanca(-.6, X, -.6, Y, Z, (.6, .8, .7, .7), W=8, K=2800); cx(-.6, X, Y - .02, Y + .25, Z - .02, Z + .4, M_teto(), 0); janela((-.6, Y), (X, Y), 0, Z, 5, perf=.035)
    pes = tex('cort_esc', 'rough_linen', 0.76, c='#7a6a5a', veludo=.2); cortina((6.65, Y - .27), (X - .04, Y - .27), .012, Z, pes, .12, .06, 4, marca='Cortina')
    # fundo: pedra, aparador e adega
    painel((X + .03, Y), (X + .03, 2.05), 0, Z, m['nero'], 2, grao='z'); cx(X - .46, X, 2.4, 4.35, .28, .74, m['noz'], .006, 'y'); [cx(X - .4615, X - .46, y, y + .003, .29, .73, M_preto(), 0) for y in (3.05, 3.70)]; fita((X - .22, 2.45), (X - .22, 4.3), .27, 6, 'cena', 2700, (0, 0, 0), .02)
    vaso('alto', (X - .23, 2.72, .74), liso('cer_cl', '#cfc3b0', .7, bump=.2), 1.1); galhos((X - .23, 2.72, 1.15), 9, .62, sd=4, flor=liso('bot_y', '#b5653a', .8)); vaso('tigela', (X - .23, 3.45, .74), m['bron'], 1.1); abajur((X - .23, 4.05, .74), 14, .15, .56, m['bron'], cup=translucido('cup_y', '#e6d3b4', 0, .5))
    ax0, ax1 = .15, 2.02
    with em(X, 0, 0, -90):          # adega, face para -X (local x = -y do mundo)
        a, b = -ax1, -ax0; caixa(b - a, .02, Z, ((a + b) / 2, .02, 0), m['noz'], 0, 'z')
        for x in (a, (a + b) / 2, b): caixa(.03, .42, Z - .10, (x, -.20, .05), m['bron'], .003)
        for z in (.05, Z - .08): caixa(b - a, .42, .03, ((a + b) / 2, -.20, z), m['bron'], .003)
        cs = ('#1c2620', '#241a16', '#2b2f1c', '#3a2a18'); nl = 12
        for k in range(nl):
            z = .22 + k * (Z - .42) / nl; caixa(b - a - .05, .26, .008, ((a + b) / 2, -.17, z - .006), m['bron'], .001)
            for i in range(16):
                if rnd.random() < .12: continue
                x = a + .08 + i * (b - a - .16) / 15; garrafa((x, -.055, z + .040), (90, 0, 0), rnd.choice(cs))
        for x in (a + .03, (a + b) / 2, b - .03): area((x, -.38, Z / 2), (0, 90, 0), Z - .3, .012, 5, 2700, 'cena') if False else None
        area(((a + b) / 2, -.36, Z - .12), (-12, 0, 0), b - a - .1, .02, 60, 2700, 'cena'); area(((a + b) / 2, -.36, .10), (192, 0, 0), b - a - .1, .02, 45, 2700, 'cena'); malha('vidro', [(a, -.41, .05), (b, -.41, .05), (b, -.41, Z - .06), (a, -.41, Z - .06)], [(0, 1, 2, 3)], vidro(), liso=False); aparelho('termostato', 'Adega climatizada', ((a + b) / 2, -.42, 1.5))
    # mesa
    tapete(4.4, 3.0, tex('tapete_y', 'knitted_fleece', .8, c='#6e6156', relevo=1.2, veludo=.3), (3.9, 2.55, 0))
    prisma(superelipse(3.1, 1.12, 4.2, 128), .036, tex('mesa_y', 'smoked_walnut_veneer', 1.7, c='#5e4736', mist=0.16, rug=.5, relevo=.15, verniz=.4), (3.9, 2.55, .714), .012); [prisma(superelipse(.62, .30, 2.4, 64), .70, m['bron'], (x, 2.55, .016), .006) for x in (3.05, 4.75)]
    for i, x in enumerate((2.95, 3.58, 4.22, 4.85)):
        for s in (-1, 1):
            with em(x + rnd.uniform(-.01, .01), 2.55 + s * .72, .018, (180 if s < 0 else 0) + rnd.uniform(-2.5, 2.5)): cadeira(m['velu'], m['bron'], .52, 175, .80)
    with em(5.72, 2.55, .018, -90): cadeira(m['couro'], m['bron'], .54, 190, .82)
    vc = vidro_solido('cristal'); prato, prato2 = liso('louca', '#ddd5c8', .25, brilho=.6), liso('louca2', '#3a3532', .4)
    for x in (2.95, 3.58, 4.22, 4.85):
        for s in (-1, 1):
            y = 2.55 + s * .36; torno([(0, .0), (.08, 0), (.14, .010), (.142, .013), (.138, .013), (.08, .005), (0, .004)], prato2, (x, y, .75), 64, sub=0); torno([(0, .0), (.06, 0), (.105, .014), (.106, .017), (.10, .016), (.06, .005), (0, .004)], prato, (x, y, .756), 64, sub=0)
            torno([(0, 0), (.034, 0), (.034, .002), (.004, .006), (.0035, .09), (.012, .10), (.036, .13), (.040, .165), (.033, .205), (.0322, .205), (.039, .165), (.034, .132), (.010, .104), (0, .102)], vc, (x + .17, y - s * .13, .75), 32); [caixa(.010, .19, .002, (x + dx, y, .75), M_inox(), .0008) for dx in (-.17, .165)]
    bandeja((3.9, 2.55, .75), m['bron'], .17); vaso('ovo', (3.86, 2.53, .76), liso('cer_pr', '#23201e', .55), .85); galhos((3.86, 2.53, .92), 9, .40, sd=9, flor=liso('bot_y', '#b5653a', .8))
    pendente_linear((2.7, 2.55), (5.1, 2.55), 1.72, Z + .2, 60, 'luz', m['bron'])
    for y in (.6, 2.55, 4.3): spot((6.6, y, Z), 30, 2800, 'luz', 60, alvo=(X, y, .3))
    for x in (1.0, 3.0, 5.0): spot((x, .2, Z), 24, 2800, 'luz', 66)
    keypad((4.4, -.6, 1.25), 180, '#2a2826')
    return dict(cam=camera((.55, .35, 1.32), (6.9, 2.85, 1.12), 24, foco=4.2, f=2.2), pe=camera((.30, .10, 1.36), (6.9, 3.85, 1.10), 30, foco=4.2, f=2.2, nome='pe'), foco=(4.2, 2.55, .8), ganhos=dict(base=1.1, luz=1.8, cena=1.6),
        alt='Sala de jantar ilustrativa: mesa de madeira escura posta para oito, adega climatizada iluminada e a cidade no entardecer.')
