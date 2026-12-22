"""Version 2 de familias: mas formas, mas detalle y mas color."""
import math
from px import hx, mul, mix
from formas import T, linea, disco, lum
import formas as F

def brillo(L, pts, c):
    for (x, y) in pts:
        if L.get(x, y):
            L.set(x, y, c)

def chispas(L, r, c, n=3):
    for _ in range(n):
        x, y = r.randrange(1, 15), r.randrange(1, 6)
        if not L.get(x, y):
            L.set(x, y, c)

# ------------------------------------------------------------ botellas
BOT2 = [
    # matraz redondo
    ["......kk......", ".....wGGw.....", "......gg......", ".....gllg.....", "...gllllllg...", "..glellllllg..", "..glllllllLg..",
     "..glllllllLg..", "...gllllLLg...", "....GGGGGG...."],
    # botella alta
    ["......kk......", ".....GwwG.....", "......gg......", "......gg......", ".....gllg.....", ".....glLg.....", "....glllLg....",
     "....glellg....", "....gcccLg....", "....gcccLg....", "....glllLg....", "....GGGGGG...."],
    # tarro
    ["....kkkkkk....", "....gwwwwg....", "...glllllLg...", "...glellllg...", "...gccccccg...", "...gcwcccLg...", "...gllllLLg...",
     "...glllllLg...", "....GGGGGG...."],
    # vial
    [".......kk.....", ".......gg.....", "......gllg....", "......gelg....", "......gllg....", "......gllg....", "......gLlg....",
     "......gllg....", "......gLLg....", ".......GG....."],
    # erlenmeyer
    [".....kkkk.....", "......gg......", "......gg......", ".....gllg.....", "....glellg....", "....gllllg....", "...gllllllg...",
     "..glllllllLg..", ".glllllllLLLg.", ".GGGGGGGGGGGG."],
    # corazon / elixir
    ["......kk......", "......gg......", "...gg.gg.gg...", "..gllggggllg..", "..glelllllLg..", "..gllllllllg..", "...gllllllg...",
     "....gllllg....", ".....gllg.....", "......GG......"],
    # cantimplora
    ["......kk......", ".....cccc.....", "....gggggg....", "...gllllllg...", "..glelllllLg..", "..gllcccllLg..", "..gllcwcllLg..",
     "..gllcccllLg..", "...gllllLLg...", "....GGGGGG...."],
]

def botella(L, P, r, v=None, magia=False):
    v = r.randrange(len(BOT2)) if v is None else v
    corcho = r.choice([P['H'], P['c'], hx('#8a5a30'), hx('#555555')])
    etiqueta = r.choice([P['w'], P['c'], hx('#e8d8b0'), P['b']])
    pal = {**P, 'k': corcho, 'c': etiqueta}
    filas = BOT2[v]
    T(L, filas, pal, 1, max(1, 14 - len(filas)))
    # burbujas
    for _ in range(r.randrange(1, 4)):
        x, y = r.randrange(4, 12), r.randrange(8, 13)
        if L.get(x, y) == P['l']:
            L.set(x, y, P['e'])
    if magia:
        chispas(L, r, P['e'], 3)

# ------------------------------------------------------------ platillos
CUENCOS = ['#8a5a30', '#e8e0d0', '#5a7aa8', '#b05a3a', '#3a3a3a', '#c8a040', '#7a9a6a']

def cuenco(L, r):
    c = hx(r.choice(CUENCOS))
    T(L, [".kkkkkkkkkkkk.", "kbbbbbbbbbbbbk", ".kbbbbbbbbbbk.", "..kbbbbbbbbk..", "...kkkkkkkk..."], {'b': c, 'k': mul(c, 0.65)}, 1, 9)
    if r.random() < 0.5:
        for x in range(3, 13, 3):
            L.set(x, 11, mul(c, 1.25))
    return c

def guarnicion(L, r, P, pts):
    g = r.choice(['hoja', 'chile', 'limon', 'queso', 'huevo', 'semillas'])
    for i, (x, y) in enumerate(pts):
        if g == 'hoja':
            L.set(x, y, hx('#3aa03a')); L.set(x + 1, y - 1, hx('#5ad05a'))
        elif g == 'chile':
            L.set(x, y, hx('#d02a1a')); L.set(x + 1, y, hx('#e04a2a')); L.set(x + 2, y - 1, hx('#3a8a2a'))
        elif g == 'limon':
            L.set(x, y, hx('#c8f050')); L.set(x + 1, y, hx('#e8ff90'))
        elif g == 'queso':
            L.set(x, y, hx('#f0d060')); L.set(x, y - 1, hx('#f8e890'))
        elif g == 'huevo':
            L.set(x, y, hx('#f8f8f0')); L.set(x + 1, y, hx('#f0b020'))
        else:
            L.set(x, y, hx('#f0e8d0'))

def tazon(L, P, r):
    cuenco(L, r)
    forma = r.randrange(3)
    for x in range(2, 14):
        for y in (7, 8, 9):
            if y == 7 and not (4 <= x <= 11):
                continue
            if forma == 1 and y == 7 and x % 3 == 0:
                continue
            L.set(x, y, P['a'] if (x * 3 + y + forma) % 4 else P['A'])
    if forma == 2:
        for x in range(4, 12, 2):
            L.set(x, 6, P['b'])
    L.set(7, 7, P['e'])
    guarnicion(L, r, P, [(5, 7), (9, 6)][: 1 + r.randrange(2)])

def sopa(L, P, r):
    cuenco(L, r)
    for x in range(2, 14):
        L.set(x, 9, P['a'] if x % 3 else P['e'])
    for x in range(3, 13):
        L.set(x, 10, P['a'])
    guarnicion(L, r, P, [(5, 9), (9, 9)][: 1 + r.randrange(2)])
    for (x, y) in [(5, 5), (6, 4), (9, 6), (10, 5), (7, 3)][: 3 + r.randrange(3)]:
        L.set(x, y, hx('#e8e8e8'))
    if r.random() < 0.4:
        linea(L, 12, 9, 15, 4, hx('#c8c8c8'))

def plato(L, P, r):
    borde = hx(r.choice(['#f4f4f4', '#e8e0d0', '#c8d8f0', '#f0d8d8']))
    T(L, ["....wwwwwwww....", "..wwGGGGGGGGww..", ".wGGGGGGGGGGGGw.", "..wwGGGGGGGGww..", "....wwwwwwww...."],
      {'w': borde, 'G': mul(borde, 0.8)}, 0, 10)
    forma = r.randrange(4)
    if forma == 0:
        disco(L, 7.5, 9.5, 3.8, P['a'], lambda x, y: y <= 11)
    elif forma == 1:
        for x in range(3, 13):
            for y in range(7, 11):
                if (x + y) % 3 or y > 8:
                    L.set(x, y, P['a'] if y > 7 else P['e'])
    elif forma == 2:
        for (cx, cy) in [(5, 9), (8, 8), (10, 10)]:
            disco(L, cx, cy, 1.8, P['a'])
            L.set(cx, cy - 1, P['e'])
    else:
        disco(L, 6, 9.5, 2.5, P['a']); disco(L, 10.5, 9.5, 2.2, P['b'])
    disco(L, 6, 8.5, 0.8, P['e'])
    guarnicion(L, r, P, [(9, 8), (5, 10)][: 1 + r.randrange(2)])

def pan(L, P, r):
    v = r.randrange(6)
    if v == 0:
        T(L, ["....aaaaaaa.....", "..aaeeaeeaeaa...", ".aeaaeaaeaaeaa..", ".aaaaaaaaaaaaA..", ".aaaaaaaaaaaaA..", "..AAAAAAAAAAAA.."], P, 0, 6)
    elif v == 1:
        disco(L, 7.5, 9, 4.8, P['a']); disco(L, 7.5, 9, 4.8, P['A'], lambda x, y: y > 11)
        for (x, y) in [(6, 6), (9, 7), (7, 8), (5, 8)]:
            L.set(x, y, P['e'])
    elif v == 2:
        L.diag(-9, 9, -1, 1, lambda a, p, x, y: P['e'] if p == 1 and a % 4 == 0 else (P['a'] if p >= 0 else P['A']))
    elif v == 3:
        T(L, ["..a..........a..", ".aAa........aAa.", ".aeaa......aaea.", "..aeaaa..aaaea..", "...aaeaaaaeaa...", ".....aaaaaa....."], P, 0, 6)
    elif v == 4:
        T(L, ["....eeeeeeee....", "..eaaaaaaaaaae..", ".eaaAaaaaAaaaae.", ".eaaaaaaaaaaaae.", "..eaaaaAaaaaae..", "....eeeeeeee...."], P, 0, 6)
    else:
        for (cx, cy) in [(5, 9), (10, 9), (7.5, 6)]:
            disco(L, cx, cy, 2.6, P['a'])
            L.set(int(cx), int(cy) - 1, P['e'])
    if r.random() < 0.4:
        for _ in range(4):
            x, y = r.randrange(3, 13), r.randrange(6, 11)
            if L.get(x, y):
                L.set(x, y, r.choice([hx('#f4f4f4'), hx('#3a2a1a'), P['c']]))

def carne(L, P, r):
    v = r.randrange(4)
    if v == 0:
        F.carne(L, P, r)
    elif v == 1:      # muslo
        disco(L, 6.5, 7, 4, P['a']); disco(L, 6.5, 7, 4, P['A'], lambda x, y: x + y > 15)
        linea(L, 9, 10, 12, 13, hx('#efe6cf')); L.set(13, 13, hx('#efe6cf')); L.set(12, 14, hx('#efe6cf'))
        L.set(5, 5, P['e'])
    elif v == 2:      # brocheta
        linea(L, 2, 13, 13, 2, hx('#9c6b3c'))
        for (cx, cy), c in zip([(5, 10), (8, 7), (11, 4)], [P['a'], hx('#3aa03a'), P['a']]):
            disco(L, cx, cy, 1.6, c)
    else:             # costillas
        T(L, ["..waaaaaaaaaa...", ".waaeaaaaaaaaA..", ".waaaaaaaaaaaA..", ".wAaAaAaAaAaAA..", "..w.w.w.w.w.w..."], P, 0, 6)

def gema(L, P, r):
    v = r.randrange(5)
    if v == 0:
        F.gema(L, P, r)
    elif v == 1:
        F.cristal(L, P, r)
    elif v == 2:      # redonda facetada
        disco(L, 7.5, 7.5, 5, P['a']); disco(L, 7.5, 7.5, 5, P['A'], lambda x, y: x + y > 16)
        linea(L, 4, 7, 11, 7, P['e']); linea(L, 7, 3, 7, 12, P['A']); L.set(5, 5, P['w'])
    elif v == 3:      # gota
        for y in range(2, 14):
            w = min(y - 1, 5) if y < 9 else max(0, 5 - (y - 9) * 1.3)
            for x in range(int(7.5 - w), int(7.5 + w) + 1):
                L.set(x, y, P['a'] if x < 8 else P['A'])
        L.set(6, 7, P['e']); L.set(6, 8, P['w'])
    else:             # corte esmeralda
        T(L, ["..eeeeeeeeee..", ".eaaaaaaaaaaA.", "eaaeeeeeeeaaAA", "eaaeaaaaaAaaAA", "eaaeaaaaaAaaAA", "eaaeAAAAAAaaAA", ".AaaaaaaaaaaA.",
              "..AAAAAAAAAA.."], P, 1, 4)
    chispas(L, r, P['e'], 2)

GLIFO_STONE = ['#7a7a82', '#5a5a66', '#8a7a6a', '#4a5a6a', '#6a5a7a', '#3a3a42']

def runa(L, P, r):
    piedra = hx(r.choice(GLIFO_STONE))
    forma = r.randrange(3)
    if forma == 0:
        disco(L, 7.5, 7.5, 6, piedra); disco(L, 7.5, 7.5, 6, mul(piedra, 0.7), lambda x, y: x + y > 17)
    elif forma == 1:
        T(L, ["..aaaaaaaaaa..", ".aaaaaaaaaaaa.", "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA",
              "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA", "aaaaaaaaaaaaaA", ".aaaaaaaaaaaA.", "..AAAAAAAAAA.."], {'a': piedra, 'A': mul(piedra, 0.7)}, 1, 2)
    else:
        T(L, [".....aaa......", "....aaaaa.....", "...aaaaaaa....", "..aaaaaaaaa...", ".aaaaaaaaaaa..", "aaaaaaaaaaaaa.", ".aaaaaaaaaaaA.",
              "..aaaaaaaaaA..", "...aaaaaaaA...", "....aaaaaA....", ".....AAAA....."], {'a': piedra, 'A': mul(piedra, 0.7)}, 1, 2)
    # glifo simetrico procedimental 5x7
    g = [[0] * 5 for _ in range(7)]
    for y in range(7):
        for x in range(3):
            if r.random() < 0.45:
                g[y][x] = g[y][4 - x] = 1
    g[3][2] = 1
    for y in range(7):
        for x in range(5):
            if g[y][x]:
                L.set(5 + x, 4 + y, P['a'])
    for y in range(7):
        for x in range(5):
            if g[y][x] and r.random() < 0.3:
                L.set(5 + x, 4 + y, P['e'])

def espada(L, P, r, largo=11, ancho=1, guarda=3, curva=False):
    F.mango(L, P, r)
    gt = r.randrange(4)
    g = P['c'] if r.random() < 0.6 else P['b']
    if gt == 0:
        L.diag(-6, -5, -guarda, guarda, g)
    elif gt == 1:
        L.diag(-6, -5, -guarda, guarda, g, lambda a, p, x, y: abs(p) < guarda or a == -6)
        L.diag(-7, -7, -guarda, guarda, g, lambda a, p, x, y: abs(p) == guarda)
    elif gt == 2:
        L.diag(-6, -6, -2, 2, g); L.diag(-5, -5, -3, 3, g, lambda a, p, x, y: abs(p) == 3 or p == 0)
    else:
        L.diag(-6, -5, -guarda - 1, guarda + 1, g, lambda a, p, x, y: abs(p) >= 2 or a == -5)
    hi = P['e']
    patron = r.randrange(4)
    def hoja(a, p, x, y):
        if p == ancho:
            return hi
        if p == -ancho:
            return P['A']
        if patron == 1 and a % 3 == 0:
            return P['b']
        if patron == 2 and p == 0:
            return mix(P['a'], P['c'], 0.35)
        return P['a']
    cond = (lambda a, p, x, y: p >= -ancho + (1 if a > largo - 4 else 0)) if curva else None
    if patron == 3:
        cond0 = cond
        cond = lambda a, p, x, y: (cond0 is None or cond0(a, p, x, y)) and not (p == -ancho and a % 2 == 0 and a > 0)
    L.diag(-4, largo, -ancho, ancho, hoja, cond)
    L.diag(largo + 1, largo + 2, 0, 0, hi)
    if r.random() < 0.5:
        L.set(*_xy(-13), P['c'] if r.random() < 0.5 else hx('#e03a5a'))

def _xy(a, p=0):
    return ((a + p + 15) // 2, (p - a + 15) // 2)

def amuleto(L, P, r):
    F.amuleto(L, P, r)
    chispas(L, r, P['e'], 2)

def orbe(L, P, r):
    F.orbe(L, P, r)
    if r.random() < 0.5:
        for y in range(16):
            for x in range(16):
                if L.get(x, y) and (x * 5 + y * 3) % 7 == 0:
                    L.set(x, y, P['b'])
    if r.random() < 0.5:
        T(L, ["cccc", "cccc"], {'c': P['c']}, 6, 13)

def libro(L, P, r):
    F.libro(L, P, r)
    if r.random() < 0.6:
        for (x, y) in [(4, 3), (4, 13)]:
            L.set(x, y, P['c']); L.set(x + 1, y, P['c'])
    if r.random() < 0.5:
        L.set(11, 7, hx('#e03a5a'))

def polvo(L, P, r):
    v = r.randrange(3)
    if v == 0:
        F.polvo(L, P, r)
    elif v == 1:
        F.bolsa(L, P, r)
        for (x, y) in [(6, 3), (7, 2), (9, 3)]:
            L.set(x, y, P['a'])
    else:
        T(L, ["...kkkkkkkk...", "...gwwwwwwg...", "..glllllllLg..", "..glellllllg..", "..gcccccccLg..", "..glllllllLg..", "..gllllllLLg..",
              "...GGGGGGGG..."], {**P, 'k': P['H'], 'c': P['w']}, 1, 5)
