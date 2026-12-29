"""The One Palace (ilustrativo): terraço de cobertura com piscina e lareira externa, pedra e hora azul."""
from moveis import *
def _mats():
    return dict(pedra=tex('ardosia', 'castle_wall_slates', 1.7, c='#8d8072', mist=0.20, relevo=1.2, rug=1), piso=marmore('piso_t', '#a79f94', '#8d8579', '#9b9388', .42, 1.5, .25), deck=tex('deck', 'teak_veneer', 1.3, c='#86664a', mist=0.16, relevo=.35, var=.14), teca=tex('teca', 'teak_veneer', 1.2, c='#8c6b4b', mist=0.16, relevo=.3), tela=tex('tela_ext', 'rough_linen', 0.76, c='#cfc8ba', veludo=.1), tela2=tex('tela_ext2', 'rough_linen', 0.76, c='#4f5a60'), noz=tex('noz_t', 'european_walnut_veneer_04', 1.6, c='#75583f', mist=0.12, relevo=.2), boucle=tex('boucle_t', 'wool_boucle', .35, c='#ddd4c5', relevo=1.3, plano=True), barro=tex('barro', 'rough_linen', 0.76, c='#a5623f'), forro=tex('forro_t', 'teak_veneer', 1.3, c='#87694d', mist=0.16, relevo=.3, var=.12))
def _fora(rz, ox, oy):
    V = vista(alt=58, rz=rz, k=.7, nevoa='#7f8cab', L=2600, fn=.28, mar=('#27405a', '#3d6478'), acesas=.14, forca=1.0, paredes=('#83807c', '#75736f', '#8f887f', '#9a958d', '#66686c'), origem=(ox, oy), c0=70, c1=.02, c2=.00020, alt_pred=(25, 80), morro=('#1c2730', '#273540'), dist_min=200); ceu('qwantani_dusk_1_puresky', .62, 1.1, gira=GIRA, teto=8, tint=(.86, .95, 1.16)); return V
GIRA = 150
def agua(x0, x1, y0, y1, z):
    m, nt, b, o = N._base('agua_piscina'); L = nt.links.new; b.inputs['Base Color'].default_value = (1, 1, 1, 1); g = N._no(nt, 'ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = 0; t = N._no(nt, 'ShaderNodeBsdfTransparent'); t.inputs[0].default_value = cor('#b4dbe6'); f = N._no(nt, 'ShaderNodeFresnel'); f.inputs[0].default_value = 1.33; x = N._no(nt, 'ShaderNodeMixShader')
    tc = N._no(nt, 'ShaderNodeTexCoord'); n = N._no(nt, 'ShaderNodeTexNoise', i_Scale=2.2, i_Detail=3); L(tc.outputs['Object'], n.inputs[0]); bp = N._no(nt, 'ShaderNodeBump', i_Strength=.10, i_Distance=.12); L(n.outputs[0], bp.inputs['Height']); L(bp.outputs[0], g.inputs['Normal']); L(bp.outputs[0], f.inputs['Normal']); L(f.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(g.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
    return malha('agua', [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m, liso=False)
def fogo(x0, x1, z, n=46, g='cena', sd=3, h=(.07, .20)):
    """Lareira linear a gás: línguas finas, com a borda que some."""
    m, nt, b, o = N._base('chama'); L = nt.links.new; uv = N._no(nt, 'ShaderNodeUVMap', uv_map='UV'); s = N._no(nt, 'ShaderNodeSeparateXYZ'); L(uv.outputs[0], s.inputs[0]); r = N._no(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (.12, .22, .9, 1); e[0].position = .0; e[1].color = (1, .10, .008, 1); a = e.new(.14); a.color = (1, .42, .07, 1); a = e.new(.45); a.color = (1, .50, .10, 1); L(s.outputs[1], r.inputs[0]); em_ = N._no(nt, 'ShaderNodeEmission'); em_.inputs[1].default_value = 9; L(r.outputs[0], em_.inputs[0])
    lw = N._no(nt, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; iv = N._no(nt, 'ShaderNodeMath', operation='SUBTRACT', use_clamp=True); iv.inputs[0].default_value = 1; L(lw.outputs['Facing'], iv.inputs[1]); pw = N._no(nt, 'ShaderNodeMath', operation='POWER'); pw.inputs[1].default_value = 2.2; L(iv.outputs[0], pw.inputs[0]); fd = N._no(nt, 'ShaderNodeMapRange'); fd.inputs[1].default_value = 0; fd.inputs[2].default_value = 1; fd.inputs[3].default_value = .85; fd.inputs[4].default_value = .1; L(s.outputs[1], fd.inputs[0]); mu = N._no(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(pw.outputs[0], mu.inputs[0]); L(fd.outputs[0], mu.inputs[1]); t = N._no(nt, 'ShaderNodeBsdfTransparent'); x = N._no(nt, 'ShaderNodeMixShader'); L(mu.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(em_.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'
    q = random.Random(sd)
    for i in range(n):
        H = q.uniform(*h) * (.7 + .5 * math.sin(i * .7) ** 2); R_ = q.uniform(.012, .022); fx = x0 + (x1 - x0) * (i + .5) / n + q.uniform(-.01, .01); vs, fs = [], []; ph = q.uniform(0, 6); K, S = 14, 12
        for j in range(K + 1):
            u = j / K; rr = R_ * (math.sin(PI * min(1, u ** .55)) ** .9 * (1 - u * .5) + .001); dx, dy = .022 * u * u * math.sin(ph + u * 4), .012 * u * math.cos(ph + u * 5)
            for k in range(S): c = 2 * PI * k / S; vs.append((fx + dx + rr * math.cos(c), dy + q.uniform(0, 0) + rr * .7 * math.sin(c), z + H * u))
        for j in range(K):
            for k in range(S): fs.append((j * S + k, j * S + (k + 1) % S, (j + 1) * S + (k + 1) % S, (j + 1) * S + k))
        f_ = malha('chama', vs, fs, m, liso=True); d = f_.data.uv_layers[0].data
        for l in f_.data.loops: d[l.index].uv = (0, (l.vertex_index // S) / K)
        grupo(f_, g); f_.visible_shadow = False
    area(((x0 + x1) / 2, -.0, z + .12), (-90, 0, 0), x1 - x0, .16, 60, g=g, c=(1, .42, .13)); area(((x0 + x1) / 2, 0, z + .1), (180, 0, 0), x1 - x0, .1, 26, g=g, c=(1, .42, .13))
def sofa_ext(w, m, d=.92, almof=()):
    """Sofá externo: base de teca e almofadas grossas, frente para -Y."""
    caixa(w, d, .05, (0, 0, .15), m['teca'], .008, 'x', seg=3)
    for sx in (-1, 1):
        caixa(.10, d - .2, .15, (sx * (w / 2 - .22), 0, 0), M_preto(), .004); caixa(.05, d, .30, (sx * (w / 2 - .025), 0, .19), m['teca'], .010, 'y', seg=3)
    caixa(w, .05, .46, (0, d / 2 - .025, .19), m['teca'], .010, 'x', seg=3); n = 3; ws = (w - .12) / n
    for i in range(n):
        x = -w / 2 + .06 + ws * (i + .5); macio(ws - .008, d - .10, .19, (x, -.04, .20), m['tela'], r=.055, coroa=.018, ruga=.005, vivo=m['tela'], lados=.006); macio(ws - .03, .18, .42, (x, d / 2 - .16, .385), m['tela'], r=.07, coroa=.01, ruga=.008, rot=(-11, 0, 0), vivo=m['tela'], lados=.02)
    for x, wa, ha, mt, gz, sd in almof: travesseiro(wa, ha, (x, d / 2 - .33, .39 + ha * .45), mt, (66, 0, gz), sd)
def sala():
    m = _mats(); ZT = 3.0; _fora(78, 0, 0)
    PX0, PX1, PY0, PY1 = 3.9, 12.5, -3.6, .35
    for a in ((-1.5, PX0, -4.6, 9.8), (PX0, 13, PY1, 9.8)): piso_placas(*a, m['piso'], 1.2, .6, .004, sela=0)
    # piscina com borda de pedra
    rev = tex('pastilha', 'stone_tile_wall', .9, c='#8ea2aa', mist=0.08, relevo=.3); cx(PX0 - .1, PX1, PY0 - .1, PY1 + .1, -1.45, -1.35, rev, 0); cx(PX0 - .1, PX0, PY0, PY1, -1.4, -.02, rev, 0); cx(PX0, PX1, PY1, PY1 + .1, -1.4, -.02, rev, 0); cx(PX0, PX1, PY0 - .1, PY0, -1.4, -.02, rev, 0); agua(PX0, PX1, PY0, PY1, -.07)
    for x in (5.2, 7.2, 9.2, 11.2): spot((x, PY1 - .03, -.62), 190, 7500, 'cena', 150, alvo=(x, PY1 - 3, -.95), furo=False, r=.07)
    fita((PX0 + .03, PY0), (PX0 + .03, PY1), -.30, 5, 'cena', 5200, (0, 0, 0), .02)
    # parede de pedra com a lareira
    wx, y0, y1, H = .55, 1.0, 5.6, 2.62
    def pd(a, b, c, d_): caixa(b - a, .34, d_ - c, ((a + b) / 2, .17, c), m['pedra'], .004, 'x')
    with em(wx, 0, 0, 90):          # face para +X
        fa, fb, za, zb = 2.05, 4.35, .62, 1.06
        pd(y0, fa, 0, H); pd(fb, y1, 0, H); pd(fa, fb, 0, za); pd(fa, fb, zb, H); caixa(fb - fa, .02, zb - za, ((fa + fb) / 2, .33, za), liso('fuligem', '#141210', .7), 0); caixa(fb - fa, .33, .012, ((fa + fb) / 2, .17, za), liso('fuligem', '#141210', .7), 0); caixa(fb - fa, .33, .012, ((fa + fb) / 2, .17, zb - .012), liso('fuligem', '#141210', .7), 0)
        for s in ((fa, fb, za - .014, za), (fa, fb, zb, zb + .014)): caixa(s[1] - s[0] + .03, .03, .014, ((s[0] + s[1]) / 2, -.004, s[2]), M_preto(), .002)
        for x in (fa - .007, fb + .007): caixa(.014, .03, zb - za, (x, -.004, za), M_preto(), .002)
        q = random.Random(2)
        for i in range(150): r_ = q.uniform(.012, .024); torno([(0, 0), (r_, r_ * .4), (r_ * .8, r_ * 1.1), (0, r_ * 1.4)], liso('seixo', '#2c2a28', .4), (q.uniform(fa + .05, fb - .05), q.uniform(.05, .27), za + .010), 7)
        with em(0, .16, 0): fogo(fa + .12, fb - .12, za + .03)
        aparelho('luz', 'Lareira', ((fa + fb) / 2, 0, za + .15)); caixa(3.4, .42, .30, ((fa + fb) / 2, -.21, 0), m['piso'], .006); fita((fa - .3, -.40), (fb + .3, -.40), .025, 5, 'luz', 2800, (0, 0, 0), .02) if False else None
        fita((y0 + .1, -.10), (y1 - .1, -.10), .012, 0.1, 'luz'); fita((y0 + .05, .17), (y1 - .05, .17), H + .01, 1, 'luz')
        for x in (1.4, 2.4, 3.4, 4.4, 5.3): spot((x, -.30, ZT - .02) if x > 3.6 else (x, -.28, .03), 28, 2800, 'luz', 60, alvo=(x, -.02, 0 if x > 3.6 else 3), furo=False)
    # estar externo
    tapete(3.4, 2.9, tex('tapete_t', 'poly_wool_herringbone', .4, c='#a39a8b', relevo=1.4), (2.75, 3.0, 0))
    with em(2.75, 4.35, .0, 0): sofa_ext(2.7, m, almof=((-.95, .5, .5, m['tela2'], 5, 1), (-.52, .52, .34, m['barro'], -4, 2), (.95, .5, .5, m['tela2'], -5, 3)))
    with em(3.0, 1.55, .018, 200): poltrona_quadro(m['tela'], m['teca'], almof=m['barro'])
    mesa_tambor(.42, .30, m['piso'], (2.55, 2.85, .018)); mesa_tambor(.27, .40, m['teca'], (3.12, 2.62, .018), True); vaso('tigela', (2.55, 2.85, .318), liso('cer_t', '#3d3a37', .6), .9)
    for x, y, h in ((3.18, 2.62, .16),): torno([(0, 0), (.06, 0), (.062, .003), (.062, h), (.059, h), (.057, .006), (0, .006)], vidro('vidro_vela', (.95, .95, .95, 1)), (x, y, .418), 48); cil(.03, .07, (x, y, .424), liso('cera', '#efe3cb', .6), .004); d = torno([(0, 0), (.005, .008), (.004, .02), (0, .035)], emissor('pavio', '#ffb45c', 30), (x, y, .50), 12); grupo(d, 'cena'); ponto((x, y, .53), 1.5, 2000, 'cena', .01)
    # casa: laje, forro de teca e a sala acesa por trás do vidro
    YF = 5.6; cx(.2, 13, 3.6, 10.3, ZT + .03, ZT + .38, liso('laje', '#cfc8bc', .85, bump=.1), .006); n = 0
    x = .25
    while x < 12.9: cx(x, x + .112, 3.64, YF, ZT, ZT + .02, m['forro'], .002, 'y', seg=1); x += .12
    for x in (1.6, 3.2, 4.8, 6.4, 8.0, 9.6): spot((x, 4.5, ZT), 34, 2800, 'luz', 75)
    janela((.9, YF), (12.9, YF), 0, ZT, 6, port=False, perf=.04); cx(.2, .9, YF - .02, YF + .3, 0, ZT, m['pedra'], .004)
    cx(.6, .9, YF, 10, 0, ZT, M_branco(), 0); cx(.6, 13, 9.7, 10, 0, ZT, M_branco(), 0); cx(12.9, 13.2, YF, 10, 0, ZT, M_branco(), 0); piso_tabuas(.9, 12.9, YF, 9.7, tex('piso_int', 'oak_veneer_01', 1.6, c='#a57d55', mist=0.20, var=.1), .2, 2.2, 'x', .001); forro_sanca(.9, 12.9, YF + .05, 9.7, ZT - .22, (.7, .7, .6, .6), alto=.10, W=8, K=2850, esp=.05)
    painel((1.6, 9.68), (7.4, 9.68), 0, ZT - .22, m['noz'], 7, grao='z', fundo=False)
    with em(4.6, 9.60, 0, 0): caixa(3.6, .42, .32, (0, -.21, .24), travertino(), .005); quadro_relevo((0, -.03, 1.55), 1.5, 1.0, 0); vaso('alto', (-1.3, -.2, .56), liso('cer_t2', '#e6ddcd', .8)); fila((.9, -.3, .56), .5); fita((-1.7, -.2), (1.7, -.2), .23, 6, 'luz', 2800, (0, 0, 0), .02)
    tapete(4.2, 2.6, tex('tapete_ti', 'wool_boucle', .5, c='#cfc5b4', relevo=1.4, plano=True), (4.6, 7.7, 0))
    with em(4.6, 6.75, 0, 180): sofa(3.0, m['boucle'], 1.0, 3)
    with em(6.9, 7.9, .018, -70): poltrona_barril(m['boucle'], .4, .7)
    mesa_org(1.2, .8, .33, m['noz'], m['noz'], (4.6, 8.05, .018)); luminaria_pe((2.3, 7.3, 0), 22, 1.6, .21); luminaria_pe((7.3, 7.0, 0), 22, 1.6, .21, nome='Luminária')
    pes = translucido('voil_t', '#efe8dc', .2, .5); cortina((.98, YF + .28), (2.0, YF + .28), .01, ZT - .22, pes, .12, .06, 2, 'cortina_voil', 'Cortina'); cortina((11.0, YF + .28), (12.8, YF + .28), .01, ZT - .22, pes, .12, .06, 3, 'cortina_voil')
    for x, y, z in ((9.0, 7.8, 1.75), (9.6, 7.8, 1.75), (10.2, 7.8, 1.75)): globo((x, y, z), .10, 12, ZT - .2, marca=False)
    # guarda-corpo e verde
    vg = vidro('vidro_guarda', (.93, .965, .95, 1)); malha('guarda', [(-1.45, -4.6, .02), (-1.45, .95, .02), (-1.45, .95, 1.1), (-1.45, -4.6, 1.1)], [(0, 1, 2, 3)], vg, liso=False); caixa(.04, 5.6, .025, (-1.45, -1.83, 1.1), M_preto(), .006, 'y'); malha('guarda', [(-1.45, .95, .02), (.55, .95, .02), (.55, .95, 1.1), (-1.45, .95, 1.1)], [(0, 1, 2, 3)], vg, liso=False)
    fl = liso('floreira_t', '#57514a', .8, bump=.2); cx(.55 + .02, 1.05, -.1, .9, 0, .42, fl, .006); strelitzia((.80, .40, .42 - .05), 1.9, 9, 2, vz=False)
    for i in range(5): folhagem((.72 + .16 * (i % 2), 0 + i * .19, .38), 'fern_02', 'ab'[i % 2] if False else 'a', .8, i * 80, 0)
    ant = set(D.objects); pachira((-.7, -.9, 0), 1.35, 30, .27, .46, fl); [setattr(o, 'visible_glossy', False) for o in set(D.objects) - ant]      # sem o reflexo confuso no vidro
    folhagem((-.65, -1.75, 0), 'anthurium_botany_01', 'a', 1.0, 40, .24, .34, fl)
    spot((.8, .1, .44), 16, 2800, 'luz', 110, alvo=(.75, .5, 2.2), furo=False); spot((-.45, -1.0, .02), 14, 2800, 'luz', 90, alvo=(-.75, -.85, 1.6), furo=False)
    with em(1.85, -2.2, 0, 90 + 180):
        for s in (-1, 1): caixa(.05, 1.95, .05, (s * .30, 0, .17), m['teca'], .008, 'y')
        for i in range(14): caixa(.62, .10, .02, (0, -.92 + i * .14, .22), m['teca'], .006, 'x')
        for s in (-1, 1):
            for y in (-.8, .8): caixa(.05, .05, .18, (s * .30, y, 0), m['teca'], .006, 'z')
        macio(.64, 1.30, .10, (0, -.32, .24), m['tela'], r=.045, coroa=.01, ruga=.004, vivo=m['tela']); macio(.64, .78, .10, (0, .60, .43), m['tela'], r=.045, coroa=.01, ruga=.004, rot=(33, 0, 0), vivo=m['tela'])
    return dict(cam=camera((10.4, -3.35, 1.55), (2.55, 3.55, 1.42), 23, foco=9, f=8), pe=camera((8.3, -3.5, 1.55), (2.35, 3.55, 1.50), 31, foco=8, f=8, nome='pe'), foco=(2.6, 3.6, 1.0),
        ganhos=dict(base=.60, luz=2.3, cena=1.1), alt='Terraço ilustrativo de cobertura na hora azul: piscina iluminada, lareira linear na parede de pedra, estar externo e a sala acesa por trás do vidro.')
def dois():
    """Sala de banho."""
    m = _mats(); X, Y, Z = 5.2, 4.6, 2.75; _fora(20, 2, 4); pd = travertino('trav_banho', '#a99a86', '#8f806c', '#bcae99', .38, .7, 1.4); lou = liso('louca_b', '#e9e5dd', .28, brilho=.55); fel = tex('felpa', 'knitted_fleece', .3, c='#d8cfc0', relevo=1.5, veludo=.5)
    piso_placas(0, X, -.8, Y, pd, 1.2, 1.2); cx(-.3, 0, -.8, Y, 0, Z + .4, M_branco(), 0); cx(X, X + .3, -.8, Y, 0, Z + .4, M_branco(), 0); cx(-.3, X + .3, -1.1, -.8, 0, Z + .4, M_branco(), 0)
    caixa(5.4, .06, Z, (0, 0, 0), m['pedra'], 0, 'x').matrix_world = Matrix.Translation((.03, 1.9, 0)) @ Matrix.Rotation(PI / 2, 4, 'Z')
    forro_sanca(0, X, -.8, Y, Z, (.42, .4, .5, .55), W=5, K=2750); cx(0, X, Y - .02, Y + .25, Z - .02, Z + .4, M_teto(), 0); janela((0, Y), (X, Y), 0, Z, 3, perf=.04)
    painel((X, Y), (X, -.8), 0, Z, pd, 4, fundo=False)
    voil = translucido('voil_t', '#efe8dc', .2, .5); cortina((4.1, Y - .27), (X - .08, Y - .27), .012, Z, voil, .12, .055, 2, 'cortina_voil', 'Cortina'); cortina((.10, Y - .27), (.75, Y - .27), .012, Z, voil, .12, .055, 5, 'cortina_voil')
    # bancada suspensa e espelho com luz por trás
    y0, y1 = .15, 2.55; cx(.06, .60, y0, y1, .52, .80, m['noz'], .006, 'y'); cx(.06, .63, y0 - .01, y1 + .01, .80, .86, pd, .004, 'y'); [cx(.600, .6015, y, y + .003, .53, .79, M_preto(), 0) for y in ((y0 + y1) / 2,)]; fita((.35, y0 + .05), (.35, y1 - .05), .51, 6, 'cena', 2700, (0, 0, 0), .02)
    cx(.10, .125, y0 + .05, y1 - .05, 1.12, 2.12, liso('espelho', '#eef0ee', .01, 1), .002); [area((.085, (y0 + y1) / 2, z), (rx, 0, 90), 2.2, .02, 24, 2800, 'cena') for z, rx in ((2.10, 180), (1.14, 0))]; aparelho('luz', 'Espelho com luz', (.13, 1.9, 1.7))
    for y in (.80, 1.90): torno([(0, 0), (.13, 0), (.15, .01), (.205, .11), (.207, .118), (.200, .118), (.145, .02), (0, .012)], lou, (.36, y, .86), 72); torneira((.17, y, .86), 90, M_latao(), .24, .13)
    toalha((.36, 1.34, .86), 0, 2, fel, .30, .20); vaso('cilindro', (.22, 2.38, .86), liso('cer_t', '#3d3a37', .6), .8); galhos((.22, 2.38, 1.0), 7, .36, sd=3)
    # banheira diante da janela
    banheira(1.78, .84, .56, lou, (2.75, 3.35, 0), 0)
    with em(3.05, 2.72, 0, 180): tubo([(0, 0, 0), (0, 0, .5), (0, 0, .92), (0, -.05, .98), (0, -.20, .98), (0, -.24, .93)], .013, M_latao(), res=12); cil(.045, .008, (0, 0, 0), M_latao(), .001, 32); tubo([(.0, 0, .72), (.07, 0, .72)], .008, M_latao(), suave=False)
    caixa(.96, .17, .022, (2.35, 3.35, .562), m['teca'], .005, 'y', rot=(0, 0, 90)); toalha((2.35, 3.52, .584), 90, 1, fel, .20, .15)
    for x, y, h in ((2.35, 3.24, .10), (2.35, 3.10, .07)): cil(.03, h, (x, y, .584), liso('cera', '#efe3cb', .6), .004); grupo(torno([(0, 0), (.005, .008), (.004, .02), (0, .035)], emissor('pavio', '#ffb45c', 30), (x, y, .584 + h + .004), 12), 'cena'); ponto((x, y, .62 + h), 1.0, 2000, 'cena', .01)
    mesa_tambor(.19, .45, m['teca'], (1.42, 3.42, 0), True); toalha((1.42, 3.42, .45), 20, 3, fel, .30, .22); pachira((4.62, 3.85, 0), 1.15, 90, .21, .40, liso('floreira_t', '#57514a', .8, bump=.2)); folhagem((.80, 4.05, 0), 'fern_02', 'b', .9, 0, .19, .50, liso('floreira_t', '#57514a', .8, bump=.2))
    tapete(1.5, .75, fel, (2.75, 2.20, 0), 2, .022); 
    for y in (.0, .9, 1.9, 2.9, 3.8): spot((.52, y, Z), 26, 2800, 'luz', 55, alvo=(.05, y, .2))
    for x, y in ((2.6, .8), (3.9, 2.0), (2.75, 3.35)): spot((x, y, Z), 22, 2800, 'luz', 60)
    keypad((X - .032, .8, 1.25), -90, '#2a2826')
    return dict(cam=camera((4.55, -.45, 1.36), (1.75, 3.55, 1.06), 23, foco=4, f=2.8), pe=camera((4.0, -.6, 1.36), (1.75, 3.45, 1.08), 29, foco=4, f=2.8, nome='pe'), foco=(2.6, 3.3, .6), ganhos=dict(base=.8, luz=1.4, cena=1.2),
        alt='Sala de banho ilustrativa: banheira solta diante da janela na hora azul, parede de pedra, espelho com luz por trás e velas.')
