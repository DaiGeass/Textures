"""Agrega al paquete una capa para clientes 1.21.4+ (items/*.json), convirtiendo los overrides
custom_model_data de models/item/*.json. Usa los 'fallback' vanilla del paquete de xMikux cuando existen.
Uso: python3 overlay_1214.py Texturas.zip xmikux.zip"""
import json, re, sys, zipfile

PACK, XM = sys.argv[1], sys.argv[2]
DIR = 'servidor_1_21_4'
z = zipfile.ZipFile(PACK)
files = {n: z.read(n) for n in z.namelist()}
z.close()
xm = zipfile.ZipFile(XM)

def fallback_xm(mat):
    for d in ('ia_overlay_1_21_6_plus', 'ia_overlay_1_21_4_to_5'):
        n = f'{d}/assets/minecraft/items/{mat}.json'
        if n in xm.namelist():
            m = json.loads(xm.read(n))['model']
            return m.get('fallback', m) if m.get('property') in ('custom_model_data', 'minecraft:custom_model_data') else m
    return None

TINTS = {
    'potion': [{'type': 'minecraft:potion', 'default': -13083194}],
    'splash_potion': [{'type': 'minecraft:potion', 'default': -13083194}],
    'lingering_potion': [{'type': 'minecraft:potion', 'default': -13083194}],
    'tipped_arrow': [{'type': 'minecraft:potion', 'default': -13083194}],
    'leather_helmet': [{'type': 'minecraft:dye', 'default': -6265536}], 'leather_chestplate': [{'type': 'minecraft:dye', 'default': -6265536}],
    'leather_leggings': [{'type': 'minecraft:dye', 'default': -6265536}], 'leather_boots': [{'type': 'minecraft:dye', 'default': -6265536}],
    'leather_horse_armor': [{'type': 'minecraft:dye', 'default': -6265536}],
}
NO_SIMPLE = re.compile(r'spawn_egg$|leaves$|^grass_block$|^vine$|^lily_pad$|fern$|^short_grass$|^tall_grass$|^firework_star$|^filled_map$|'
                       r'^(compass|clock|recovery_compass|bow|crossbow|shield|trident|chest|trapped_chest|ender_chest|light|bundle|elytra|'
                       r'fishing_rod|goat_horn|brush|spyglass|player_head|.*_banner|.*_bed|.*_shulker_box|.*_skull|.*_head|decorated_pot|conduit)$')

def fallback(mat):
    f = fallback_xm(mat)
    if f:
        return f
    if NO_SIMPLE.search(mat):
        return None
    m = {'type': 'minecraft:model', 'model': f'minecraft:item/{mat}'}
    if mat in TINTS:
        m['tints'] = TINTS[mat]
    return m

def ref(model):
    return {'type': 'minecraft:model', 'model': model if ':' in model else 'minecraft:' + model}

hechos, saltados = 0, []
for n in list(files):
    m = re.match(r'^assets/minecraft/models/item/([^/]+)\.json$', n)
    if not m:
        continue
    mat = m.group(1)
    d = json.loads(files[n])
    grupos = {}
    for o in d.get('overrides', []):
        pr = o.get('predicate', {})
        c = pr.get('custom_model_data')
        if c is None:
            continue
        grupos.setdefault(c, []).append((pr, o['model']))
    if not grupos:
        continue
    fb = fallback(mat)
    if fb is None:
        saltados.append(mat)
        continue
    entries = []
    for c in sorted(grupos):
        g = grupos[c]
        base = next((mo for pr, mo in g if set(pr) == {'custom_model_data'}), g[0][1])
        modelo = ref(base)
        pulls = sorted([(pr.get('pull', 0), mo) for pr, mo in g if pr.get('pulling') and set(pr) <= {'custom_model_data', 'pulling', 'pull'}])
        if pulls and mat in ('bow', 'crossbow'):
            tens = {'type': 'minecraft:range_dispatch', 'property': 'minecraft:use_duration' if mat == 'bow' else 'minecraft:crossbow/pull',
                    'fallback': ref(pulls[0][1]), 'entries': [{'threshold': t, 'model': ref(mo)} for t, mo in pulls[1:]]}
            if mat == 'bow':
                tens['scale'] = 0.05
            reposo = modelo
            if mat == 'crossbow':
                flecha = next((mo for pr, mo in g if pr.get('charged') and not pr.get('firework')), None)
                cohete = next((mo for pr, mo in g if pr.get('charged') and pr.get('firework')), None)
                casos = []
                if flecha:
                    casos.append({'when': 'arrow', 'model': ref(flecha)})
                if cohete:
                    casos.append({'when': 'rocket', 'model': ref(cohete)})
                if casos:
                    reposo = {'type': 'minecraft:select', 'property': 'minecraft:charge_type', 'cases': casos, 'fallback': modelo}
            modelo = {'type': 'minecraft:condition', 'property': 'minecraft:using_item', 'on_true': tens, 'on_false': reposo}
        entries.append({'threshold': c, 'model': modelo})
        if c + 1 not in grupos:
            simple = {'type': 'minecraft:model', 'model': f'minecraft:item/{mat}'}
            if mat in TINTS:
                simple['tints'] = TINTS[mat]
            entries.append({'threshold': c + 1, 'model': simple})
    item = {'model': {'type': 'minecraft:range_dispatch', 'property': 'minecraft:custom_model_data', 'index': 0, 'fallback': fb, 'entries': entries}}
    files[f'{DIR}/assets/minecraft/items/{mat}.json'] = json.dumps(item, separators=(',', ':')).encode()
    hechos += 1

meta = json.loads(files['pack.mcmeta'])
ov = meta.setdefault('overlays', {}).setdefault('entries', [])
ov[:] = [e for e in ov if e.get('directory') != DIR] + [{'directory': DIR, 'formats': [46, 9999]}]
files['pack.mcmeta'] = json.dumps(meta, ensure_ascii=False, indent=1).encode()
with zipfile.ZipFile(PACK, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
    for k in sorted(files):
        zi = zipfile.ZipInfo(k, (2024, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
        zo.writestr(zi, files[k], compresslevel=9)
print('items 1.21.4:', hechos, ' sin fallback seguro:', len(saltados), saltados[:30])
