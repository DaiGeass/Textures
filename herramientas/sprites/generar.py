"""Genera sprites/modelos para todos los objetos sin textura."""
import json, os, random, re, sys, zlib
sys.path.insert(0, os.path.dirname(__file__))
from px import Lienzo, hx, mul, mix
import formas as F
import bloques as B
from clasificar import clasificar, TINTE
from legendarias import CASCO, PETO, GREBAS, BOTAS
import armas
import formas2 as F2

V = '/tmp/mca/package/minecraft-assets/data/1.21.1'
BM = json.load(open(V + '/blocks_models.json'))

MANO = {'espada', 'espada_curva', 'daga', 'hacha', 'hacha_doble', 'martillo', 'lanza', 'alabarda', 'tridente', 'guadana', 'pico',
        'pala', 'azada', 'varita', 'baculo', 'varilla'}

def armadura(L, P, r, forma, fila_trim):
    L.ascii(forma, {'X': P['a']})
    v = r.randrange(4)
    for y in range(16):
        for x in range(16):
            if not L.get(x, y):
                continue
            if v == 0 and (x * 7 + y * 3) % 9 == 0:
                L.set(x, y, P['A'])
            elif v == 1 and y % 3 == 0:
                L.set(x, y, P['A'])
            elif v == 2 and x in (7, 8):
                L.set(x, y, P['c'])
            elif v == 3 and (x + y) % 4 == 0 and (x in (2, 3, 12, 13) or y in (2, 12)):
                L.set(x, y, P['m'])
    for x in range(16):
        if L.get(x, fila_trim):
            L.set(x, fila_trim, P['b'] if x % 2 else P['c'])

def shuriken(L, P, r):
    F.T(L, ["......a.......", "......ae......", ".....aAa......", "aaaaaAkAaaaaa.", ".....aAa......", "......ae......", "......a......."],
        P, 1, 4)

FAM = {
    'espada': lambda L, P, r, i: F2.espada(L, P, r, largo=r.choice((10, 11, 12)), ancho=r.choice((1, 1, 0)) if 'daga' not in i['n'] else 0, guarda=r.choice((2, 3, 3, 4))),
    'espada_curva': lambda L, P, r, i: F2.espada(L, P, r, largo=11, ancho=1, guarda=2, curva=True),
    'daga': lambda L, P, r, i: F.daga(L, P, r),
    'hacha': lambda L, P, r, i: F.hacha(L, P, r),
    'hacha_doble': lambda L, P, r, i: F.hacha(L, P, r, doble=True),
    'martillo': lambda L, P, r, i: F.martillo(L, P, r),
    'lanza': lambda L, P, r, i: F.lanza(L, P, r),
    'alabarda': lambda L, P, r, i: F.lanza(L, P, r, 'alabarda'),
    'tridente': lambda L, P, r, i: F.lanza(L, P, r, 'tridente'),
    'guadana': lambda L, P, r, i: F.herramienta(L, P, r, 'guadana'),
    'pico': lambda L, P, r, i: F.herramienta(L, P, r, 'pico'),
    'pala': lambda L, P, r, i: F.herramienta(L, P, r, 'pala'),
    'azada': lambda L, P, r, i: F.herramienta(L, P, r, 'azada'),
    'arco': lambda L, P, r, i: F.arco(L, P, r, i.get('estado', 0)),
    'ballesta': lambda L, P, r, i: F.ballesta(L, P, r, i.get('estado', 0)),
    'escudo': lambda L, P, r, i: F.escudo(L, P, r),
    'shuriken': lambda L, P, r, i: shuriken(L, P, r),
    'pistola': lambda L, P, r, i: armas.dibujar(L, i['n'], 'pistola', P, r),
    'revolver': lambda L, P, r, i: armas.dibujar(L, i['n'], 'revolver', P, r),
    'rifle': lambda L, P, r, i: armas.dibujar(L, i['n'], 'rifle', P, r),
    'escopeta': lambda L, P, r, i: armas.dibujar(L, i['n'], 'escopeta', P, r),
    'subfusil': lambda L, P, r, i: armas.dibujar(L, i['n'], 'subfusil', P, r),
    'ametralladora': lambda L, P, r, i: armas.dibujar(L, i['n'], 'ametralladora', P, r),
    'lanzacohetes': lambda L, P, r, i: armas.dibujar(L, i['n'], 'lanzacohetes', P, r),
    'francotirador': lambda L, P, r, i: armas.dibujar(L, i['n'], 'francotirador', P, r),
    'laser': lambda L, P, r, i: armas.dibujar(L, i['n'], 'laser', P, r),
    'bala': lambda L, P, r, i: F.bala(L, P, r), 'cartucho': lambda L, P, r, i: F.cartucho(L, P, r),
    'cargador': lambda L, P, r, i: F.cargador(L, P, r), 'flecha': lambda L, P, r, i: F.flecha(L, P, r),
    'cohete': lambda L, P, r, i: F.cohete(L, P, r), 'granada': lambda L, P, r, i: F.granada(L, P, r),
    'molotov': lambda L, P, r, i: F.molotov(L, P, r), 'c4': lambda L, P, r, i: F.c4(L, P, r),
    'dinamita': lambda L, P, r, i: F.dinamita(L, P, r), 'mina': lambda L, P, r, i: F.mina(L, P, r),
    'dron': lambda L, P, r, i: F.dron(L, P, r),
    'runa': lambda L, P, r, i: F2.runa(L, P, r), 'libro': lambda L, P, r, i: F2.libro(L, P, r),
    'pergamino': lambda L, P, r, i: F.pergamino(L, P, r), 'varita': lambda L, P, r, i: F.varita(L, P, r),
    'baculo': lambda L, P, r, i: F.baculo(L, P, r), 'amuleto': lambda L, P, r, i: F2.amuleto(L, P, r),
    'orbe': lambda L, P, r, i: F2.orbe(L, P, r), 'gema': lambda L, P, r, i: F2.gema(L, P, r),
    'espejo': lambda L, P, r, i: F.espejo(L, P, r),
    'botella': lambda L, P, r, i: F2.botella(L, P, r, None, MAGIA.search(i['n']) is not None), 'botella_vino': lambda L, P, r, i: F2.botella(L, P, r, r.choice((1, 1, 6))),
    'jeringa': lambda L, P, r, i: F.jeringa(L, P, r), 'pastilla': lambda L, P, r, i: F.pastilla(L, P, r),
    'botiquin': lambda L, P, r, i: F.botiquin(L, P, r), 'polvo': lambda L, P, r, i: F2.polvo(L, P, r),
    'bolsa': lambda L, P, r, i: F.bolsa(L, P, r), 'frasco': lambda L, P, r, i: F.frasco(L, P, r),
    'tazon': lambda L, P, r, i: F2.tazon(L, P, r), 'sopa': lambda L, P, r, i: F2.sopa(L, P, r), 'plato': lambda L, P, r, i: F2.plato(L, P, r),
    'pan': lambda L, P, r, i: F2.pan(L, P, r), 'taco': lambda L, P, r, i: F.taco(L, P, r),
    'hamburguesa': lambda L, P, r, i: F.hamburguesa(L, P, r), 'galleta': lambda L, P, r, i: F.galleta(L, P, r),
    'pastel': lambda L, P, r, i: F.pastel(L, P, r), 'helado': lambda L, P, r, i: F.helado(L, P, r),
    'carne': lambda L, P, r, i: F2.carne(L, P, r), 'pescado': lambda L, P, r, i: F.pescado(L, P, r),
    'fruta': lambda L, P, r, i: F.fruta(L, P, r), 'bayas': lambda L, P, r, i: F.bayas(L, P, r),
    'semillas': lambda L, P, r, i: F.semillas(L, P, r), 'rebanadas': lambda L, P, r, i: F.rebanadas(L, P, r),
    'asado': lambda L, P, r, i: F.asado(L, P, r), 'frito': lambda L, P, r, i: F.frito(L, P, r),
    'hervido': lambda L, P, r, i: F.hervido(L, P, r), 'molido': lambda L, P, r, i: F.molido(L, P, r),
    'pure': lambda L, P, r, i: F.pure(L, P, r), 'licuado': lambda L, P, r, i: F.licuado(L, P, r),
    'picado': lambda L, P, r, i: F.picado(L, P, r), 'vaso': lambda L, P, r, i: F.bebida_vaso(L, P, r),
    'taza': lambda L, P, r, i: F.taza(L, P, r), 'tarro': lambda L, P, r, i: F.tarro(L, P, r),
    'lingote': lambda L, P, r, i: F.lingote(L, P, r), 'pepita': lambda L, P, r, i: F.pepita(L, P, r),
    'placa': lambda L, P, r, i: F.placa(L, P, r), 'engrane': lambda L, P, r, i: F.engrane(L, P, r),
    'chip': lambda L, P, r, i: F.chip(L, P, r), 'disco_modulo': lambda L, P, r, i: F.disco_modulo(L, P, r),
    'bobina': lambda L, P, r, i: F.bobina(L, P, r), 'tela': lambda L, P, r, i: F.tela(L, P, r),
    'varilla': lambda L, P, r, i: F.varilla(L, P, r), 'llave': lambda L, P, r, i: F.llave(L, P, r),
    'tarjeta': lambda L, P, r, i: F.tarjeta(L, P, r), 'moneda': lambda L, P, r, i: F.moneda(L, P, r),
    'billete': lambda L, P, r, i: F.billete(L, P, r), 'documento': lambda L, P, r, i: F.documento(L, P, r),
    'collar': lambda L, P, r, i: F.collar(L, P, r), 'hueso': lambda L, P, r, i: F.hueso(L, P, r),
    'caja': lambda L, P, r, i: F.caja(L, P, r), 'brujula': lambda L, P, r, i: F.brujula(L, P, r),
    'telescopio': lambda L, P, r, i: F.telescopio(L, P, r), 'ficha': lambda L, P, r, i: F.ficha(L, P, r),
    'cartas': lambda L, P, r, i: F.cartas(L, P, r), 'huevo': lambda L, P, r, i: F.huevo(L, P, r),
    'elemento': lambda L, P, r, i: F.elemento(L, P, r, i['extra']['simbolo']),
    'casco': lambda L, P, r, i: armadura(L, P, r, CASCO, 5), 'peto': lambda L, P, r, i: armadura(L, P, r, PETO, 5),
    'grebas': lambda L, P, r, i: armadura(L, P, r, GREBAS, 3), 'botas': lambda L, P, r, i: armadura(L, P, r, BOTAS, 9),
    'generico': lambda L, P, r, i: F.generico(L, P, r),
    'planta': lambda L, P, r, i: F.planta(L, P, r),
}

MAGIA = re.compile(r'\b(arcan|magic|magi|mana|elixir|esencia|alma|soul|estelar|lunar|hada|fae|encant|mistic|espectr|fantasma|ether|eter)')
ARMAS_FUEGO = {'pistola', 'revolver', 'rifle', 'escopeta', 'subfusil', 'ametralladora', 'lanzacohetes', 'francotirador', 'laser'}
ACENTOS = ['#e0b83a', '#2fb5a5', '#c62828', '#7a3ad0', '#3aa03a', '#f08a1a', '#3a6ae0', '#e8e8e8']


def es_bloque(mat):
    m = BM.get(mat)
    return bool(m) and any(s in str(m.get('parent', '')) for s in ('cube', 'orientable', 'glazed', 'column'))


def crear(it, estado=None):
    """Devuelve dict con tipo ('2d' o 'cubo'), imagenes y datos del modelo."""
    info = clasificar(it)
    seed = zlib.crc32(it['id'].encode())
    r = random.Random(seed)
    c = info['c'] or ACENTOS[seed % len(ACENTOS)]
    P = F.paleta(info['p'], info['s'], c)
    fam = info['familia']
    if fam is None:
        fam = 'cubo_maquina' if es_bloque(info['mat']) else 'generico'
    info['familia'] = fam
    if estado is not None:
        info['estado'] = estado
    if fam.startswith('cubo_'):
        if fam == 'cubo_maquina':
            imgs = {'front': B.frente_maquina(P, r), 'side': B.lado_maquina(P, r), 'top': B.arriba_maquina(P, r)}
        elif fam == 'cubo_comprimido':
            imgs = {'all': B.bloque_material(P, r, info['extra']['nivel'])}
        elif fam == 'cubo_fantasma':
            imgs = {'all': B.bloque_fantasma(P, r)}
        elif fam == 'cubo_jaula':
            imgs = {'all': B.jaula(P, r)}
        else:
            imgs = {'all': B.bloque_material(P, r)}
        return info, 'cubo', imgs
    L = Lienzo()
    FAM[fam](L, P, r, info)
    if fam not in ARMAS_FUEGO:
        L.sombrear()
    L.contorno()
    if info['extra'].get('estrellas'):
        F.estrella_calidad(L, P, r, min(3, info['extra']['estrellas']))
    return info, '2d', {'sprite': L.imagen()}


if __name__ == '__main__':
    import collections
    from hoja import hoja
    items = json.load(open('/tmp/objetivo.json'))
    random.seed(7)
    fams = collections.defaultdict(list)
    for it in items:
        info = clasificar(it)
        fams[info['familia'] or ('cubo?' if es_bloque(it['mat'].lower()) else 'generico?')].append(it)
    for k, v in sorted(fams.items(), key=lambda t: -len(t[1])):
        print(f'{k:16s} {len(v):5d}  ' + ' | '.join(x['nombre'][:20] for x in random.sample(v, min(5, len(v)))))
