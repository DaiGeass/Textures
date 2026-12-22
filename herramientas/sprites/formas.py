"""Familias de sprites. Cada familia dibuja en un Lienzo con una paleta de roles y un rng."""
import math
from px import Lienzo, hx, mul, mix

# ----------------------------------------------------------------- paleta
def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]

def paleta(p, s=None, c=None, r=None):
    P = hx(p) if isinstance(p, str) else p
    S = hx(s) if isinstance(s, str) and s else (mul(P, 0.62) if lum(P) > 90 else mix(P, (230, 230, 230, 255), 0.45))
    Cc = hx(c) if isinstance(c, str) and c else hx('#e0b83a')
    return {
        'a': P, 'A': mul(P, 0.72), 'e': mix(P, (255, 255, 255, 255), 0.45),
        'b': S, 'B': mul(S, 0.7), 'c': Cc, 'C': mul(Cc, 0.7),
        'm': hx('#b8bcc2'), 'M': hx('#6e737a'), 'h': hx('#7a5230'), 'H': hx('#4e3220'),
        'w': hx('#f4f4f4'), 'k': hx('#202020'), 'g': hx('#cfeff7'), 'G': hx('#8ab8c8'),
        'r': hx('#c62828'), 'v': hx('#3aa03a'), 'y': hx('#f0d02a'), 'o': hx('#f08a1a'),
        'l': P, 'L': mul(P, 0.75),
    }

def T(L, filas, pal, dx=0, dy=0):
    for y, f in enumerate(filas):
        for x, ch in enumerate(f):
            if ch in pal:
                L.set(x + dx, y + dy, pal[ch])

def linea(L, x0, y0, x1, y1, c):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    e = dx + dy
    while True:
        L.set(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * e
        if e2 >= dy:
            e += dy; x0 += sx
        if e2 <= dx:
            e += dx; y0 += sy

def disco(L, cx, cy, r, c, cond=None):
    for y in range(16):
        for x in range(16):
            if math.hypot(x - cx, y - cy) <= r and (cond is None or cond(x, y)):
                L.set(x, y, c)

# ----------------------------------------------------------------- armas blancas (diagonal)
def mango(L, P, r, a0=-12, a1=-6):
    L.diag(a0, a1, 0, 0, lambda a, p, x, y: P['h'] if a % 4 in (1, 2) else P['H'])
    L.diag(a0 - 1, a0, -1, 1, P['c'] if r.random() < 0.5 else P['M'])

def espada(L, P, r, largo=11, ancho=1, guarda=3, curva=False):
    mango(L, P, r)
    g = P['c'] if r.random() < 0.6 else P['b']
    L.diag(-6, -5, -guarda, guarda, g)
    hi = P['e']
    L.diag(-4, largo, -ancho, ancho,
           lambda a, p, x, y: hi if p == ancho else (P['A'] if p == -ancho else P['a']),
           (lambda a, p, x, y: p >= -ancho + (1 if a > largo - 4 else 0)) if curva else None)
    L.diag(largo + 1, largo + 2, 0, 0, hi)
    if r.random() < 0.4:
        L.diag(-3, largo - 2, 0, 0, P['b'], lambda a, p, x, y: a % 2 == 1)   # canal

def daga(L, P, r):
    L.diag(-8, -3, 0, 0, lambda a, p, x, y: P['h'] if a % 2 else P['H'])
    L.diag(-9, -8, -1, 1, P['c'])
    L.diag(-2, -2, -2, 2, P['b'])
    L.diag(-1, 7, -1, 1, lambda a, p, x, y: P['e'] if p == 1 else P['a'], lambda a, p, x, y: abs(p) <= (1 if a < 6 else 0))

def hacha(L, P, r, doble=False):
    mango(L, P, r, -12, 7)
    filas = ["......aaa.......", ".....aaaab......", "....eaaaab......", "....eaaab.......", ".....eab........"]
    T(L, filas, P, 0, 1)
    if doble:
        T(L, [".........b......", "........bAAA....", "........bAAAe...", ".........AAe....", "..........e....."], P, 2, 3)

def martillo(L, P, r):
    mango(L, P, r, -12, 4)
    L.diag(4, 10, -4, 4, lambda a, p, x, y: P['e'] if a == 10 else (P['A'] if a == 4 else P['a']))
    if r.random() < 0.5:
        L.diag(7, 7, -4, 4, P['c'])

def lanza(L, P, r, tipo='lanza'):
    L.diag(-13, 5, 0, 0, lambda a, p, x, y: P['h'] if a % 5 else P['b'])
    if tipo == 'alabarda':
        L.diag(4, 12, -1, 1, P['a'], lambda a, p, x, y: abs(p) <= (0 if a > 10 else 1))
        L.diag(4, 8, -5, -2, P['a'], lambda a, p, x, y: -p - 2 <= (8 - a))
        L.diag(5, 6, 2, 3, P['A'])
    elif tipo == 'tridente':
        L.diag(5, 6, -3, 3, P['A'])
        L.diag(7, 11, -3, 3, P['a'], lambda a, p, x, y: abs(p) in (0, 3) or (abs(p) == 2 and a == 7))
        L.diag(12, 13, 0, 0, P['e'])
        L.diag(11, 11, -3, 3, P['e'], lambda a, p, x, y: abs(p) == 3)
    else:
        L.diag(6, 13, -2, 2, lambda a, p, x, y: P['e'] if p > 0 else P['a'], lambda a, p, x, y: abs(p) <= (2 if 8 <= a <= 10 else 1 if a < 12 else 0))
        L.diag(5, 5, -1, 1, P['c'])

def herramienta(L, P, r, tipo):
    mango(L, P, r, -12, 6 if tipo != 'pala' else 4)
    if tipo == 'pico':
        T(L, ["..aaaa..........", ".a....aaa.......", "........ae......", "........aea.....", ".........ea.....", "..........a.....", "...........a...."], P, 3, 1)
    elif tipo == 'pala':
        L.diag(5, 11, -2, 2, lambda a, p, x, y: P['e'] if p > 0 else P['a'], lambda a, p, x, y: abs(p) <= (1 if a in (5, 11) else 2))
    elif tipo == 'azada':
        T(L, ["......aaaa......", "........aaa.....", "..........a.....", "................"], P, 1, 2)
    elif tipo == 'guadana':
        T(L, ["....aaaa........", "..aaeeeeaa......", ".aee....eeaaa...", "ae..........aa..", "e...............", ], P, 0, 1)

def cuerda_arco(L, color, estado, flecha_c=None, punta=None):
    """estado 0 = reposo; 1..3 = tensado. Puntas de la cuerda en (2,3) y (12,13)."""
    if estado == 0:
        for i in range(2, 13):
            L.set(i, i + 1, color)
        return
    k = estado + 1
    q = (7 - k, 8 + k)
    linea(L, 2, 3, q[0], q[1], color); linea(L, 12, 13, q[0], q[1], color)
    linea(L, q[0] + 1, q[1] - 1, q[0] + 9, q[1] - 9, flecha_c or hx('#9c6b3c'))
    L.set(q[0] + 9, q[1] - 9, punta or hx('#d8d8d8')); L.set(q[0] + 10, q[1] - 10, punta or hx('#d8d8d8'))
    L.set(q[0], q[1] - 1, hx('#f0f0f0')); L.set(q[0] + 1, q[1], hx('#f0f0f0'))

def arco(L, P, r, estado=0):
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 1, y - 14)
            if 11.6 <= d < 13.1 and x >= 1 and y <= 14 and not (x == 1 and y == 14):
                L.set(x, y, P['a'] if (x + y) % 5 else P['c'])
    cuerda_arco(L, P['w'], estado)
    L.set(7, 5, P['H']); L.set(8, 6, P['H'])

def cuerda_ballesta(L, color, estado, virote=None, punta=None):
    """estado: 0 reposo, 1..3 tensado, 4 cargada flecha, 5 cargada cohete."""
    nocks = {0: None, 1: (7, 8), 2: (6, 9), 3: (5, 10), 4: (5, 10), 5: (5, 10)}
    q = nocks[estado]
    if q is None:
        linea(L, 3, 3, 12, 12, color)
    else:
        linea(L, 3, 3, q[0], q[1], color); linea(L, 12, 12, q[0], q[1], color)
    if estado == 4:
        linea(L, 6, 9, 12, 3, virote or hx('#9c6b3c'))
        L.set(12, 3, punta or hx('#d8d8d8')); L.set(13, 2, punta or hx('#d8d8d8'))
    elif estado == 5:
        linea(L, 6, 9, 11, 4, hx('#c62828')); L.set(12, 3, hx('#f0f0f0')); L.set(13, 2, hx('#f0f0f0')); L.set(7, 9, hx('#f0d02a'))

def ballesta(L, P, r, estado=4):
    linea(L, 1, 14, 10, 5, P['h'])
    L.set(1, 13, P['H']); L.set(2, 14, P['H'])
    linea(L, 3, 2, 9, 6, P['a']); linea(L, 9, 6, 13, 12, P['a'])
    cuerda_ballesta(L, P['w'], estado, P['b'], P['e'])

def escudo(L, P, r):
    v = r.randrange(3)
    if v == 0:
        filas = ["..aaaaaaaaaaa...", "..abbbbbbbbba...", "..abbbbbbbbba...", "..abbbbcbbbba...", "..abbbcccbbba...",
                 "..abbbbcbbbba...", "..abbbbbbbbba...", "...abbbbbbba....", "....abbbbba.....", ".....abbba......", "......aaa......."]
        T(L, filas, P, 1, 2)
    elif v == 1:
        disco(L, 7.5, 7.5, 6.4, P['a'])
        disco(L, 7.5, 7.5, 5.2, P['b'])
        disco(L, 7.5, 7.5, 1.8, P['c'])
    else:
        filas = ["..aaaaaaaaaa....", "..abbbbbbbba....", "..abbbbbbbba....", "..abbbccbbba....", "..abbbccbbba....",
                 "..abbbbbbbba....", "..abbbbbbbba....", "..abbbbbbbba....", "..abbbbbbbba....", "..abbbbbbbba....", "..aaaaaaaaaa...."]
        T(L, filas, P, 1, 2)

# ----------------------------------------------------------------- armas de fuego (vista lateral)
ARMAS = {
    'pistola': ["................", "................", "................", "................",
                "...mmmmmmmmmmk..", "...MmmmmmmmmM...", "...MMkkMMMMMM...", "....hh.k........", "....hhkk........",
                "...hhh..........", "...hhh..........", "...HHH.........."],
    'revolver': ["................", "................", "................", "................",
                 ".......mmmmmmmk.", "....mmaaaMMMM...", "....MMaaaM......", "....hh.k........", "...hhhkk........",
                 "..hhhh..........", "..hhh...........", "..HHH..........."],
    'rifle': ["................", "................", "................", "................", "......cc........",
              "..h..MMMM.......", ".hhhhmmmmmmmmmmk", ".hhhhhMMMMMMMM..", ".hhh...k.aa.....", "hhh....kkaa.....",
              "hH.......a......", "................"],
    'escopeta': ["................", "................", "................", "................", "................",
                 "....mmmmmmmmmmmk", "hhhhMMMMMMMMMMM.", "hhhhhhkhhhhh....", "hhh...kk........", "HH..............",
                 "................"],
    'subfusil': ["................", "................", "................", "................", "................",
                 ".kk.mmmmmmmmmk..", ".kkkMMMMMMMMM...", ".kk...kk.aa.....", ".......k.aa.....", ".........aa.....",
                 ".........aa.....", "................"],
    'ametralladora': ["................", "................", "................", "....cccc........", "....cccc........",
                      ".hh.MMMMMMMMMMMk", "hhhhmmmmmmmmmmmk", "hhhhMMMMMMMMMMM.", "hh.kk..yyyy.....", "hh..k.yyyyy.....",
                      "....k..k..k.....", "....k...........", "...kkk.........."],
    'lanzacohetes': ["................", "................", "................", "................", "aaaaaaaaaaaaaaa.",
                     "akkkkkkkkkkkkkka", "aaaaaaaaaaaaaaa.", "....hh..k.......", "....hh..k.......", "....HH..........",
                     "................"],
    'francotirador': ["................", "................", "................", "....kMMMMk......", "....kmmmmk......",
                      ".hh...kk........", "hhhhhmmmmmmmmmmk", "hhhhhhMMMMMMMMM.", "hh....kk........", "hH.....k........",
                      "................"],
    'laser': ["................", "................", "................", "................", "....ccc.........",
              "..aaaaaaaaaee...", ".aawwwwwwaaeec..", "..aaaaaaaaaee...", "....aa.k........", "....aakk........",
              "...aaa..........", "...AAA.........."],
}

def arma_fuego(L, P, r, tipo):
    T(L, ARMAS[tipo], P, 0, 1)

# ----------------------------------------------------------------- municion y explosivos
def bala(L, P, r):
    for i, dx in enumerate((3, 7, 11)):
        T(L, [".e.", "eae", "aaa", "ccc", "ccc", "ccc", "CCC"], P, dx - 1, 4 + (i % 2))

def cartucho(L, P, r):
    T(L, ["....aaaaaa......", "...aeaaaaaA.....", "...aeaaaaaA.....", "...aeaaaaaA.....", "...aeaaaaaA.....",
          "...aeaaaaaA.....", "...ccccccccC....", "...cwcccccC.....", "....ccccccC....."], P, 2, 3)

def cargador(L, P, r):
    T(L, ["....mmm.....", "...MyyyM....", "...MaaaM....", "...MaaaM....", "....MaaaM...", "....MaaaM...", "....MaaaM...",
          ".....MaaaM..", ".....MaaaM..", ".....MMMMM.."], P, 2, 2)

def flecha(L, P, r):
    L.diag(-11, 9, 0, 0, P['h'])
    L.diag(9, 12, -2, 2, P['a'], lambda a, p, x, y: abs(p) <= 12 - a)
    L.diag(-12, -8, -2, 2, P['b'], lambda a, p, x, y: abs(p) == 2 or (abs(p) == 1 and a % 2))

def cohete(L, P, r):
    L.diag(-8, 8, -1, 1, lambda a, p, x, y: P['w'] if p == 1 else P['a'])
    L.diag(9, 11, -1, 1, P['c'], lambda a, p, x, y: abs(p) <= 11 - a)
    L.diag(-11, -7, -3, 3, P['b'], lambda a, p, x, y: abs(p) >= 2 and abs(p) - 2 <= -7 - a + 4)
    L.diag(-12, -10, 0, 0, P['o'])

def granada(L, P, r):
    disco(L, 7.5, 9.5, 4.6, P['a'])
    for y in range(6, 14):
        for x in range(3, 13):
            if L.get(x, y) and (x + y) % 3 == 0:
                L.set(x, y, P['A'])
    T(L, ["....mmm..", "...mmmmm.", "..ccMMMm.", ".c....m..", "......m.."], P, 4, 1)

def molotov(L, P, r):
    T(L, [".....wo.....", "....owwo....", ".....ww.....", ".....gg.....", "....gllg....", "...gllllg...", "...gllllg...",
          "...gllllg...", "...gllllg...", "...GllllG...", "....GGGG...."], P, 2, 2)

def c4(L, P, r):
    T(L, ["................", "..bbbbbbbbbbbb..", "..bBBbbbbbbBBb..", "..bbbbkkkkbbbb..", "..bbbbkrrkbbbb..",
          "..bbbbkkkkbbbb..", "..bBBbbbbbbBBb..", "..bbbbbbbbbbbb..", "....r....y......", "...r......y.....",
          "..r........y...."], P, 0, 2)

def dinamita(L, P, r):
    for dx in (3, 7, 11):
        T(L, ["..w.", "..k.", ".aa.", ".aa.", ".aa.", ".aa.", ".aa.", ".AA."], P, dx - 2, 3)
    for x in range(2, 14):
        L.set(x, 7, P['k'])

def mina(L, P, r):
    disco(L, 7.5, 9, 6.2, P['a'], lambda x, y: y >= 6)
    for x in range(2, 14):
        L.set(x, 12, P['A'])
    disco(L, 7.5, 7, 1.5, P['c'])

def dron(L, P, r):
    T(L, ["kk..........kk..", "kmk........kmk..", ".kmk......kmk...", "..kaaaaaaaak....", "...aaaaaaaa.....",
          "...aaccccaa.....", "...aacrrcaa.....", "...aaccccaa.....", "...aaaaaaaa.....", "..kaaaaaaaak....",
          ".kmk......kmk...", "kmk........kmk..", "kk..........kk.."], P, 1, 1)

# ----------------------------------------------------------------- magia
GLIFOS = [["c.c", ".c.", "c.c"], [".c.", "ccc", ".c."], ["cc.", ".c.", ".cc"], ["c..", "ccc", "..c"], [".c.", "c.c", ".c."], ["ccc", "c.c", "ccc"]]

def runa(L, P, r):
    T(L, ["...aaaaaa...", "..aAAAAAAa..", ".aAAAAAAAAa.", ".aAAAAAAAAa.", ".aAAAAAAAAa.", ".aAAAAAAAAa.", ".aAAAAAAAAa.",
          ".aAAAAAAAAa.", "..aAAAAAAa..", "...aaaaaa..."], {'a': mul(P['b'], 1.0), 'A': P['B']}, 2, 3)
    g = r.choice(GLIFOS)
    T(L, [''.join(ch * 2 for ch in f) for f in g for _ in (0, 1)], {'c': P['a']}, 5, 5)

def libro(L, P, r):
    T(L, ["...aaaaaaaaa....", "..aAaaaaaaaaw...", "..aAaaaaaaaaw...", "..aAaacccaaaw...", "..aAaacacaaaw...",
          "..aAaacccaaaw...", "..aAaaaaaaaaw...", "..aAaaaaaaaaw...", "..aAaaaaaaaaw...", "..aAaaaaaaaaw...",
          "..aAwwwwwwwww...", "...AAAAAAAAA...."], P, 1, 2)

def pergamino(L, P, r):
    T(L, ["..bbbbbbbbbb....", ".bwwwwwwwwwwb...", "..wkkkwkkkkw....", "..wwwwwwwwww....", "..wkkwkkkkww....",
          "..wwwwwwwwww....", "..wkkkkkwkkw....", "..wwwwwwwwww....", "..wkkkwkkk.w....", ".bwwwwwwwwwwb...",
          "..bbbbbbbbbb...."], {**P, 'w': mix(P['w'], hx('#e8d8b0'), 0.7), 'k': hx('#7a6a5a')}, 1, 2)
    L.set(11, 9, P['c'])

def varita(L, P, r):
    L.diag(-12, 6, 0, 0, lambda a, p, x, y: P['h'] if a % 3 else P['b'])
    L.diag(7, 11, -2, 2, P['a'], lambda a, p, x, y: abs(p) + abs(a - 9) <= 2)
    L.set(12, 2, P['e']); L.set(13, 4, P['e']); L.set(10, 1, P['e'])

def baculo(L, P, r):
    L.diag(-13, 3, 0, 0, lambda a, p, x, y: P['h'] if a % 4 else P['c'])
    L.diag(3, 5, -3, 3, P['c'], lambda a, p, x, y: abs(p) == 3 or a == 3)
    disco(L, 10.5, 4.5, 2.4, P['a'])
    L.set(10, 3, P['e']); L.set(11, 4, P['e'])

def amuleto(L, P, r):
    for (x, y) in [(5, 1), (4, 2), (4, 3), (5, 4), (10, 1), (11, 2), (11, 3), (10, 4), (6, 5), (9, 5)]:
        L.set(x, y, P['c'])
    T(L, ["...cccc...", "..caaaac..", ".caeaaaac.", ".caaaaaac.", ".caaaaaac.", "..caaaac..", "...cccc..."], P, 3, 6)

def orbe(L, P, r):
    disco(L, 7.5, 7.5, 5.6, P['a'])
    disco(L, 7.5, 7.5, 5.6, P['A'], lambda x, y: x + y > 17)
    disco(L, 5.5, 5.5, 1.6, P['e'])

def cristal(L, P, r):
    T(L, [".......e........", "......eaa.......", "......eaA.......", ".....eaaA.......", "..e..eaaA..e....", ".eaa.eaaA.eaa...",
          ".eaA.eaaAeaaA...", ".eaAeaaaAeaA....", "..eAeaaaAaA.....", "..BBBBBBBBBB....", ".BBBBBBBBBBBB..."], P, 1, 2)

def espejo(L, P, r):
    T(L, ["...cccc...", "..cggggc..", ".cgwgggGc.", ".cgggggGc.", ".cggggGGc.", ".cgggGGGc.", "..cGGGGc..", "...cccc...",
          "....hh....", "....hh....", "....HH...."], P, 3, 2)

# ----------------------------------------------------------------- pociones y consumibles
BOTELLAS = [
    ["......kk......", ".....wGGw.....", "......gg......", ".....gllg.....", "...gllllllg...", "..glellllllg..", "..glllllllLg..",
     "..glllllllLg..", "...gllllLLg...", "....GGGGGG...."],
    ["......kk......", ".....GwwG.....", "......gg......", "......gg......", ".....gllg.....", ".....glLg.....", "....glllLg....",
     "....glellg....", "....glllLg....", "....glllLg....", "....glllLg....", "....GGGGGG...."],
    ["....kkkkkk....", "....gwwwwg....", "...glllllLg...", "...glellllg...", "...gllllLLg...", "...glllllLg...", "...gllllLLg...",
     "...glllllLg...", "....GGGGGG...."],
]

def botella(L, P, r, v=None):
    v = r.randrange(3) if v is None else v
    T(L, BOTELLAS[v], {**P, 'k': P['H'], 'w': P['w']}, 1, 3 if v != 1 else 2)

def jeringa(L, P, r):
    L.diag(-12, -10, -1, 1, P['M'], lambda a, p, x, y: a == -12 or p == 0)
    L.diag(-9, 4, -1, 1, lambda a, p, x, y: P['l'] if p == 0 and a > -6 else P['g'])
    L.diag(5, 5, -1, 1, P['M'])
    L.diag(6, 10, 0, 0, P['m'])

def pastilla(L, P, r):
    T(L, ["....aaaa......", "...aeaaab.....", "..aeaaabbb....", "..aaaabbbb....", "...aabbbbb....", "....bbbbb....."], P, 1, 3)
    T(L, [".aaa.", "aeaaa", "aaaaa", ".aaa."], {**P, 'a': P['w'], 'e': P['w']}, 9, 9)

def botiquin(L, P, r):
    T(L, [".....kkkkk......", "....k.....k.....", "..wwwwwwwwwwww..", "..wwwwwrrwwwww..", "..wwwwwrrwwwww..",
          "..wwwrrrrrrwww..", "..wwwrrrrrrwww..", "..wwwwwrrwwwww..", "..wwwwwrrwwwww..", "..wwwwwwwwwwww..",
          "..GGGGGGGGGGGG.."], P, 0, 2)

def polvo(L, P, r):
    puntos = [(7, 6), (5, 8), (9, 8), (4, 10), (7, 9), (10, 10), (3, 12), (6, 11), (9, 12), (12, 12), (5, 13), (8, 13), (11, 13), (2, 13), (13, 13)]
    for (x, y) in puntos:
        L.set(x, y, P['a'])
    for (x, y) in [(6, 10), (8, 10), (7, 11), (4, 12), (10, 12), (6, 12), (8, 12), (7, 12), (5, 12), (9, 13), (7, 13), (6, 13), (4, 13), (10, 13), (3, 13), (12, 13)]:
        L.set(x, y, P['A'])
    L.set(7, 7, P['e']); L.set(6, 8, P['e'])

def bolsa(L, P, r):
    T(L, ["....c..c....", ".....cc.....", "....bbbb....", "...baaaab...", "..baaaaaab..", ".baaeaaaaab.", ".baaaaaaaAb.",
          ".baaaaaaAAb.", ".baaaaaAAAb.", "..bAAAAAAb..", "...bbbbbb..."], P, 2, 2)

def frasco(L, P, r):
    T(L, ["..cccccccc..", "..CCCCCCCC..", "..gggggggg..", ".gllllllllg.", ".glelllllLg.", ".gllllllLLg.", ".glllllllLg.",
          ".gllllllLLg.", ".glllllllLg.", ".GGGGGGGGGG."], P, 2, 3)

# ----------------------------------------------------------------- comida
def tazon(L, P, r, comida=True):
    T(L, [".kkkkkkkkkkkk.", "kbbbbbbbbbbbbk", ".kbbbbbbbbbbk.", "..kbbbbbbbbk..", "...kkkkkkkk..."],
      {**P, 'b': hx('#8a5a30'), 'k': hx('#5a3a20')}, 1, 9)
    if comida:
        for x in range(2, 14):
            for y in (7, 8, 9):
                if y == 7 and not (4 <= x <= 11):
                    continue
                L.set(x, y, P['a'] if (x * 3 + y) % 4 else P['A'])
        gar = r.choice([P['v'], P['r'], P['y'], P['w'], P['o']])
        for (x, y) in [(5, 7), (8, 6), (10, 8)][: 1 + r.randrange(3)]:
            L.set(x, y, gar)
        L.set(7, 7, P['e'])

def sopa(L, P, r):
    tazon(L, P, r, comida=False)
    for x in range(2, 14):
        L.set(x, 9, P['a'] if x % 3 else P['e'])
    for x in range(3, 13):
        L.set(x, 10, P['a'])
    for (x, y) in [(5, 9), (9, 9)]:
        L.set(x, y, P['b'])
    for (x, y) in [(5, 5), (6, 4), (9, 6), (10, 5)]:
        L.set(x, y, hx('#e8e8e8'))

def plato(L, P, r):
    T(L, ["....wwwwwwww....", "..wwGGGGGGGGww..", ".wGGGGGGGGGGGGw.", "..wwGGGGGGGGww..", "....wwwwwwww...."], P, 0, 10)
    disco(L, 7.5, 9.5, 3.8, P['a'], lambda x, y: y <= 11)
    disco(L, 6, 8.5, 1.4, P['e'])
    gar = r.choice([P['v'], P['r'], P['y'], P['w'], P['o']])
    for (x, y) in [(9, 8), (5, 10), (10, 10)][: 1 + r.randrange(3)]:
        L.set(x, y, gar)

def pan(L, P, r):
    T(L, ["....aaaaaaa.....", "..aaeeaeeaeaa...", ".aeaaeaaeaaeaa..", ".aaaaaaaaaaaaA..", ".aaaaaaaaaaaaA..", "..AAAAAAAAAAAA.."], P, 0, 6)

def taco(L, P, r):
    T(L, ["......vvrv......", "....vrbbbbrv....", "...cbbbbbbbbc...", "..ccbbbbbbbbcc..", ".caccccccccccac.", ".caaaaaaaaaaaac.",
          "..caaaaaaaaaac..", "...CCCCCCCCCC..."], {**P, 'a': hx('#e8c070'), 'c': hx('#c89850'), 'C': hx('#a07838')}, 0, 5)

def hamburguesa(L, P, r):
    T(L, ["....aaaaaaaa....", "..aaewaawaeaaa..", ".aaaaaaaaaaaaaa.", ".vvvvvvvvvvvvvv.", ".yyyyyyyyyyyyyy.", ".bbbbbbbbbbbbbb.",
          ".BBBBBBBBBBBBBB.", ".aaaaaaaaaaaaaa.", "..AAAAAAAAAAAA.."],
      {**P, 'a': hx('#d8903a'), 'A': hx('#a8682a'), 'b': P['a'], 'B': P['A']}, 0, 4)

def galleta(L, P, r):
    disco(L, 7.5, 8, 5.5, P['a'])
    for (x, y) in [(5, 6), (9, 5), (8, 9), (5, 10), (10, 10), (11, 7)]:
        L.set(x, y, P['b'])

def pastel(L, P, r):
    T(L, ["...........w....", "......wwwwwr....", "...wwwwwwwwww...", ".wwwwwwwwwwwwA..", ".aaaaaaaaaaaaA..", ".bbbbbbbbbbbbB..",
          ".aaaaaaaaaaaaA..", ".bbbbbbbbbbbbB..", "..BBBBBBBBBBBB.."], {**P, 'b': hx('#e8c890'), 'B': hx('#c0a070')}, 0, 4)

def helado(L, P, r):
    disco(L, 7.5, 5.5, 3.6, P['a'])
    L.set(6, 4, P['e']); L.set(9, 3, P['b'])
    T(L, ["..cCcCcCc..", "...CcCcC...", "...cCcCc...", "....CcC....", "....cCc....", ".....C.....", ".....c....."],
      {'c': hx('#d8a060'), 'C': hx('#b07a40')}, 2, 8)

def carne(L, P, r):
    T(L, ["......aaaa......", "....aaaaaaaa....", "...aaeaaaaaaA...", "..aaaaaaaaaaAA..", "..aaaaAaaaaaAw..", "..waaaaaaaaAAw..",
          "...wAAAaaAAAww..", "....wwwAAAwww...", ".......www......"], P, 0, 3)

def pescado(L, P, r):
    T(L, ["......aaaa......", "....aaaaaaaa..aa", "..aaakaaaaaaaaa.", ".aaaaaaeaaaaaaa.", "..aaaaaaaaaaAaa.", "....AAAAAAAA..AA",
          "......AAAA......"], P, 0, 5)

def fruta(L, P, r):
    disco(L, 7.5, 9, 5, P['a'])
    disco(L, 7.5, 9, 5, P['A'], lambda x, y: x + y > 19)
    L.set(5, 7, P['e']); L.set(6, 6, P['e'])
    L.set(8, 3, P['H']); L.set(8, 4, P['H']); L.set(9, 3, P['v']); L.set(10, 3, P['v']); L.set(10, 2, P['v'])

def bayas(L, P, r):
    for (cx, cy) in [(5, 9), (9, 8), (7, 11), (10, 12), (4, 12)]:
        disco(L, cx, cy, 1.8, P['a'])
        L.set(cx - 1, cy - 1, P['e'])
    linea(L, 7, 3, 7, 7, P['v']); L.set(8, 3, P['v']); L.set(9, 2, P['v'])

def semillas(L, P, r):
    for (x, y) in [(4, 6), (8, 5), (11, 7), (6, 9), (10, 10), (3, 11), (7, 12), (12, 12)]:
        T(L, [".a", "aA", "A."], P, x, y)

def rebanadas(L, P, r):
    for (cx, cy) in [(5, 6), (10, 9), (5, 12)]:
        disco(L, cx, cy, 2.8, P['A'])
        disco(L, cx, cy, 2.0, P['a'])
        L.set(cx, cy, P['e'])

def asado(L, P, r):
    carne(L, P, r)
    for y in range(16):
        for x in range(16):
            if L.get(x, y) and (x + y) % 4 == 0 and 4 <= y <= 9:
                L.set(x, y, hx('#3a2418'))

def frito(L, P, r):
    disco(L, 7.5, 9, 5, hx('#d8a040'))
    for y in range(16):
        for x in range(16):
            if L.get(x, y) and (x * 7 + y * 5) % 6 == 0:
                L.set(x, y, hx('#f0c060'))
    disco(L, 7.5, 9, 2, P['a'])

def hervido(L, P, r):
    T(L, ["..k..........k..", ".kmmmmmmmmmmmmk.", "..maaeaaaaaaam..", "..maaaaaaaAaam..", "..mmmmmmmmmmmm..", "..MMMMMMMMMMMM..",
          "..MMMMMMMMMMMM..", "...MMMMMMMMMM..."], P, 0, 6)
    for (x, y) in [(5, 4), (6, 3), (9, 4), (10, 3)]:
        L.set(x, y, hx('#e8e8e8'))

def molido(L, P, r):
    polvo(L, P, r)

def pure(L, P, r):
    tazon(L, P, r, comida=False)
    for x in range(3, 13):
        L.set(x, 8, P['a']); L.set(x, 9, P['a'])
    for x in range(5, 11):
        L.set(x, 7, P['a'])
    L.set(7, 6, P['e']); L.set(6, 7, P['e'])

def licuado(L, P, r):
    T(L, ["..........w.....", ".........w......", "...gggggwgg.....", "...glllwlllg....", "...gllllllLg....", "....glllllLg....",
          "....glelllg.....", "....gllllLg.....", ".....gllLg......", ".....GGGGG......"], P, 1, 3)

def picado(L, P, r):
    for (x, y) in [(3, 5), (8, 4), (11, 7), (5, 9), (9, 10), (3, 12), (7, 12), (11, 12)]:
        T(L, ["ae", "aA"], P, x, y)

def bebida_vaso(L, P, r):
    T(L, ["..gggggggggg..", "..geeeeeeeeg..", "..glllllllLg..", "..glllllllLg..", "...gllllllg...", "...gllllllg...",
          "...gllllllg...", "...glllllLg...", "....gGGGGg...."], P, 1, 4)
    if r.random() < 0.5:
        L.set(11, 3, P['v']); L.set(12, 2, P['v'])

def taza(L, P, r):
    T(L, ["..wwwwwwwwww....", "..wlllllllLw....", "..wllllllllwww..", "..wwwwwwwwww.w..", "..wwwwwwwwwwww..", "...wwwwwwww.....",
          ".GGGGGGGGGGGG..."], P, 0, 7)
    for (x, y) in [(5, 5), (6, 4), (8, 5), (9, 4)]:
        L.set(x, y, hx('#d8d8d8'))

def tarro(L, P, r):
    T(L, ["..wwwwwwwww.....", "..gwwwwwwwg.....", "..glllllllgg....", "..glelllllg.g...", "..glllllllg.g...", "..gllllllLg.g...",
          "..glllllllgg....", "..gllllllLg.....", "..GGGGGGGGG....."], P, 1, 4)

# ----------------------------------------------------------------- materiales
def lingote(L, P, r):
    T(L, ["......eeeeee....", "....eeaaaaaAA...", "..eeaaaaaaAAA...", ".AAaaaaaaAAA....", ".AAAAAaaAAA.....", "..AAAAAAA......."], P, 0, 6)

def pepita(L, P, r):
    for (x, y) in [(5, 6), (9, 8), (6, 10)]:
        T(L, [".e.", "eaA", ".A."], P, x, y)

def gema(L, P, r):
    T(L, ["....eeeeee....", "...eaaeaaaA...", "..eaaaeaaaAA..", ".AAAAAAAAAAAA.", "..AaaaaaaaaA..", "...AaaaaaaA...",
          "....AaaaaA....", ".....AaaA.....", "......AA......"], P, 1, 3)

def placa(L, P, r):
    T(L, ["..eeeeeeeeeeee..", "..eaaaaaaaaaaA..", "..eaMaaaaaaMaA..", "..eaaaaaaaaaaA..", "..eaaaaaaaaaaA..", "..eaaaaaaaaaaA..",
          "..eaMaaaaaaMaA..", "..eaaaaaaaaaaA..", "..AAAAAAAAAAAA.."], P, 0, 4)

def engrane(L, P, r):
    disco(L, 7.5, 7.5, 5.2, P['a'])
    for (x, y) in [(7, 1), (8, 1), (7, 14), (8, 14), (1, 7), (1, 8), (14, 7), (14, 8), (3, 3), (12, 3), (3, 12), (12, 12)]:
        L.set(x, y, P['a'])
    disco(L, 7.5, 7.5, 1.6, None) if False else [L.p[y].__setitem__(x, None) for y in range(16) for x in range(16) if math.hypot(x - 7.5, y - 7.5) <= 1.6]

def chip(L, P, r):
    T(L, ["..m.m.m.m.m.m...", ".kkkkkkkkkkkkk..", "mkaaaaaaaaaaakm.", ".kacccaaaacccak..", "mkacacaaaacacakm", ".kacccaaaacccak..",
          "mkaaaaaaaaaaakm.", ".kaaabbbbbaaak..", "mkaaaaaaaaaaakm.", ".kkkkkkkkkkkkk..", "..m.m.m.m.m.m..."], P, 0, 2)

def disco_modulo(L, P, r):
    disco(L, 7.5, 7.5, 6, hx('#2a2a2a'))
    disco(L, 7.5, 7.5, 3.2, P['a'])
    disco(L, 7.5, 7.5, 1, P['k'])
    L.set(4, 4, P['e'])

def bobina(L, P, r):
    T(L, ["..MMMMMMMMMMMM..", "...aaaaaaaaaa...", "...AAAAAAAAAA...", "...aaaaaaaaaa...", "...AAAAAAAAAA...", "...aaaaaaaaaa...",
          "...AAAAAAAAAA...", "...aaaaaaaaaa...", "..MMMMMMMMMMMM.."], P, 0, 3)

def tela(L, P, r):
    T(L, ["..aaaaaaaaaa....", ".aeaaaaaaaaaA...", ".aaaaaAaaaaaA...", "..aaaaaaaaaaaA..", "..aaaaaaAaaaaA..", "...aaaaaaaaaaA..",
          "...AAAAAAAAAAA..", "....AAAAAAAAA..."], P, 0, 4)

def varilla(L, P, r):
    L.diag(-12, 12, 0, 0, lambda a, p, x, y: P['e'] if a % 6 == 0 else P['a'])

# ----------------------------------------------------------------- objetos varios
def llave(L, P, r):
    disco(L, 4.5, 4.5, 3, P['a']); L.p[4][4] = None; L.p[5][5] = None; L.p[4][5] = None; L.p[5][4] = None
    L.diag(-3, 0, 0, 0, P['a']) if False else linea(L, 7, 7, 13, 13, P['a'])
    L.set(12, 13, P['a']); L.set(13, 11, P['a']); L.set(11, 12, P['a'])

def tarjeta(L, P, r):
    T(L, ["aaaaaaaaaaaaaa", "aeeeeeeeeeeeeA", "aakkkkkkkkkkaA", "aaaaaaaaaaaaaA", "acccaaaaaaaaaA", "acccaawwwwaaaA",
          "aaaaaaaaaaaaaA", "AAAAAAAAAAAAAA"], P, 1, 4)

def moneda(L, P, r):
    disco(L, 7.5, 7.5, 5.5, P['A'])
    disco(L, 7.5, 7.5, 4.5, P['a'])
    T(L, [".ee.", "e..e", "e..e", ".ee."], P, 6, 6)

def billete(L, P, r):
    T(L, ["aaaaaaaaaaaaaa", "aeeeeeeeeeeeea", "aeaaaccccaaaea", "aeaaccbbccaaea", "aeaaccbbccaaea", "aeaaaccccaaaea",
          "aeeeeeeeeeeeea", "aaaaaaaaaaaaaa"], {**P, 'a': hx('#4a9a4a'), 'e': hx('#8ad08a'), 'c': hx('#2a6a2a'), 'b': P['a']}, 1, 4)

def documento(L, P, r):
    T(L, ["..wwwwwwwww.....", "..wkkkkkkwww....", "..wwwwwwwwwww...", "..wkkkkkkkkkw...", "..wwwwwwwwwww...", "..wkkkkkkkkkw...",
          "..wwwwwwwwwww...", "..wkkkkkwwwww...", "..wwwwwwwwwww...", "..wwwwwwwcccw...", "..wwwwwwwcccw...", "..wwwwwwwwwww..."],
      {**P, 'k': hx('#8a8a9a')}, 0, 2)

def collar(L, P, r):
    for y in range(16):
        for x in range(16):
            d = math.hypot((x - 7.5) / 1.0, (y - 6.5) / 0.8)
            if 4.6 <= d <= 5.8:
                L.set(x, y, P['a'] if (x + y) % 4 else P['A'])
    T(L, [".ccc.", "cceec", "ccccc", ".ccc."], P, 6, 10)

def hueso(L, P, r):
    L.diag(-7, 7, 0, 0, hx('#efe6cf'))
    for (x, y) in [(3, 11), (4, 12), (2, 12), (3, 13), (12, 3), (11, 2), (13, 3), (12, 4)]:
        L.set(x, y, hx('#efe6cf'))

def caja(L, P, r):
    T(L, ["..cccccccccccc..", "..caaaaaaaaaac..", "..caaaaaaaaaac..", "..cccccmmccccc..", "..caaaaMMaaaac..", "..caaaaaaaaaac..",
          "..caaaaaaaaaac..", "..caaaaaaaaaac..", "..cccccccccccc.."], P, 0, 4)

def brujula(L, P, r):
    disco(L, 7.5, 7.5, 5.8, P['M'])
    disco(L, 7.5, 7.5, 4.8, P['w'])
    linea(L, 7, 8, 10, 4, P['r']); linea(L, 8, 7, 5, 11, P['a'])

def telescopio(L, P, r):
    L.diag(-10, 8, -1, 1, lambda a, p, x, y: P['c'] if a % 6 == 0 else (P['a'] if p >= 0 else P['A']), lambda a, p, x, y: abs(p) <= (1 if a > -2 else 0) or a > 4)
    L.diag(9, 10, -2, 2, P['g'])

def ficha(L, P, r):
    disco(L, 7.5, 7.5, 5.5, P['a'])
    for (x, y) in [(7, 2), (8, 2), (7, 13), (8, 13), (2, 7), (2, 8), (13, 7), (13, 8)]:
        L.set(x, y, P['w'])
    disco(L, 7.5, 7.5, 2.5, P['w'])
    disco(L, 7.5, 7.5, 1.5, P['a'])

def cartas(L, P, r):
    T(L, ["....wwwwwww...", "...wwwwwwwwk..", "..wwrwwwwwwk..", "..wwwwwwwwwk..", "..wwwwrrwwwk..", "..wwwrrrrwwk..", "..wwwwrrwwwk..",
          "..wwwwwwwwwk..", "..wwwwwwwrwk..", "..wwwwwwwwwk..", "...kkkkkkkkk.."], P, 1, 2)

def huevo(L, P, r):
    for y in range(16):
        for x in range(16):
            if ((x - 7.5) / 4.4) ** 2 + ((y - 8.5) / 5.6) ** 2 <= 1:
                L.set(x, y, P['a'] if (x * 3 + y * 5) % 7 else P['b'])
    L.set(6, 5, P['e'])

def estrella_calidad(L, P, r, n=1):
    for i in range(n):
        T(L, ["..y..", ".yyy.", "yyyyy", ".y.y."], {'y': hx('#f0d02a')}, 11 - i * 5 if n > 1 else 11, 0 if i % 2 == 0 else 0)

def elemento(L, P, r, simbolo='X'):
    T(L, ["aaaaaaaaaaaaaa", "aeeeeeeeeeeeeA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA",
          "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA", "aeaaaaaaaaaaaA",
          "aAAAAAAAAAAAAA"], P, 1, 1)
    from fuente import texto
    texto(L, simbolo, 8 - (4 * len(simbolo)) // 2, 5, P['k'] if lum(P['a']) > 110 else P['w'])

def fantasma_bloque(L, P, r):
    for y in range(2, 14):
        for x in range(2, 14):
            if (x + y) % 2 == 0 or x in (2, 13) or y in (2, 13):
                L.set(x, y, P['a'] if not (x in (2, 13) or y in (2, 13)) else P['e'])

def generico(L, P, r):
    v = r.randrange(4)
    [orbe, gema, cristal, bolsa][v](L, P, r)

def planta(L, P, r):
    linea(L, 7, 14, 7, 6, P['v'])
    for (x, y) in [(5, 10), (4, 9), (9, 11), (10, 10), (6, 12), (8, 8)]:
        L.set(x, y, mul(P['v'], 1.15))
    disco(L, 7.5, 4.5, 2.6, P['a'])
    L.set(7, 4, P['c']); L.set(8, 4, P['c'])
