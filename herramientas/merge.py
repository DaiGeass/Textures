"""Junta varios paquetes de texturas en uno.

Uso: python3 merge.py salida.zip paquete1.zip paquete2.zip ...
Orden: el primero queda abajo, el ultimo arriba (gana en archivos repetidos).
Los modelos de objeto (assets/*/models/item/*.json) con "overrides" se FUSIONAN:
se juntan todas las entradas y se ordenan por custom_model_data (orden estable),
asi conviven las texturas de todos los paquetes sobre el mismo objeto base.
"""
import json, sys, zipfile, re, hashlib

OUT, SRCS = sys.argv[1], sys.argv[2:]
files = {}          # ruta -> bytes
origen = {}         # ruta -> paquete
modelos = {}        # ruta -> dict fusionado
choques = []

def cargar_json(b):
    t = b.decode('utf-8-sig', errors='replace')
    t = re.sub(r'^\s*//.*$', '', t, flags=re.M)
    return json.loads(t)

def cmd(o):
    return o.get('predicate', {}).get('custom_model_data', 0)

for src in SRCS:
    z = zipfile.ZipFile(src)
    raiz = ''
    nombres = [n for n in z.namelist() if not n.endswith('/')]
    if 'pack.mcmeta' not in nombres:   # paquete dentro de una carpeta
        m = [n for n in nombres if n.endswith('/pack.mcmeta') and n.count('/') == 1]
        if m: raiz = m[0][:-len('pack.mcmeta')]
    for n in nombres:
        if raiz and not n.startswith(raiz): continue
        r = n[len(raiz):]
        if r.startswith('__MACOSX') or r.endswith('.DS_Store'): continue
        b = z.read(n)
        es_modelo = re.match(r'^assets/[^/]+/models/item/.+\.json$', r)
        if es_modelo:
            try:
                d = cargar_json(b)
            except Exception:
                d = None
            if d is not None and 'overrides' in d:
                if r in modelos:
                    base = modelos[r]
                    base['overrides'] = base.get('overrides', []) + d['overrides']
                    origen[r] += '+' + src
                else:
                    modelos[r] = d; origen[r] = src
                continue
            if r in modelos:   # el de arriba no trae overrides: se conserva la fusion
                continue
        if r in ('pack.mcmeta', 'pack.png') and r in files:
            continue          # se queda el del primer paquete
        if r in files and (re.match(r'^assets/[^/]+/atlases/.+\.json$', r) or re.match(r'^assets/[^/]+/sounds\.json$', r)):
            try:
                a = cargar_json(files[r]); bb = cargar_json(b)
                if 'sources' in a:
                    a['sources'] = a['sources'] + [x for x in bb.get('sources', []) if x not in a['sources']]
                else:
                    a.update(bb)
                files[r] = json.dumps(a).encode(); origen[r] += '+' + src
                continue
            except Exception:
                pass
        if r in files and files[r] != b and not r.startswith('assets/minecraft/textures/'):
            choques.append((r, origen[r], src))
        files[r] = b; origen[r] = src

for r, d in modelos.items():
    vistos, limpio = set(), []
    for o in d['overrides']:
        k = json.dumps(o, sort_keys=True)
        if k in vistos: continue
        vistos.add(k); limpio.append(o)
    limpio.sort(key=cmd)
    d['overrides'] = limpio
    files[r] = json.dumps(d, separators=(',', ':')).encode()

meta = json.loads(files['pack.mcmeta'].decode('utf-8-sig'))
meta.setdefault('pack', {})['description'] = '\u00a72Texturas del servidor \u00a77(Slimefun, armas y comida)'
files['pack.mcmeta'] = json.dumps(meta, ensure_ascii=False, indent=1).encode()

with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for r in sorted(files):
        zi = zipfile.ZipInfo(r, date_time=(2024, 1, 1, 0, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(zi, files[r])

h = hashlib.sha1(open(OUT, 'rb').read()).hexdigest()
fus = [r for r in modelos if '+' in origen[r]]
print('archivos:', len(files), ' modelos fusionados:', len(fus))
for r in fus: print('  fusion:', r, '<-', origen[r])
print('choques (gana el de arriba):', len(choques))
for c in choques[:40]: print('  ', c)
print('sha1', h)
