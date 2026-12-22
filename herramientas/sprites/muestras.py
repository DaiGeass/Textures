import json, random, sys, collections
sys.path.insert(0, '/home/claude/sprites')
from generar import crear
from hoja import hoja
from PIL import Image

def icono_cubo(imgs):
    """Vista isometrica simple para la hoja."""
    top = imgs.get('top') or imgs.get('all'); fr = imgs.get('front') or imgs.get('all'); sd = imgs.get('side') or imgs.get('all')
    out = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    f = fr.resize((8, 9), Image.NEAREST); s2 = sd.resize((8, 9), Image.NEAREST).point(lambda v: int(v * 0.75)); t = top.resize((14, 6), Image.NEAREST)
    out.alpha_composite(t, (1, 1)); out.alpha_composite(f, (0, 6)); out.alpha_composite(s2.convert('RGBA'), (8, 6))
    return out

items = json.load(open('/tmp/objetivo.json'))
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
filtro = sys.argv[2] if len(sys.argv) > 2 else None
sel = [x for x in items if not filtro or filtro in (x["addon"], x.get("grupo")) or (filtro == "nuestros" and x["addon"] in ("OficiosExpandidos","Bajomundo","Ciudad","Mascotas","Psique","Casino")) or (filtro == "addons" and x["addon"] not in ("Arsenal","SaborExpandido","OficiosExpandidos","Bajomundo","Ciudad","Mascotas","Psique","Casino"))]
sel = random.sample(sel, min(48, len(sel)))
S, N = {}, {}
for it in sel:
    info, tipo, imgs = crear(it)
    S[it['id']] = imgs['sprite'] if tipo == '2d' else icono_cubo(imgs)
    N[it['id']] = it['nombre']
hoja(S, N, sys.argv[3] if len(sys.argv) > 3 else '/home/claude/sprites/out/muestra.png', cols=8, esc=6, titulo='Muestra ' + (filtro or 'mezcla'))
