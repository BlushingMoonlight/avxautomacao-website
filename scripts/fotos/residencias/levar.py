"""Leva as imagens das residências da pasta do render para o site (DEC-275) e grava as medidas e os textos alternativos.

    python3 scripts/fotos/residencias/levar.py <pasta-do-render> [<pasta-de-reserva>]

Cada pasta tem o residencias.json do render e, por residência, <nome>-sala-base, -luz e -cena e <nome>-dois, deitadas e
em pé (-pe). A de reserva entra só na vista que ainda falta na primeira. Aqui também nasce o cartão do Início
(<nome>-cartao, deitado e em pé): a base com as duas luzes somadas. Precisa do Pillow com avif. Depois, rode
node scripts/montar/residencias_montar.mjs.
"""
import json, os, shutil, sys
from PIL import Image, ImageChops

PARA, DADOS = 'assets/residencias', 'scripts/dados/residencias_imagens.json'
NOMES = [r['endereco'] for r in json.load(open('scripts/dados/residencias.json', encoding='utf8'))]
pastas = [(p, json.load(open(os.path.join(p, 'residencias.json'), encoding='utf8'))) for p in sys.argv[1:]]


def achar(nome, vista):
    for pasta, dados in pastas:
        v = dados.get(nome, {}).get(vista)
        if v and all(os.path.exists(os.path.join(pasta, f'{a}.{e}')) for a in v['arquivos'] for e in ('avif', 'webp')):
            return pasta, v
    return None, None


saida, faltam = {}, []
for nome in NOMES:
    saida[nome] = {}
    for vista in ('sala', 'sala-pe', 'dois', 'dois-pe'):
        pasta, v = achar(nome, vista)
        if not v:
            faltam.append(f'{nome}-{vista}')
            continue
        for a in v['arquivos']:
            for e in ('avif', 'webp'):
                shutil.copyfile(os.path.join(pasta, f'{a}.{e}'), os.path.join(PARA, f'{a}.{e}'))
        saida[nome][vista] = {'largura': v['largura'], 'altura': v['altura'], 'alt': v['alt']}
        if vista.startswith('sala'):
            im = [Image.open(os.path.join(pasta, f'{a}.webp')).convert('RGB') for a in v['arquivos']]
            tudo = ImageChops.screen(ImageChops.screen(im[0], im[1]), im[2])
            tudo.thumbnail((960, 960) if vista == 'sala' else (720, 960), Image.LANCZOS)
            pe = '-pe' if vista.endswith('-pe') else ''
            tudo.save(os.path.join(PARA, f'{nome}-cartao{pe}.avif'), quality=62)
            tudo.save(os.path.join(PARA, f'{nome}-cartao{pe}.webp'), quality=78, method=6)
            saida[nome][f'cartao{pe}'] = {'largura': tudo.width, 'altura': tudo.height}
json.dump(saida, open(DADOS, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
open(DADOS, 'a', encoding='utf8').write('\n')
print('Faltam:', ', '.join(faltam) if faltam else 'nenhuma')
