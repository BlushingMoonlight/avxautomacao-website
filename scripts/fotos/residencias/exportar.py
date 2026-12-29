"""Uso: python3 exportar.py <pasta-dos-exr> <prefixo> <saida> <escala> [nomes...]
Revela os EXR, grava as camadas (webp e avif), as compostas e o residencias.json."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revelar as R
from PIL import Image, ImageDraw
ORDEM = ['seas-palace', 'yachthouse', 'sky-tower', 'albamar', 'the-one-palace', 'trevi']
# aparelhos à vista que o traçado automático não marca (conferidos na imagem)
MAO = {('yachthouse', 'sala', 'deitada'): [('cortina', 'Cortina', 43.2, 43.0), ('luz', 'Prateleiras com luz', 18.0, 40.0)], ('yachthouse', 'sala', 'pe'): [('cortina', 'Cortina', 36.3, 43.0)], ('albamar', 'sala', 'pe'): [('cortina', 'Cortina', 3.4, 40.0)],
       ('trevi', 'sala', 'deitada'): [('luz', 'Estante com luz', 14.0, 40.0)]}
def main():
    ex, pre, out, esc = sys.argv[1:5]; esc = float(esc); nomes = sys.argv[5:] or ORDEM; os.makedirs(out, exist_ok=True); js = os.path.join(out, 'residencias.json'); J = json.load(open(js)) if os.path.exists(js) else {}
    for n in nomes:
        J.setdefault(n, {})
        for amb in ('sala', 'dois'):
            for asp in ('deitada', 'pe'):
                p = f'{ex}/{pre}{n}-{amb}-{asp}'
                if not os.path.exists(p + '.exr'): continue
                d = json.load(open(p + '.json')); pt = f'{ex}/../pts/{n}-{amb}.json'
                if os.path.exists(pt): d = json.load(open(pt))[asp]
                for tipo, nome, x, y in MAO.get((n, amb, asp), ()): d['aparelhos'].append({'tipo': tipo, 'nome': nome, 'x': x, 'y': y})
                c, t = R.camadas(p + '.exr', d['ganhos']); W, H = (1600, 1000) if asp == 'deitada' else (900, 1200); tam = (round(W * esc), round(H * esc)); suf = '' if asp == 'deitada' else '-pe'; kb = 130 if asp == 'deitada' else 80
                g = lambda a: R.pil(a).resize(tam, Image.LANCZOS)
                if amb == 'sala':
                    arqs = []
                    for k in ('base', 'luz', 'cena'): f = f'{n}-sala-{k}{suf}'; R.gravar(g(c[k]), f'{out}/{f}', kb); arqs.append(f)
                    comp = R.tela([Image.open(f'{out}/{f}.webp') for f in arqs])
                else: f = f'{n}-dois{suf}'; comp = g(t); R.gravar(comp, f'{out}/{f}', kb if asp == 'pe' else 170); arqs = [f]
                comp.save(f'{out}/{n}-{amb}{suf}-composta.jpg', quality=88)
                J[n][amb + suf] = {'arquivos': arqs, 'largura': tam[0], 'altura': tam[1], 'alt': d['alt'], 'foco': d['foco'], 'aparelhos': d['aparelhos'], 'ilustrativa': True}
    json.dump({k: J[k] for k in ORDEM if k in J}, open(js, 'w'), ensure_ascii=False, indent=1)
    for amb, nome in (('sala', 'contato.jpg'), ('dois', 'contato-dois.jpg')):
        im = Image.new('RGB', (3 * 640 + 40, 2 * 400 + 30), '#0b0b0c')
        for i, n in enumerate(ORDEM):
            p = f'{out}/{n}-{amb}-composta.jpg'
            if os.path.exists(p): im.paste(Image.open(p).resize((640, 400), Image.LANCZOS), (10 + (i % 3) * 650, 10 + (i // 3) * 410))
        im.save(f'{out}/{nome}', quality=90)
main()
