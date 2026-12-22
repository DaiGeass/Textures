"""Arma el paquete 'servidor' con todas las texturas generadas + asignaciones CMD."""
import json, os, re, sys, zipfile, io, collections
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from generar import crear, MANO
from clasificar import TINTE
import legendarias

V = '/tmp/mca/package/minecraft-assets/data/1.21.1'
BM = json.load(open(V + '/blocks_models.json'))
ITEX = set(f[:-4] for f in os.listdir(V + '/items'))
PACK_PREVIO = '/home/claude/rp/Texturas_base.zip'
OUT = '/home/claude/rp/src/servidor.zip'
INICIO = 6_000_001

HANDHELD = re.compile(r'(_sword|_axe|_pickaxe|_shovel|_hoe)$|^(stick|blaze_rod|bone|breeze_rod|debug_stick)$')
ROD = {'carrot_on_a_stick', 'warped_fungus_on_a_stick'}
NO_TOCAR = {'goat_horn', 'brush', 'wolf_armor', 'recovery_compass', 'ender_chest', 'decorated_pot', 'lever', 'ladder',
            'conduit', 'vault', 'tripwire_hook_x', 'sculk_shrieker', 'chiseled_bookshelf', 'calibrated_sculk_sensor', 'crafter', 'chest',
            'trapped_chest', 'compass', 'clock', 'crossbow', 'bow', 'shield', 'trident', 'light', 'bundle', 'elytra',
            'fishing_rod', 'player_head', 'filled_map'}

def base_vanilla(mat):
    """Modelo vanilla del objeto (sin overrides) o None si no es seguro construirlo."""
    if mat in NO_TOCAR or mat.endswith(('_banner', '_skull', '_head', '_shulker_box', '_bed', '_sign', '_hanging_sign')):
        return None
    if mat == 'glow_lichen':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/glow_lichen'}}
    if mat == 'tripwire_hook':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/tripwire_hook'}}
    if mat.endswith('_spawn_egg'):
        return {'parent': 'minecraft:item/template_spawn_egg'}
    if mat in ('potion',):
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/potion_overlay', 'layer1': 'minecraft:item/potion'}}
    if mat in ('splash_potion', 'lingering_potion'):
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/potion_overlay', 'layer1': 'minecraft:item/' + mat}}
    if mat == 'tipped_arrow':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/tipped_arrow_head', 'layer1': 'minecraft:item/tipped_arrow_base'}}
    if mat.startswith('leather_') and mat != 'leather_horse_armor':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/' + mat, 'layer1': 'minecraft:item/' + mat + '_overlay'}}
    if mat == 'firework_star':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/firework_star', 'layer1': 'minecraft:item/firework_star_overlay'}}
    if mat == 'enchanted_golden_apple':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:item/golden_apple'}}
    if mat in ROD:
        return {'parent': 'minecraft:item/handheld_rod', 'textures': {'layer0': 'minecraft:item/' + mat}}
    if mat in ITEX:
        return {'parent': 'minecraft:item/' + ('handheld' if HANDHELD.search(mat) else 'generated'), 'textures': {'layer0': 'minecraft:item/' + mat}}
    m = re.match(r'^waxed_(.+)$', mat)
    if m and m.group(1) in BM:
        return {'parent': 'minecraft:block/' + m.group(1)}
    m = re.match(r'^infested_(.+)$', mat)
    if m and m.group(1) in BM:
        return {'parent': 'minecraft:block/' + m.group(1)}
    if mat + '_inventory' in BM:
        return {'parent': 'minecraft:block/' + mat + '_inventory'}
    if mat.endswith('_stained_glass_pane') or mat == 'glass_pane':
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/' + mat.replace('_pane', '')}}
    if mat in ('snow',):
        return {'parent': 'minecraft:block/snow_height2'}
    if mat in ('suspicious_sand', 'suspicious_gravel'):
        return {'parent': 'minecraft:block/' + mat + '_0'}
    if mat in ('sunflower',):
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/sunflower_front'}}
    if mat in ('large_fern', 'tall_grass', 'lilac', 'peony', 'rose_bush'):
        return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/' + mat + '_top'}}
    if mat in BM:
        p = str(BM[mat].get('parent', ''))
        if 'cross' in p:
            return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/' + mat}}
        if 'torch' in p:
            return {'parent': 'minecraft:item/generated', 'textures': {'layer0': 'minecraft:block/' + mat}}
        if p in ('', '(none)'):
            return None
        return {'parent': 'minecraft:block/' + mat}
    return None


def png(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()


def main():
    items = json.load(open('/tmp/objetivo.json'))
    leg = legendarias.todas()
    prev = zipfile.ZipFile(PACK_PREVIO)
    prev_models = {}
    for n in prev.namelist():
        m = re.match(r'^assets/minecraft/models/item/([^/]+)\.json$', n)
        if m:
            try:
                prev_models[m.group(1)] = json.loads(prev.read(n))
            except Exception:
                pass
    usados = collections.defaultdict(set)
    for mat, d in prev_models.items():
        for o in d.get('overrides', []):
            c = o.get('predicate', {}).get('custom_model_data')
            if c:
                usados[mat].add(c)

    files = {'assets/servidor/textures/item/vacio.png': png(Image.new('RGBA', (16, 16), (0, 0, 0, 0)))}
    overrides = collections.defaultdict(list)
    bases = {}
    asign, omitidos, fams = {}, collections.Counter(), collections.Counter()
    previos = {}
    for l in open('/home/claude/rp/repo/item-models.yml'):
        mm = re.match(r'^([A-Z0-9_]+):\s*(\d+)\s*$', l)
        if mm and int(mm.group(2)) >= INICIO:
            previos[mm.group(1)] = int(mm.group(2))
    prev_asig = json.load(open('/home/claude/rp/asign_servidor.json')) if os.path.exists('/home/claude/rp/asign_servidor.json') else {}
    for k, v in prev_asig.items():
        previos.setdefault(k, v)
    sig = max(previos.values()) + 1 if previos else INICIO
    for it in items:
        mat = it['mat'].lower()
        if mat not in prev_models:
            b = base_vanilla(mat)
            if b is None:
                omitidos[mat] += 1
                continue
            bases[mat] = b
        idl = it['id'].lower()
        info, tipo, imgs = crear(it)
        if it['id'] in leg:
            tipo, imgs = '2d', {'sprite': leg[it['id']]}
        fams[info['familia']] += 1
        if tipo == '2d':
            files[f'assets/servidor/textures/item/{idl}.png'] = png(imgs['sprite'])
            par = 'minecraft:item/handheld' if info['familia'] in MANO else 'minecraft:item/generated'
            if mat in TINTE or mat.endswith('_spawn_egg'):
                tex = {'layer0': 'servidor:item/vacio', 'layer1': 'servidor:item/vacio', 'layer2': f'servidor:item/{idl}'}
            else:
                tex = {'layer0': f'servidor:item/{idl}'}
            model = {'parent': par, 'textures': tex}
        else:
            if 'front' in imgs:
                for k in ('front', 'side', 'top'):
                    files[f'assets/servidor/textures/block/{idl}_{k}.png'] = png(imgs[k])
                model = {'parent': 'minecraft:block/orientable', 'textures': {
                    'front': f'servidor:block/{idl}_front', 'side': f'servidor:block/{idl}_side', 'top': f'servidor:block/{idl}_top',
                    'particle': f'servidor:block/{idl}_side'}}
            else:
                files[f'assets/servidor/textures/block/{idl}.png'] = png(imgs['all'])
                model = {'parent': 'minecraft:block/cube_all', 'textures': {'all': f'servidor:block/{idl}'}}
        anim = mat in ('bow', 'crossbow') and info['familia'] in ('arco', 'ballesta')
        if anim:
            estados = {'bow': [('', 0), ('_p0', 1), ('_p1', 2), ('_p2', 3)],
                       'crossbow': [('', 0), ('_p0', 1), ('_p1', 2), ('_p2', 3), ('_flecha', 4), ('_cohete', 5)]}[mat]
            for suf, est in estados:
                if it['id'] == 'ARS_ARCO_XTABAY':
                    legendarias.arco('#2f4f2f', '#ff9ad5', [(9, 2), (13, 7), (6, 1)], 'tmp', est); spr = legendarias.S['tmp']
                elif it['id'] == 'ARS_BALLESTA_BARBANEGRA':
                    legendarias.ballesta(est, 'tmp'); spr = legendarias.S['tmp']
                else:
                    spr = crear(it, est)[2]['sprite']
                files[f'assets/servidor/textures/item/{idl}{suf}.png'] = png(spr)
                files[f'assets/servidor/models/item/{idl}{suf}.json'] = json.dumps({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'servidor:item/{idl}{suf}'}}, separators=(',', ':')).encode()
        else:
            files[f'assets/servidor/models/item/{idl}.json'] = json.dumps(model, separators=(',', ':')).encode()
        if it['id'] in previos:
            num = previos[it['id']]
        else:
            while sig in usados[mat]:
                sig += 1
            num = sig
            sig += 1
        usados[mat].add(num)
        mio = num
        overrides[mat].append({'predicate': {'custom_model_data': mio}, 'model': f'servidor:item/{idl}'})
        if anim and mat == 'bow':
            M = f'servidor:item/{idl}'
            overrides[mat] += [{'predicate': {'custom_model_data': mio, 'pulling': 1}, 'model': M + '_p0'},
                               {'predicate': {'custom_model_data': mio, 'pulling': 1, 'pull': 0.65}, 'model': M + '_p1'},
                               {'predicate': {'custom_model_data': mio, 'pulling': 1, 'pull': 0.9}, 'model': M + '_p2'}]
        elif anim:
            M = f'servidor:item/{idl}'
            overrides[mat] += [{'predicate': {'custom_model_data': mio, 'pulling': 1}, 'model': M + '_p0'},
                               {'predicate': {'custom_model_data': mio, 'pulling': 1, 'pull': 0.58}, 'model': M + '_p1'},
                               {'predicate': {'custom_model_data': mio, 'pulling': 1, 'pull': 1.0}, 'model': M + '_p2'},
                               {'predicate': {'custom_model_data': mio, 'charged': 1}, 'model': M + '_flecha'},
                               {'predicate': {'custom_model_data': mio, 'charged': 1, 'firework': 1}, 'model': M + '_cohete'}]
        asign[it['id']] = mio

    for mat, ovs in overrides.items():
        d = dict(bases.get(mat) or {k: v for k, v in prev_models[mat].items() if k != 'overrides'})
        d['overrides'] = ovs
        files[f'assets/minecraft/models/item/{mat}.json'] = json.dumps(d, separators=(',', ':')).encode()
    files['pack.mcmeta'] = json.dumps({'pack': {'pack_format': 32, 'description': 'Texturas propias del servidor'}}).encode()
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        for k in sorted(files):
            z.writestr(zipfile.ZipInfo(k, (2024, 1, 1, 0, 0, 0)), files[k])
    json.dump(asign, open('/home/claude/rp/asign_servidor.json', 'w'))
    print('asignados', len(asign), 'materiales', len(overrides), 'bases nuevas', len(bases))
    print('omitidos', sum(omitidos.values()), omitidos.most_common(20))
    print(fams.most_common(15))

if __name__ == '__main__':
    main()
