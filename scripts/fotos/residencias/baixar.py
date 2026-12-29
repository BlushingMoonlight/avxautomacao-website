"""Baixa os itens CC0 do Poly Haven usados nas cenas (ficam fora do repositório) e grava o licencas.json.
Uso: python3 baixar.py [pasta-do-cache]"""
import json, os, sys, urllib.request as u, concurrent.futures as cf
CACHE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('RES_CACHE', os.path.expanduser('~/.cache/avx-residencias'))
TEX = {'oak_veneer_01':'2k','european_walnut_veneer_04':'2k','american_walnut_veneer':'2k',
 'smoked_walnut_veneer':'2k','black_oak_veneer':'2k','teak_veneer':'2k','herringbone_parquet':'2k','rough_linen':'2k',
 'wool_boucle':'2k','poly_wool_herringbone':'2k','fabric_leather_01':'2k','knitted_fleece':'2k','velour_velvet':'1k',
 'castle_wall_slates':'2k','stone_tile_wall':'2k'}
HDR = {'qwantani_morning_puresky':'2k','rosendal_park_sunset_puresky':'4k','qwantani_night_puresky':'2k', 'kloofendal_48d_partly_cloudy_puresky':'4k','qwantani_dusk_1_puresky':'4k','qwantani_dusk_2_puresky':'4k','kloofendal_overcast_puresky':'2k'}
MOD = {k:'1k' for k in '''pachira_aquatica_01
 calathea_orbifolia_01 fern_02 anthurium_botany_01 wooden_bowl_01 jacaranda_tree
 lemon wicker_basket_02 '''.split()}
UA = {'User-Agent':'render-client'}
def js(url): return json.load(u.urlopen(u.Request(url, headers=UA), timeout=60))
def baixa(url, dest):
    if os.path.exists(dest): return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    d = u.urlopen(u.Request(url, headers=UA), timeout=300).read()
    open(dest+'.p','wb').write(d); os.replace(dest+'.p', dest)
def item(t, k, res):
    try:
        f = js('https://api.polyhaven.com/files/'+k)
        if t == 'tex':
            for m in ('Diffuse','nor_gl','Rough','Displacement'):
                if m in f:
                    ext = 'jpg' if 'jpg' in f[m][res] else 'png'
                    baixa(f[m][res][ext]['url'], f'{CACHE}/tex/{k}/{m}.{ext}')
        elif t == 'hdr': baixa(f['hdri'][res]['hdr']['url'], f'{CACHE}/hdr/{k}.hdr')
        else:
            b = f['blend'][res]['blend']; baixa(b['url'], f'{CACHE}/mod/{k}/{k}.blend')
            for p, v in b.get('include', {}).items():
                assert '..' not in p; baixa(v['url'], f'{CACHE}/mod/{k}/{p}')
        i = js('https://api.polyhaven.com/info/'+k)
        return {'item':k,'nome':i['name'],'tipo':{'tex':'textura','hdr':'céu (HDRI)','mod':'modelo 3D'}[t],
                'autores':list(i['authors']),'licenca':'CC0 1.0','origem':'https://polyhaven.com/a/'+k}
    except Exception as e: print('FALHA', k, repr(e)); return None
if __name__ == '__main__':
    l = [('tex',k,r) for k,r in TEX.items()]+[('hdr',k,r) for k,r in HDR.items()]+[('mod',k,r) for k,r in MOD.items()]
    with cf.ThreadPoolExecutor(8) as ex: r = [x for x in ex.map(lambda a: item(*a), l) if x]
    r.append({'item':'cenas','nome':'arquitetura, móveis, luminárias, cortinas, vistas e objetos','tipo':'modelo 3D','autores':['AVX (feito em código nesta pasta)'],'licenca':'próprio','origem':'cena/*.py'})
    json.dump(r, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'licencas.json'),'w'), ensure_ascii=False, indent=1)
    print(len(r), 'de', len(l))
