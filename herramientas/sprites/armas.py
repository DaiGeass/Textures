"""Armas de fuego por piezas, vista lateral apuntando a la derecha."""
import math, re
from px import hx, mul, mix
from colores import norm

METALES = {
    'pavonado': ('#24272e', '#4a505a', '#7a828e'), 'acero': ('#5e636a', '#9aa0a8', '#d0d4d8'), 'cromo': ('#8a9098', '#c8ced6', '#f4f6f8'),
    'dorado': ('#8a6410', '#d0a032', '#f6dc80'), 'negro': ('#161616', '#2e2e2e', '#555555'), 'arena': ('#7a6a44', '#a8946a', '#d0c098'),
    'militar': ('#3a4628', '#5a6a3c', '#86966a'), 'blanco': ('#9aa4b0', '#dfe6ee', '#ffffff'), 'oxido': ('#5a3020', '#8a5030', '#b07a50'),
    'bronce': ('#6a4418', '#a8702a', '#d8a860'), 'cobre': ('#6a3418', '#b0602a', '#e09060'),
}
MADERAS = {'clara': ('#8a5a30', '#b07a48', '#d0a070'), 'media': ('#5e3a1c', '#8a5a30', '#a8784a'), 'oscura': ('#3a2010', '#5a3418', '#7a4a28'),
           'roja': ('#4a1a10', '#7a3020', '#9a4a30'), 'polimero': ('#141414', '#262626', '#3a3a3a'), 'tan': ('#7a6a4a', '#a89070', '#c8b090'),
           'plastico_rojo': ('#8a1a1a', '#d03030', '#f07070'), 'plastico_azul': ('#1a3a8a', '#3a6ae0', '#8ab0ff'),
           'plastico_verde': ('#1a6a2a', '#3ac04a', '#90f090'), 'plastico_amarillo': ('#a08010', '#f0d030', '#fff08a'),
           'plastico_morado': ('#4a1a7a', '#9a4ae0', '#d0a0ff'), 'plastico_naranja': ('#a04a08', '#f08a1a', '#ffc070')}
BRILLOS = {'electr': '#5ae0ff', 'tesla': '#7ae8ff', 'pulso': '#5ad0ff', 'plasma': '#ff5ae0', 'laser': '#ff3a3a', 'congel': '#a8e8ff',
           'cryo': '#a8e8ff', 'criog': '#a8e8ff', 'sonic': '#b08aff', 'arcan': '#c070ff', 'incendi': '#ff7a1a', 'llama': '#ff7a1a',
           'veneno': '#7aff3a', 'quimic': '#c0ff2a', 'riel': '#5affc0', 'energy': '#5ae0ff', 'ray': '#7aff7a', 'aire': '#e0f4ff'}


class Pincel:
    def __init__(self, L, met, mad, brillo, acento):
        self.L = L
        self.m = [hx(c) for c in met]      # oscuro, medio, claro
        self.w = [hx(c) for c in mad]
        self.g = hx(brillo) if brillo else None
        self.c = hx(acento)
        self.k = hx('#101010')

    def px(self, x, y, c):
        self.L.set(x, y, c)

    def rect(self, x0, y0, x1, y1, pal, sombra=True):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                c = pal[1]
                if sombra and y == y0:
                    c = pal[2]
                elif sombra and y == y1 and y1 > y0:
                    c = pal[0]
                self.L.set(x, y, c)

    def linea(self, x0, y0, x1, y1, c):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            self.L.set(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)


def elegir_estilo(n, r, fam):
    """Metal, madera, brillo y acento segun el nombre."""
    met = r.choice(['pavonado', 'acero', 'negro', 'pavonado', 'acero'])
    mad = r.choice(['media', 'clara', 'oscura', 'polimero', 'media'])
    if re.search(r'\b(1500|1862|1908|1914|arcabuz|mosquete|trabuco|chispa|winchester|mauser|luger|springfield|garand|lewis|gatling|colt|seis tiros)', n):
        met = r.choice(['acero', 'pavonado', 'bronce']); mad = r.choice(['media', 'roja', 'clara'])
    if re.search(r'\b(oro|dorad|gold|magnum)\b', n):
        met = 'dorado'
    if re.search(r'\b(casera|casero|chatarra|hechiza|chimba|recortada|tuberia|tubo|papacanon)', n):
        met = 'oxido'; mad = r.choice(['clara', 'tan', 'media'])
    if re.search(r'\b(militar|asalto|combate|tactic|dmr|antimaterial|javelin|m2|browning|ligera)', n):
        met = r.choice(['negro', 'militar', 'pavonado']); mad = r.choice(['polimero', 'tan', 'polimero'])
    if re.search(r'\b(agua|burbuja|confeti|hidrolanzador|espuma|juguete|rubber|goma)', n):
        met = 'blanco'; mad = r.choice(['plastico_rojo', 'plastico_azul', 'plastico_verde', 'plastico_amarillo', 'plastico_morado', 'plastico_naranja'])
    if re.search(r'\b(fantasma|ghost)', n):
        met = 'blanco'; mad = 'tan'
    if re.search(r'\b(laser|plasma|pulso|tesla|riel|ray|energy|sonic|arcan|congelante)', n):
        met = r.choice(['blanco', 'cromo', 'negro']); mad = 'polimero'
    brillo = None
    for k, v in BRILLOS.items():
        if k in n:
            brillo = v
            break
    acento = r.choice(['#c62828', '#e0b83a', '#2fb5a5', '#3a6ae0', '#f08a1a', '#7a3ad0'])
    if brillo:
        acento = brillo
    return METALES[met], MADERAS[mad], brillo, acento


# --------------------------------------------------------------- piezas
def culata(P, tipo, x1, y):
    if tipo == 'rifle':
        P.rect(0, y - 1, x1, y + 1, P.w); P.rect(0, y + 2, 2, y + 3, P.w); P.px(0, y + 3, P.w[0]); P.px(1, y + 3, P.w[0])
    elif tipo == 'antigua':
        P.rect(0, y, x1, y + 1, P.w); P.rect(0, y + 2, 3, y + 3, P.w); P.px(0, y + 4, P.w[0]); P.px(1, y + 4, P.w[0])
    elif tipo == 'esqueleto':
        P.linea(0, y - 1, x1, y - 1, P.m[1]); P.linea(0, y + 2, x1, y, P.m[1]); P.linea(0, y - 1, 0, y + 2, P.m[1])
    elif tipo == 'plegable':
        P.linea(1, y, x1, y, P.m[0]); P.linea(1, y + 2, x1, y + 1, P.m[0]); P.linea(1, y, 1, y + 2, P.m[0])
    elif tipo == 'tactica':
        P.rect(0, y - 1, x1, y + 2, P.w); P.px(x1 - 1, y + 2, None) if False else None
        P.rect(0, y - 1, 1, y + 3, P.w)


def empunadura(P, x, y, largo=3, inclinada=True, pal=None):
    pal = pal or P.w
    for i in range(largo):
        dx = -(i // 2) if inclinada else 0
        P.px(x + dx, y + i, pal[1]); P.px(x + 1 + dx, y + i, pal[0])
    P.px(x + 2, y, P.k); P.px(x + 3, y + 1, P.k); P.px(x + 2, y + 1, None) if False else None


def cargador(P, tipo, x, y):
    if tipo == 'recto':
        P.rect(x, y, x + 1, y + 3, P.m, sombra=False); P.px(x, y + 3, P.m[0]); P.px(x + 1, y + 3, P.m[0])
    elif tipo == 'curvo':
        for i, dx in enumerate((0, 0, 1, 1, 2)):
            P.px(x + dx, y + i, P.m[1]); P.px(x + dx + 1, y + i, P.m[0])
    elif tipo == 'tambor':
        for yy in range(y, y + 4):
            for xx in range(x - 1, x + 3):
                if (xx - (x + 0.5)) ** 2 + (yy - (y + 1.5)) ** 2 <= 3.2:
                    P.px(xx, yy, P.m[0] if (xx + yy) % 2 else P.m[1])
        P.px(x, y + 1, P.c)
    elif tipo == 'plato':
        P.linea(x - 2, y, x + 3, y, P.m[0]); P.linea(x - 1, y - 1, x + 2, y - 1, P.m[1])
    elif tipo == 'cinta':
        for i in range(4):
            P.px(x + (i % 2), y + i, hx('#d0a040')); P.px(x + 1 + (i % 2), y + i, hx('#8a6a2a'))
    elif tipo == 'caja':
        P.rect(x, y, x + 2, y + 2, P.m)


def mira(P, tipo, x0, x1, y):
    if tipo == 'telescopica':
        P.rect(x0, y - 2, x1, y - 1, P.m); P.px(x1 + 1, y - 2, P.g or hx('#8ad0ff')); P.px(x0 - 1, y - 2, P.m[0])
        P.px(x0 + 1, y, P.m[0]); P.px(x1 - 1, y, P.m[0])
    elif tipo == 'holo':
        P.px(x0, y - 1, P.m[0]); P.px(x0 + 1, y - 2, P.m[0]); P.px(x0 + 2, y - 1, P.m[0]); P.px(x0 + 1, y - 1, P.g or hx('#ff3a3a'))
    elif tipo == 'hierro':
        P.px(x1, y - 1, P.m[2]); P.px(x0, y - 1, P.m[0])
    elif tipo == 'asa':
        P.linea(x0, y - 2, x1, y - 2, P.m[0]); P.px(x0, y - 1, P.m[0]); P.px(x1, y - 1, P.m[0])


# --------------------------------------------------------------- armas completas
def rifle(P, s, r):
    y = 7
    rx0, rx1 = s.get('rx', (4, 8))
    bx = s.get('largo', 15)
    culata(P, s.get('culata', 'rifle'), rx0 - 1, y)
    P.rect(rx0, y - 1, rx1, y + 1, P.m)                                     # cajon
    if s.get('guardamanos', True):
        P.rect(rx1 + 1, y, min(bx - 3, rx1 + s.get('gm', 4)), y + 1, P.w if s.get('gm_madera', True) else P.m)
    P.linea(rx1 + 1, y - 1 if s.get('canon_alto') else y, bx, y - 1 if s.get('canon_alto') else y, P.m[0])     # canon
    if s.get('canon_doble'):
        P.linea(rx1 + 1, y + 1, bx, y + 1, P.m[0])
    if s.get('silenciador'):
        P.rect(bx - 2, y - 1, bx, y + 1, P.m)
    else:
        P.px(bx, y - 1 if s.get('canon_alto') else y, P.m[2])
    empunadura(P, rx0 + 1, y + 2, s.get('emp', 3), True, P.w if s.get('emp_madera', True) else P.m)
    if s.get('cargador'):
        cargador(P, s['cargador'], rx1 - 2 if s['cargador'] != 'plato' else rx1 - 1, y + 2 if s['cargador'] != 'plato' else y - 2)
    if s.get('mira'):
        mira(P, s['mira'], rx0 + 1, rx1, y - 1)
    if s.get('palanca'):
        P.linea(rx0 + 2, y + 2, rx0 + 4, y + 3, P.m[1]); P.px(rx0 + 4, y + 2, P.m[1])
    if s.get('cerrojo'):
        P.px(rx1 - 1, y - 2, P.m[2]); P.px(rx1, y - 2, P.m[2])
    if s.get('bipode'):
        P.linea(bx - 4, y + 1, bx - 5, y + 4, P.m[0]); P.linea(bx - 4, y + 1, bx - 3, y + 4, P.m[0])
    if s.get('bayoneta'):
        P.linea(bx - 1, y + 1, bx + 1, y + 1, P.m[2])
    if s.get('franja'):
        P.px(rx0 + 2, y, P.c); P.px(rx0 + 3, y, P.c)
    if P.g:
        P.px(rx0 + 2, y, P.g); P.px(rx1, y, P.g); P.px(bx - 2, y - 1 if s.get('canon_alto') else y, P.g)


def pistola(P, s, r):
    y = 6
    x0, x1 = 4, s.get('largo', 12)
    P.rect(x0, y - 1, x1, y, P.m)                                            # corredera
    P.rect(x0 + 1, y + 1, x1 - 2, y + 1, (P.m[0], P.m[0], P.m[0]), sombra=False)
    empunadura(P, x0 + 1, y + 2, s.get('emp', 4), True, P.w)
    P.px(x0 + 3, y + 2, P.k); P.px(x0 + 4, y + 3, P.k); P.px(x0 + 3, y + 3, None) if False else None
    if s.get('silenciador'):
        P.rect(x1 + 1, y - 1, min(15, x1 + 3), y, P.m)
    if s.get('mira'):
        P.px(x1 - 1, y - 2, P.m[2]); P.px(x0 + 1, y - 2, P.m[2])
    if s.get('tambor_revolver'):
        P.rect(x0 + 2, y - 1, x0 + 4, y + 1, P.m); P.px(x0 + 3, y, P.m[0]); P.px(x0 + 1, y - 2, P.m[0])
    if s.get('cargador_delante'):       # Mauser C96
        P.rect(x0 + 5, y + 1, x0 + 6, y + 3, P.m)
    if s.get('tubo'):
        P.rect(x0 + 3, y - 2, x1, y - 2, P.w)
    if s.get('juguete'):
        P.rect(x0 + 2, y - 3, x0 + 5, y - 2, (P.w[0], P.c, P.w[2]))
        P.px(x1, y, P.c)
    if P.g:
        P.px(x0 + 3, y - 1, P.g); P.px(x1, y - 1, P.g); P.px(x1 - 3, y - 1, P.g)
    if s.get('franja'):
        P.px(x0 + 6, y, P.c); P.px(x0 + 7, y, P.c)


def raygun(P, s, r):
    y = 7
    nivel = s.get('nivel', 0)
    P.c = hx(['#7aff7a', '#5ab0ff', '#c070ff', '#ffd040', '#ff5a5a'][nivel % 5])
    P.g = P.c
    if nivel >= 2:
        P.m = [hx('#3a3a5a'), hx('#7a7aa8'), hx('#c0c0f0')] if nivel == 2 else [hx('#8a6410'), hx('#d0a032'), hx('#f6dc80')]
    for x in range(3, 11):
        h = 2 if 5 <= x <= 8 else 1
        for yy in range(y - h, y + h + 1):
            P.px(x, yy, P.m[1] if yy > y - h else P.m[2])
    for x in (5, 7, 9):
        P.px(x, y - 2, P.c); P.px(x, y + 2, P.c)
    P.linea(11, y, 13, y, P.m[0]); P.linea(14, y - 2, 14, y + 2, P.m[2]); P.px(13, y - 1, P.m[1]); P.px(13, y + 1, P.m[1])
    P.px(15, y, P.g or P.c)
    empunadura(P, 4, y + 3, 4, True, P.w)


def escopeta(P, s, r):
    s = dict(s)
    s.setdefault('culata', 'rifle'); s.setdefault('canon_doble', s.get('doble', False)); s.setdefault('gm', 5)
    rifle(P, s, r)
    if s.get('corredera'):
        P.rect(9, 8, 11, 8, P.w)


def subfusil(P, s, r):
    s = dict(s)
    s.update(rx=(4, 9), largo=s.get('largo', 13), culata=s.get('culata', 'plegable'), gm=2, gm_madera=s.get('gm_madera', False))
    rifle(P, s, r)


def ametralladora(P, s, r):
    y = 6
    if s.get('gatling'):
        for dy in (-1, 0, 1):
            P.linea(7, y + dy, 15, y + dy, P.m[0] if dy else P.m[1])
        P.rect(4, y - 2, 7, y + 2, P.m); P.rect(8, y - 2, 8, y + 2, P.m); P.rect(13, y - 2, 13, y + 2, P.m)
        P.linea(2, y, 3, y, P.m[0]); P.px(2, y - 1, P.m[0]); P.px(1, y - 2, P.m[0])              # manivela
        if s.get('tripode'):
            P.linea(6, y + 3, 3, y + 8, P.w[0]); P.linea(6, y + 3, 9, y + 8, P.w[0]); P.linea(6, y + 3, 6, y + 8, P.w[0])
        cargador(P, 'cinta', 5, y - 6) if False else None
        if s.get('motor'):
            P.rect(1, y - 1, 3, y + 2, P.w); P.px(2, y, P.c)
        return
    s = dict(s)
    s.update(rx=(3, 9), largo=15, gm=3, gm_madera=s.get('gm_madera', False))
    rifle(P, s, r)
    if s.get('enfriador'):
        P.rect(10, y, 14, y + 2, P.m);
        for x in range(10, 15, 2):
            P.px(x, y + 1, P.m[0])
    if s.get('tripode'):
        P.linea(9, y + 3, 6, y + 8, P.m[0]); P.linea(9, y + 3, 12, y + 8, P.m[0])


def lanzador(P, s, r, tipo):
    y = 6
    if tipo == 'bazuca':
        P.rect(0, y - 1, 15, y + 1, P.w if s.get('verde') else P.m); P.px(0, y, P.k); P.px(15, y, P.k)
        P.rect(4, y + 2, 4, y + 4, P.m); P.rect(9, y + 2, 9, y + 4, P.m)
        P.px(7, y - 2, P.m[0]); P.px(8, y - 3, P.c)
        if s.get('cohetes'):
            P.px(15, y - 1, P.c); P.px(15, y + 1, P.c)
    elif tipo == 'javelin':
        P.rect(0, y - 1, 15, y + 1, (hx('#3a4628'), hx('#5a6a3c'), hx('#86966a'))); P.rect(5, y - 4, 9, y - 2, P.m); P.px(9, y - 3, P.g or hx('#ff3a3a'))
        P.rect(6, y + 2, 7, y + 4, P.m)
    elif tipo == 'lanzallamas':
        for yy in range(y - 3, y + 4):
            P.rect(1, yy, 3, yy, (P.c, P.c, P.c) if yy in (y - 3, y + 3) else (hx('#8a1a1a'), hx('#c02a2a'), hx('#f05050')), sombra=False)
        P.linea(3, y, 13, y, P.m[1]); P.rect(5, y - 1, 9, y + 1, P.m); P.rect(6, y + 2, 7, y + 4, P.w)
        P.px(14, y, hx('#ffb020')); P.px(15, y - 1, hx('#ff6a1a')); P.px(15, y + 1, hx('#ff6a1a')); P.px(15, y, hx('#fff070'))
    elif tipo == 'mortero':
        P.linea(4, 13, 11, 3, P.m[1]); P.linea(5, 13, 12, 3, P.m[0]); P.px(11, 2, P.m[2]); P.px(12, 2, P.m[2])
        P.linea(2, 14, 8, 14, P.m[0]); P.linea(9, 7, 12, 13, P.m[0]); P.linea(9, 7, 7, 13, P.m[0])
    elif tipo == 'canon':
        P.rect(3, y, 14, y + 2, P.m); P.px(15, y + 1, P.k); P.rect(1, y + 1, 3, y + 1, P.m)
        for yy in range(y + 2, y + 8):
            for xx in range(4, 11):
                d = math.hypot(xx - 7, yy - (y + 5))
                if 2.2 <= d <= 3.1:
                    P.px(xx, yy, P.w[1])
                elif d < 0.8:
                    P.px(xx, yy, P.w[0])
    elif tipo == 'riel':
        P.rect(2, y - 2, 15, y - 2, P.m); P.rect(2, y + 2, 15, y + 2, P.m); P.rect(1, y - 1, 5, y + 1, P.m)
        for x in range(6, 15):
            P.px(x, y, P.g or hx('#5affc0') if x % 2 else mul(hx('#5affc0'), 0.6))
        empunadura(P, 2, y + 3, 3, True, P.w)
    elif tipo == 'granadas':
        P.rect(4, y - 1, 13, y + 1, P.m); P.linea(13, y - 1, 15, y - 1, P.m[0]); P.linea(13, y + 1, 15, y + 1, P.m[0])
        if s.get('tambor'):
            cargador(P, 'tambor', 7, y + 2)
        culata(P, 'esqueleto', 3, y); empunadura(P, 5, y + 2, 3, True, P.w)
    elif tipo == 'juguete':
        P.rect(3, y - 1, 13, y + 1, P.w); P.rect(5, y - 4, 9, y - 2, (P.c, P.c, hx('#ffffff')))
        P.px(14, y, P.c); P.px(15, y, hx('#ffffff')); empunadura(P, 4, y + 2, 3, True, P.w)
    if P.g and tipo not in ('riel',):
        P.px(8, y, P.g)


# --------------------------------------------------------------- especificaciones por nombre
ESPECIALES = [
    (r'ak 47|ak47|kalash', ('rifle', dict(culata='rifle', cargador='curvo', mira='hierro', canon_alto=False))),
    (r'thompson', ('subfusil', dict(culata='rifle', cargador='tambor', gm_madera=True, largo=13))),
    (r'mp40', ('subfusil', dict(culata='plegable', cargador='recto', largo=13))),
    (r'sten', ('subfusil', dict(culata='esqueleto', cargador='recto', largo=13, emp_madera=False))),
    (r'lewis', ('ametralladora', dict(cargador='plato', enfriador=True, culata='rifle', gm_madera=True))),
    (r'browning|m2|ma deuce', ('ametralladora', dict(cargador='cinta', tripode=True, culata='esqueleto', canon_alto=True))),
    (r'gatling', ('ametralladora', dict(gatling=True, tripode=True))),
    (r'minigun', ('ametralladora', dict(gatling=True, motor=True))),
    (r'winchester', ('rifle', dict(culata='rifle', palanca=True, gm=6))),
    (r'garand', ('rifle', dict(culata='rifle', gm=6, cerrojo=True))),
    (r'springfield|cerrojo|mosin|mauser 98', ('rifle', dict(culata='rifle', gm=7, cerrojo=True, mira='hierro'))),
    (r'mosquete|arcabuz', ('rifle', dict(culata='antigua', gm=8, bayoneta='mosquete' in 'x', canon_alto=False))),
    (r'trabuco', ('escopeta', dict(culata='antigua', gm=5, silenciador=True))),
    (r'luger', ('pistola', dict(largo=11, emp=4))),
    (r'mauser c96|broomhandle', ('pistola', dict(largo=13, cargador_delante=True, emp=4))),
    (r'antimaterial|50 bmg|barrett', ('rifle', dict(culata='tactica', mira='telescopica', bipode=True, largo=15, canon_alto=True, silenciador=True))),
    (r'precision|dmr|tirador|sniper|francotirador', ('rifle', dict(culata='tactica', mira='telescopica', bipode=True, largo=15))),
    (r'asalto|assault|ligera', ('rifle', dict(culata='tactica', cargador='recto', mira='holo', gm_madera=False))),
    (r'silenciad', ('subfusil', dict(cargador='recto', silenciador=True, culata='plegable'))),
    (r'recortada', ('escopeta', dict(culata='antigua', doble=True, largo=12))),
    (r'dos canones', ('escopeta', dict(doble=True, culata='rifle'))),
    (r'corredera|combate', ('escopeta', dict(corredera=True, culata='tactica', gm_madera=False))),
    (r'automatica|tambor', ('escopeta', dict(cargador='tambor', culata='tactica', gm_madera=False))),
    (r'revolver|seis tiros|magnum', ('pistola', dict(tambor_revolver=True, largo=13))),
    (r'ray gun', ('raygun', {})),
    (r'agua|burbuja|hidrolanzador|confeti|espuma', ('pistola', dict(juguete=True))),
    (r'javelin', ('lanzador:javelin', {})), (r'bazuca|bazooka|rpg', ('lanzador:bazuca', {})),
    (r'lanzacohetes', ('lanzador:bazuca', dict(cohetes=True))),
    (r'lanzallamas', ('lanzador:lanzallamas', {})), (r'mortero', ('lanzador:mortero', {})),
    (r'lanzagranadas de tambor', ('lanzador:granadas', dict(tambor=True))), (r'lanzagranadas|lanzarredes', ('lanzador:granadas', {})),
    (r'riel', ('lanzador:riel', {})), (r'canon de mano|canon de campana|canon montado|canon de chatarra|torreta', ('lanzador:canon', {})),
    (r'canon sonico|canon de aire|canon arcano', ('lanzador:riel', {})),
]


def dibujar(L, nombre, fam, P0, r):
    n = norm(nombre)
    met, mad, brillo, acento = elegir_estilo(n, r, fam)
    P = Pincel(L, met, mad, brillo, acento)
    tipo, spec = None, {}
    for rx, (t, s) in ESPECIALES:
        if re.search(rx, n):
            tipo, spec = t, dict(s)
            break
    if tipo is None:
        tipo = {'pistola': 'pistola', 'revolver': 'pistola', 'rifle': 'rifle', 'escopeta': 'escopeta', 'subfusil': 'subfusil',
                'ametralladora': 'ametralladora', 'francotirador': 'rifle', 'laser': 'pistola', 'lanzacohetes': 'lanzador:bazuca'}[fam]
        if fam == 'revolver':
            spec['tambor_revolver'] = True
        if fam == 'francotirador':
            spec.update(mira='telescopica', culata='tactica', bipode=True)
        if fam == 'rifle':
            spec.update(cargador=r.choice([None, 'recto', 'curvo', None]), mira=r.choice([None, 'hierro', 'holo', 'telescopica']),
                        culata=r.choice(['rifle', 'tactica', 'esqueleto']), gm=r.choice((4, 5, 6)))
        if fam == 'subfusil':
            spec.update(cargador=r.choice(['recto', 'curvo', 'tambor']))
        if fam == 'escopeta':
            spec.update(doble=r.random() < 0.4, corredera=r.random() < 0.5)
        if fam == 'ametralladora':
            spec.update(cargador=r.choice(['cinta', 'caja', 'plato']), tripode=r.random() < 0.5)
        if fam == 'pistola':
            spec.update(largo=r.choice((11, 12, 13)), mira=r.random() < 0.5, silenciador=r.random() < 0.15)
    spec.setdefault('franja', r.random() < 0.35)
    if tipo == 'rifle':
        rifle(P, spec, r)
    elif tipo == 'pistola':
        pistola(P, spec, r)
    elif tipo == 'raygun':
        m = re.search(r'ray gun (i{1,3}|iv|v)\b', n)
        spec['nivel'] = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5}.get(m.group(1), 0) if m else 0
        raygun(P, spec, r)
    elif tipo == 'escopeta':
        escopeta(P, spec, r)
    elif tipo == 'subfusil':
        subfusil(P, spec, r)
    elif tipo == 'ametralladora':
        ametralladora(P, spec, r)
    elif tipo.startswith('lanzador:'):
        if re.search(r'agua|confeti|hidro', n):
            lanzador(P, spec, r, 'juguete')
        else:
            lanzador(P, spec, r, tipo.split(':')[1])
