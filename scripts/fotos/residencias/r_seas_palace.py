"""Seas Palace (ilustrativo): travertino, linho e carvalho claro, sol da manhã sobre o mar."""
from moveis import *
def _mats():
    return dict(trav=travertino('trav_parede', '#d8c8af', '#c6b291', '#e6dac5'), piso=travertino('trav_piso', '#ddd2c0', '#d3c5ae', '#e7dfd1', rug=.30, poros=.35, esc=1.6), linho=tex('linho', 'rough_linen', 0.95, c='#d9cfbd', veludo=.15, var=.03), linho2=tex('linho2', 'rough_linen', 0.85, c='#b79f80', veludo=.15), boucle=tex('boucle', 'wool_boucle', .35, c='#e2dacb', relevo=1.3, veludo=.3, plano=True), carv=tex('carvalho', 'oak_veneer_01', 1.6, c='#a98a66', mist=0.16, relevo=.25), voil=translucido('voil', '#f3eee4', .30, .55))
def _fora(rz, ox, oy):
    V = vista(alt=62, rz=rz, k=.42, nevoa='#cdd8dc', L=6500, fn=.62, mar=('#23606c', '#5fb0a6'), acesas=.0, origem=(ox, oy), c0=95, c1=-.03, c2=.00022, alt_pred=(40, 120)); ceu('qwantani_morning_puresky', 1.25, .62, gira=120, teto=10); return V
def sala():
    m = _mats(); X, Y, Z = 8.4, 6.5, 2.85; _fora(-50, 4, 6)
    piso_placas(-.2, X, -.6, Y + .1, m['piso'], 1.2, 1.2)
    cx(-.3, 0, -.6, Y, 0, Z + .3, M_branco(), 0); cx(-.3, X + .3, -.9, -.6, 0, Z + .3, M_branco(), 0); cx(X + .035, X + .3, -.9, Y + .1, 0, Z + .3, M_branco(), 0)
    painel((X + .03, Y - .02), (X + .03, -.6), 0, Z, m['trav'], 6, linhas=1)
    forro_sanca(0, X, -.6, Y, Z, (.6, .75, .7, .75), W=8, K=3000); janela((0, Y), (X, Y), 0, Z, 5, perf=.04); cx(0, X, Y - .02, Y + .25, Z - .02, Z + .4, M_teto(), 0)
    cortina((6.55, Y - .27), (X - .03, Y - .27), .012, Z - .002, m['voil'], .13, .055, 1, 'cortina_voil', 'Cortina'); cortina((0, Y - .27), (2.4, Y - .27), .012, Z - .002, m['voil'], .13, .055, 2, 'cortina_voil')
    with em(7.55, 3.35, 0, -90): sofa(3.3, m['linho'], 1.05, 3, viv=m['linho'], almof=((-1.15, .50, .50, m['linho2'], 4, 1), (-.72, .56, .36, m['boucle'], -5, 2), (1.12, .52, .52, m['boucle'], -4, 3)))
    tapete(4.2, 4.3, tex('tapete', 'wool_boucle', .5, c='#cfc4b2', relevo=1.6, veludo=.3, plano=True), (5.75, 3.35, 0))
    for y, a in ((1.75, 72), (4.75, 112)):
        with em(4.45, y, .018, a): poltrona_barril(m['boucle'], .41, .72, mass=m['boucle'])
    mesa_org(1.25, .86, .33, m['trav'], m['trav'], (5.75, 3.0, .018), 84, s=.7); mesa_tambor(.30, .43, m['carv'], (5.45, 3.95, .018), frisos=True)
    pilha((5.80, 3.35, .348), 2, 20); vaso('tigela', (5.92, 2.82, .348), liso('ceram', '#6d5a48', .7, bump=.2), 1.); vaso('ovo', (5.45, 3.95, .448), liso('ceram2', '#efe9de', .8, bump=.2), 1.); galhos((5.45, 3.95, .64), 9, .52, sd=4)
    for y, n in ((1.35, 'Abajur'), (5.42, 'Abajur')): mesa_lateral(m['trav'], M_latao(), .23, .50, (7.75, y, 0)); abajur((7.75, y, .50), 13, .16, .50, nome=n)
    quadro_relevo((X - .0, 3.35, 1.62), 1.7, 1.15, -90, mold=m['carv'])
    strelitzia((7.75, 5.95 - .1, 0), 2.0, 9, 3, .21, .42)
    pachira((7.85, .18, 0), 1.2, 15, .23, .40)
    porta((6.6, -.6, 0), 180, m['carv']); keypad((5.75, -.6, 1.25), 180); termostato((X, .62, 1.42), -90)
    for x in (1.6, 3.2, 4.8, 6.4): spot((x, -.25, Z), 26, 3000, 'luz', 70)
    for y in (.6, 2.0, 3.35, 4.7, 6.0): spot((X - .38, y, Z), 30, 2900, 'luz', 62, alvo=(X - .05, y, 0))
    sol((-.42, -.80, -.46), 5.2, .55, 4700)
    return dict(cam=camera((1.15, .55, 1.22), (8.4, 4.15, 1.10), 24, foco=5.4, f=5.6), pe=camera((1.5, .9, 1.25), (8.4, 4.95, 1.10), 32, foco=5, f=5.6, nome='pe'), foco=(7.4, 3.3, .7), ganhos=dict(base=1.4, luz=.7, cena=1.1),
        alt='Sala de estar clara ilustrativa: sofá de linho, parede de travertino e o mar pela janela de fora a fora, no sol da manhã.')
def dois():
    """Suíte."""
    m = _mats(); X, Y, Z = 6.4, 5.4, 2.8; _fora(10, 3, 5)
    piso_tabuas(0, X, -.6, Y, tex('piso_su', 'oak_veneer_01', 1.6, c='#b79c79', mist=0.14, var=.08, relevo=.2), .22, 2.4, 'y'); cx(-.3, -.04, -.6, Y, 0, Z + .4, M_branco(), 0); cx(X, X + .3, -.6, Y, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -.9, -.6, 0, Z + .4, M_branco(), 0)
    forro_sanca(0, X, -.6, Y, Z, (.75, .5, .6, .7), W=6, K=3000); cx(0, X, Y - .02, Y + .25, Z - .02, Z + .4, M_teto(), 0); janela((0, Y), (X, Y), 0, Z, 4, perf=.04)
    cortina((.05, Y - .27), (2.0, Y - .27), .012, Z - .002, m['voil'], .13, .055, 1, 'cortina_voil', 'Cortina'); cortina((5.2, Y - .27), (X - .03, Y - .27), .012, Z - .002, m['voil'], .13, .055, 2, 'cortina_voil')
    painel((-.03, -.6), (-.03, Y), 0, Z, m['trav'], 5, prof=.02)
    for i in range(9): macio(.44, 1.22, .085, (.045, .62 + i * .445 + .0, 1.22 - .61 + .0), m['linho'], r=.04, coroa=.012, ruga=.003, rot=(0, 90, 0), n=14) if False else macio(.085, .44, 1.20, (.045, .62 + i * .445, .0), m['linho'], r=.04, coroa=.0, ruga=.003, lados=.014, n=16)
    cx(0, .10, .38, 4.42, 1.205, 1.235, m['carv'], .003, 'y'); fita((.045, .42), (.045, 4.38), 1.245, 5, 'cena', 2800, (180, 0, 0), .02)
    with em(1.20, 2.40, 0, 90): cama(1.95, 2.08, m['linho'], tex('percal', 'rough_linen', 0.47, c='#efeae0', relevo=.15), m['linho'], m['linho'], chave='seas'); travesseiro(.62, .40, (0, .60, .80), m['linho2'], (54, 0, 0), 2)
    manta('seas_pe', 1.95 + .5, .62, (2.0, 2.40, .84), tex('manta_s', 'knitted_fleece', .45, c='#b79f80', relevo=1.3, veludo=.4), [o for o in D.objects if o.name.startswith('manta')], rot=(0, 0, 90), n=56, esp=.008, quadros=45)
    for y in (.80, 4.0):
        cx(.09, .54, y - .30, y + .30, .26, .46, m['carv'], .006, 'y'); cx(.538, .5405, y - .295, y + .295, .355, .358, M_preto(), 0); globo((.33, y, 1.02), .085, 7, Z, M_latao(), 'cena', marca=y > 2)
    pilha((.33, 3.92, .46), 2, 80); vaso('ovo', (.30, .72, .46), liso('ceram2', '#efe9de', .8, bump=.2), .8)
    tapete(2.6, 3.6, tex('tapete', 'wool_boucle', .5, c='#cfc4b2', relevo=1.6, veludo=.3, plano=True), (2.0, 2.4, 0), 0)
    with em(4.35, 4.25, 0, -40): poltrona_barril(m['boucle'], .41, .72, mass=m['boucle'], almof=m['linho2'])
    mesa_tambor(.22, .46, m['carv'], (3.55, 4.72, 0), True); vaso('bojo', (3.55, 4.72, .46), liso('ceram', '#6d5a48', .7, bump=.2), .7); galhos((3.55, 4.72, .65), 7, .42, sd=6); luminaria_pe((4.95, 4.85, 0), 16, 1.55, .19)
    cx(2.62, 3.04, 1.65, 3.15, .30, .42, m['carv'], .008, 'y'); macio(.42, 1.46, .07, (2.83, 2.40, .42), m['boucle'], r=.03, coroa=.008); [cx(2.66, 3.0, y, y + .04, 0, .30, m['carv'], .006, 'z') for y in (1.75, 3.0)]
    keypad((.0, 4.72, 1.2), 90)
    for x, y in ((1.2, .6), (1.2, 4.2), (3.6, .8), (3.6, 4.0)): spot((x, y, Z), 16, 2900, 'luz', 66)
    sol((-.50, -.72, -.50), 5.0, .55, 4600)
    return dict(cam=camera((5.75, -.10, 1.30), (1.35, 3.55, 1.05), 24, foco=4.6, f=5.6), pe=camera((5.5, -.35, 1.30), (1.72, 3.75, 1.05), 32, foco=4.6, f=5.6, nome='pe'), foco=(1.5, 2.6, .8), ganhos=dict(base=1, luz=.9, cena=1.2),
        alt='Suíte clara ilustrativa: cama de linho, cabeceira em gomos, travertino e o mar atrás da cortina leve, com o sol da manhã.')
