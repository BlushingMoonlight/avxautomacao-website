"""Sky Tower (ilustrativo): cobertura duplex, pé-direito duplo, escada solta e a cidade acesa à noite."""
from moveis import *
def _mats():
    return dict(nero=marmore('pedra_esc', '#2c2b2b', '#a79f94', '#3b3938', .14, 1.6, .6, '#75706a'), piso=marmore('piso_cinza', '#8f8a83', '#b9b3aa', '#7e7973', .20, 1.8, .35), la=tex('la_graf', 'poly_wool_herringbone', .32, c='#59585a', veludo=.35, relevo=.6), claro=tex('claro_s', 'wool_boucle', .32, c='#d2ccc2', relevo=1.2, veludo=.3, plano=True), azul=tex('azul', 'velour_velvet', .5, c='#45617a', veludo=.6, relevo=.5), noz=tex('noz_s', 'american_walnut_veneer', 1.6, c='#75553d', mist=0.16, relevo=.2, verniz=.15), couro=tex('couro_s', 'fabric_leather_01', .6, c='#2d2928', mist=0.08, rug=.75, relevo=.5))
def _fora(rz, ox, oy):
    V = vista(alt=128, rz=rz, k=.6, nevoa='#1c2740', L=2600, fn=.14, mar=('#0d1620', '#182a35'), acesas=.20, forca=1.15, origem=(ox, oy), c0=30, c1=-.10, c2=.00016, alt_pred=(45, 135), morro=('#0c1114', '#131a1d'), paredes=('#5a5c60', '#4c4e54', '#6a6764', '#787674', '#3c4048')); ceu('qwantani_night_puresky', .24, .7, gira=40, teto=6, tint=(.8, .95, 1.35))
    # ruas acesas
    q = random.Random(4); vs, fs = [], []
    with em(ox, oy, -128, rz):
        for i in range(2600):
            y = q.uniform(60, 2400); x = costa(y, V) + (q.choice([42, 56]) + q.uniform(-1, 1) if i % 3 == 0 else q.uniform(60, 900)); s = .5 + y * .0011; b = len(vs); vs += [(x - s, y, 5), (x + s, y, 5), (x + s, y, 5 + 2 * s), (x - s, y, 5 + 2 * s)]; fs.append((b, b + 1, b + 2, b + 3))
        o = malha('postes', vs, fs, emissor('poste', '#ffa860', 2.6), liso=False); o.lightgroup = 'base'; o.visible_shadow = False
    return V
def sala():
    m = _mats(); X, Y, Z = 8.6, 7.0, 5.8; _fora(22, 3, 7)
    piso_placas(0, X, -.5, Y, m['piso'], 1.2, 1.2); cx(-.3, -.03, -.5, Y, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -.8, -.5, 0, Z + .4, M_branco(), 0); cx(X, X + .3, -.8, Y, 0, Z + .4, M_branco(), 0)
    painel((0, -.5), (0, Y), 0, Z, m['nero'], 5, linhas=2, grao='z'); janela((0, Y), (X, Y), 0, Z, 5, perf=.05, prof=.12, travessa=2.86)
    forro_sanca(0, X, -.5, Y, Z, (.0, .8, 1.2, .8), W=17, K=2900, lados='XyY')
    cx(0, X, -.5, 1.55, 2.62, 2.92, M_teto(), .004)       # mezanino, atrás da câmera
    # escada: degraus engastados, da janela para o mezanino
    N_ = 16; r, p = 2.92 / (N_ + 1), .285; y0 = 1.62 + N_ * p
    for i in range(N_):
        y = y0 - (i + .5) * p; z = r * (i + 1); cx(0, 1.08, y - p / 2 - .012, y + p / 2 + .012, z - .065, z, m['noz'], .004, 'x'); fita((.10, y + .06), (1.0, y + .06), z - .068, 1.8, 'cena', 2700, (0, 0, 0), .012)
    vg = vidro('vidro_guarda', (.93, .965, .95, 1)); z1 = lambda y: r + (y0 - y) / p * r
    ya, yb = y0 - .05, 1.62; malha('guarda', [(1.10, ya, z1(ya) - .16), (1.10, yb, z1(yb) - .16), (1.10, yb, z1(yb) + .90), (1.10, ya, z1(ya) + .90)], [(0, 1, 2, 3)], vg, liso=False); tubo([(1.10, ya, z1(ya) + .91), (1.10, yb, z1(yb) + .91)], .017, M_preto(), suave=False)
    # estar
    tapete(4.6, 3.6, tex('tapete_s', 'knitted_fleece', .9, c='#8c867e', relevo=1.3, veludo=.3), (4.7, 4.35, 0))
    with em(4.7, 5.55, 0, 0): sofa(3.7, m['la'], 1.08, 3, viv=m['la'], chaise=.0, almof=((-1.35, .52, .52, m['azul'], 5, 1), (-.88, .58, .36, m['claro'], -4, 2), (1.32, .52, .52, m['claro'], -6, 3)))
    with em(6.95, 3.75, .018, -78): poltrona_quadro(m['couro'], m['noz'], almof=m['claro'])
    with em(2.45, 3.45, .018, 82): poltrona_barril(m['claro'], .42, .73, mass=m['claro'])
    mesa_ret(1.30, .74, .34, m['nero'], M_preto(), (4.75, 4.05, .018), 0, grao='x'); mesa_tambor(.26, .42, m['noz'], (5.78, 4.42, .018), True); bandeja((4.95, 4.1, .358), m['noz'], .18); vaso('ovo', (4.98, 4.12, .366), liso('cz', '#c9c3b8', .8, bump=.2), .7); pilha((4.45, 4.02, .358), 3, -12, pal=('#3a3a3c', '#8a8073', '#d8cfc0', '#5a5148'))
    mesa_lateral(m['nero'], M_preto(), .22, .52, (2.62, 5.75, 0)); abajur((2.62, 5.75, .52), 15, .17, .54, M_preto())
    q = random.Random(5); 
    for i in range(11):
        a = i * 2.4; rr = .12 + .085 * i ** .75; globo((4.6 + rr * math.cos(a) * 1.25, 4.4 + rr * math.sin(a), 2.55 + .20 * i + q.uniform(-.08, .08)), q.choice([.06, .08, .10]), 7, Z + .2, M_latao(), 'luz', marca=i == 4)
    for y in (.6, 2.0, 3.4, 4.8, 6.2): spot((.42, y, Z + .26), 120, 2900, 'luz', 40, alvo=(.02, y, 0), furo=False)
    for x in (2.2, 4.4, 6.6): spot((x, .95, 2.62), 26, 2900, 'luz', 70)
    pes = tex('cort_s', 'rough_linen', 0.76, c='#8d8780', veludo=.2); cortina((7.55, Y - .28), (X - .02, Y - .28), .01, Z, pes, .13, .06, 4, marca=None); aparelho('cortina', 'Cortina', (8.0, Y - .3, 2.2))
    keypad((-.0 + .002, 1.15, 1.25), 90, '#2a2826'); 
    return dict(cam=camera((7.7, .15, 1.30), (2.9, 6.0, 1.90), 23, foco=5.2, f=2.2), pe=camera((7.2, -.2, 1.35), (3.62, 6.0, 2.15), 26, foco=5.2, f=2.2, nome='pe'), foco=(4.4, 5.2, .9),
        ganhos=dict(base=1.3, luz=2.8, cena=2.3), alt='Sala ilustrativa de cobertura duplex à noite: pé-direito duplo, escada solta com luz nos degraus, pendentes de vidro e a cidade acesa.')
def dois():
    """Home theater."""
    m = _mats(); X, Y, Z = 5.6, 7.2, 2.85; ceu('qwantani_night_puresky', .05); fel = tex('feltro', 'poly_wool_herringbone', .34, c='#5d6570', veludo=.3, relevo=1.0); car = tex('carpete', 'knitted_fleece', .5, c='#4a4a4d', relevo=1.2, veludo=.3); gr = tex('noz_ripa', 'american_walnut_veneer', 1.5, c='#5b4433', mist=0.16, relevo=.2)
    cx(0, X, -.8, Y, -.05, 0, car, 0); cx(-.3, -.05, -.8, Y, 0, Z + .4, gr, 0); cx(X + .05, X + .3, -.8, Y, 0, Z + .4, gr, 0); cx(-.3, X + .3, Y + .03, Y + .3, 0, Z + .4, M_preto(), 0); cx(-.3, X + .3, -1.1, -.8, 0, Z + .4, liso('fundo_ht', '#2a2a2e', .9), 0)
    
    # paredes: painéis de tecido e frisos de luz
    for lado in (0, 1):
        for i in range(6):
            y0 = -.8 + i * 1.34; xx = -.05 if lado == 0 else X + .05
            if i % 2: 
                for k in range(22): y = y0 + .03 + k * .06; cx(*((0 - .05, .0) if lado == 0 else (X, X + .05)), y, y + .036, 0, Z, gr, .004, 'z')
            else: [caixa(.075, .1062, Z + .02, (-.022 if lado == 0 else X + .022, y0 + .009 + .108 * (k + .5) + .013, 0), fel, .022, 'z', seg=5) for k in range(12)]      # gomos de tecido acústico, do piso ao forro
            x = .0 if lado == 0 else X; f = cx(x - .004, x + .004, y0 - .006, y0 + .006, 0, Z, emissor('friso', '#ffd5a4', 5), 0); grupo(f, 'luz'); area((x + (.03 if lado == 0 else -.03), y0, 1.5), (0, -90 if lado == 0 else 90, 0), 2.5, .02, 4.5, 2700, 'luz')
    forro_sanca(0, X, -.8, Y, Z, (.65, .65, .6, .9), W=4.5, K=2700, mat=liso('teto_esc', '#4a4a4e', .9), msup=liso('teto_noite', '#23252c', .9))
    q = random.Random(8); vs, fs = [], []
    for i in range(260): x, y, s = q.uniform(.8, X - .8), q.uniform(0, 6.1), q.uniform(.0012, .0032); b = len(vs); vs += [(x - s, y - s, Z + .268), (x + s, y - s, Z + .268), (x + s, y + s, Z + .268), (x - s, y + s, Z + .268)]; fs.append((b, b + 1, b + 2, b + 3))
    grupo(malha('estrelas', vs, fs, emissor('estrela', '#fff1dc', 9), liso=False), 'luz')
    # tela
    ripado((0, Y), (X, Y), 0, Z, liso('ripa_preta', '#1d1d20', .7), .05, .032, .02); tv((X / 2, Y - .02, 1.52), 3.5, tela='qwantani_dusk_2_puresky', giraU=TU, vz=.475, forca=.24, W=24); cx(.7, X - .7, Y - .48, Y - .02, .16, .42, gr, .006, 'x'); fita((.8, Y - .25), (X - .8, Y - .25), .15, 6, 'cena', 2700, (0, 0, 0), .02)
    for x in (.38, X - .38): cx(x - .13, x + .13, Y - .40, Y - .06, .0, 1.15, liso('cx_som', '#161618', .5), .012); [torno([(0, .0), (r * .3, .004), (r, .018), (r + .008, .018), (r + .010, 0)], liso('cone', '#26262a', .6), (x, Y - .40, z), 48, rot=(90, 0, 0), sub=0) for z, r in ((.92, .05), (.70, .085), (.42, .085))]
    # um sofá fundo, com aparador e abajur atrás dele
    with em(X / 2, 4.05, 0, 180): sofa(3.5, m['la'], 1.22, 3, viv=m['la'], larg_b=.26, hb=.62, alto_ass=.42, almof=((-1.18, .52, .52, m['azul'], 5, 1), (-.72, .56, .36, m['claro'], -5, 2), (1.18, .52, .52, m['claro'], -5, 3), (.70, .50, .50, m['azul'], 4, 2)))
    tapete(4.2, 3.4, tex('tapete_ht', 'wool_boucle', .5, c='#8a8279', relevo=1.6, veludo=.3, plano=True), (X / 2, 4.75, 0)); cx(X / 2 - 1.5, X / 2 + 1.5, 2.95, 3.30, .60, .64, m['noz'], .005, 'x'); [cx(x - .03, x + .03, 2.97, 3.28, 0, .60, M_preto(), .003, 'z') for x in (X / 2 - 1.35, X / 2 + 1.35)]
    abajur((X / 2 + 1.12, 3.12, .64), 9, .15, .48, M_latao()); pilha((X / 2 - .45, 3.12, .64), 3, 8, .28, .2, pal=('#3a3a3c', '#8a8073', '#d8cfc0', '#5a5148')); vaso('ovo', (X / 2 - 1.0, 3.12, .64), liso('cz', '#c9c3b8', .8, bump=.2), 1.05); vaso('tigela', (X / 2 + .25, 3.12, .64), m['nero'], .8); cx(X / 2 - 1.35, X / 2 + 1.35, 2.99, 3.26, .14, .17, m['noz'], .003, 'x')
    for x, a in ((.98, -152), (X - .98, 152)):
        with em(x, 5.45, .018, a): poltrona_barril(m['couro'], .42, .72, M_latao(), mass=m['couro'])
    mesa_ret(1.15, .62, .32, m['nero'], M_latao(), (X / 2, 5.35, .018)); vaso('tigela', (X / 2 - .2, 5.35, .338), m['noz'], .9); pilha((X / 2 + .28, 5.35, .338), 2, 10, pal=('#3a3a3c', '#8a8073'))
    return dict(cam=camera((4.75, -.55, 1.62), (2.05, 7.2, 1.30), 24, foco=5, f=8), pe=camera((4.2, -.7, 1.62), (2.35, 7.2, 1.32), 31, foco=5, f=8, nome='pe'), foco=(2.8, 7.0, 1.5), ganhos=dict(base=1, luz=3.4, cena=1.8),
        alt='Home theater ilustrativo: tela grande, sofá fundo e poltronas de couro, painéis acústicos com frisos de luz e teto estrelado.')
TU = .43
