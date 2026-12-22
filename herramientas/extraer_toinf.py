"""Saca de To Infinity solo lo que usa Slimefun por CustomModelData.

Uso: python3 extraer_toinf.py toinf.zip ids_validos.txt salida.zip asignaciones.json
- Solo modelos de objeto con overrides custom_model_data (sin cambios a Minecraft normal,
  sin OptiFine/CIT, sin GUI).
- Copia los modelos y texturas que esos overrides usan, menos texturas vanilla.
"""
import json, re, sys, zipfile

SRC, IDS, OUT, ASIG = sys.argv[1:5]
z = zipfile.ZipFile(SRC)
names = set(z.namelist())

def leer(n):
    t = z.read(n).decode('utf-8-sig', errors='replace')
    t = re.sub(r'^\s*//.*$', '', t, flags=re.M)
    t = re.sub(r',(\s*[}\]])', r'\1', t)      # comas sobrantes
    return json.loads(t)

def ruta_modelo(ref):
    ns, p = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    return 'assets/%s/models/%s.json' % (ns, p), ns, p

def ruta_tex(ref):
    ns, p = ref.split(':', 1) if ':' in ref else ('minecraft', ref)
    return 'assets/%s/textures/%s.png' % (ns, p), ns, p

def es_vanilla(ns, p):
    # rutas vanilla: minecraft:item/x o minecraft:block/x (sin subcarpetas)
    return ns == 'minecraft' and p.count('/') <= 1

# 1) asignaciones de To Infinity
ti = {}
for l in z.read('item-models.yml').decode('utf-8', 'replace').splitlines():
    m = re.match(r'^\s*([A-Z0-9_]+):\s*(\d+)\s*$', l)
    if m and int(m.group(2)) > 0:
        ti[m.group(1)] = int(m.group(2))

validos = {}
for l in open(IDS):
    i, mat = l.rstrip('\n').split('\t')
    validos[i] = mat

# 2) overrides con CMD por material
ov = {}      # material -> lista overrides
for n in names:
    m = re.match(r'^assets/minecraft/models/item/([^/]+)\.json$', n)
    if not m:
        continue
    try:
        d = leer(n)
    except Exception:
        continue
    l = [o for o in d.get('overrides', []) if o.get('predicate', {}).get('custom_model_data')]
    if l:
        base = {k: v for k, v in d.items() if k != 'overrides'}
        ov[m.group(1)] = (base, l)

asig = {}
for i, c in ti.items():
    if i.startswith('_UI_') or i not in validos:
        continue
    mat = validos[i]
    if mat == '?':
        asig[i] = c
        continue
    if mat in ov and any(o['predicate']['custom_model_data'] == c for o in ov[mat][1]):
        asig[i] = c

usados = {}  # material -> set cmd
for i, c in asig.items():
    mat = validos[i]
    if mat == '?':
        for m2, (_, l) in ov.items():
            if any(o['predicate']['custom_model_data'] == c for o in l):
                usados.setdefault(m2, set()).add(c)
    else:
        usados.setdefault(mat, set()).add(c)

# 3) copiar overrides usados + dependencias
salida = {}
pendientes = []
for mat, cs in usados.items():
    base, l = ov[mat]
    keep = [o for o in l if o['predicate']['custom_model_data'] in cs]
    d = dict(base)
    d['overrides'] = keep
    salida['assets/minecraft/models/item/%s.json' % mat] = json.dumps(d).encode()
    for o in keep:
        pendientes.append(o['model'])

vistos = set()
faltan = []
while pendientes:
    ref = pendientes.pop()
    f, ns, p = ruta_modelo(ref)
    if f in vistos:
        continue
    vistos.add(f)
    if es_vanilla(ns, p) and not p.startswith('item/') is False:
        pass
    if f not in names:
        if not es_vanilla(ns, p) and not (ns == 'minecraft' and p.startswith(('builtin/',))):
            faltan.append(f)
        continue
    if es_vanilla(ns, p):
        continue      # no tocar modelos vanilla
    try:
        d = leer(f)
    except Exception:
        faltan.append(f)
        continue
    salida[f] = json.dumps(d).encode()
    if 'parent' in d:
        pendientes.append(d['parent'])
    for t in (d.get('textures') or {}).values():
        if not isinstance(t, str) or t.startswith('#'):
            continue
        tf, tns, tp = ruta_tex(t)
        if es_vanilla(tns, tp):
            continue
        if tf in names:
            salida[tf] = z.read(tf)
            if tf + '.mcmeta' in names:
                salida[tf + '.mcmeta'] = z.read(tf + '.mcmeta')
        else:
            faltan.append(tf)

salida['pack.mcmeta'] = json.dumps({"pack": {"pack_format": 32, "description": "To Infinity (solo Slimefun)"}}).encode()
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as zo:
    for k, v in sorted(salida.items()):
        zo.writestr(k, v)
json.dump(asig, open(ASIG, 'w'))
print('asignados', len(asig), ' archivos', len(salida), ' faltantes', len(faltan), faltan[:10])
