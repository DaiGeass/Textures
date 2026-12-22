import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import Lienzo, hx, mul, mix

OUT = os.path.join(os.path.dirname(__file__), 'out', 'legendarias')
os.makedirs(OUT, exist_ok=True)
S = {}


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


def fin(L, ids, sombra=True, borde=True):
    if sombra:
        L.sombrear()
    if borde:
        L.contorno()
    for i in ids if isinstance(ids, (list, tuple)) else [ids]:
        S[i] = L.imagen()


def mango(L, c1, c2, a0=-12, a1=-6, pomo=None):
    L.diag(a0, a1, 0, 0, lambda a, p, x, y: c1 if a % 4 in (1, 2) else c2)
    if pomo:
        L.diag(a0 - 1, a0, -1, 1, pomo)


# ---------------- espadas y armas largas ----------------
def macuahuitl():
    L = Lienzo()
    mango(L, '#5a3a1e', '#3e2612', pomo='#2fb5a5')
    L.diag(-6, -5, -1, 1, '#a02020')                     # banda roja
    L.diag(-4, 11, -2, 2, lambda a, p, x, y: '#8a5a2b' if abs(p) != 0 else '#a8743f', lambda a, p, x, y: abs(p) <= (1 if a in (-4, 11) else 2))
    L.diag(-2, 10, -3, 3, '#1d1230', lambda a, p, x, y: abs(p) == 3 and a % 2 == 0)   # filos de obsidiana
    L.diag(-2, 10, -3, 3, '#7b57b8', lambda a, p, x, y: abs(p) == 3 and a % 4 == 0)
    L.diag(12, 12, 0, 0, '#8a5a2b')
    L.diag(1, 9, 0, 0, '#2fb5a5', lambda a, p, x, y: a in (1, 5, 9))  # incrustaciones turquesa
    fin(L, 'ARS_MACUAHUITL')


def tepoztopilli():
    L = Lienzo()
    L.diag(-13, 3, 0, 0, lambda a, p, x, y: '#a02020' if a in (-9, -3) else '#7a5230')
    L.diag(4, 13, -2, 2, lambda a, p, x, y: '#8a5a2b', lambda a, p, x, y: abs(p) <= (1 if a in (4, 13) else 2 if a < 12 else 1))
    L.diag(4, 13, -3, 3, '#1d1230', lambda a, p, x, y: abs(p) == 3 and 5 <= a <= 11 or (abs(p) == 2 and a in (4, 12, 13)))
    L.diag(4, 13, -3, 3, '#6b47a8', lambda a, p, x, y: abs(p) == 3 and a % 3 == 0 and 5 <= a <= 11)
    L.diag(2, 3, -1, 1, '#2fb5a5')
    fin(L, 'ARS_TEPOZTOPILLI')


def atlatl():
    L = Lienzo()
    L.diag(-12, 9, 0, 0, lambda a, p, x, y: '#9c6b3c' if a % 6 else '#2fb5a5')   # lanzadera
    L.diag(-11, -9, -2, 2, '#e8e0c8', lambda a, p, x, y: abs(p) == 2)            # anillas de concha
    L.diag(9, 10, -1, 1, '#5a3a1e')                                               # gancho
    L.diag(-12, 9, -1, 1, '#7a5230', lambda a, p, x, y: abs(p) == 1 and -6 <= a <= 7)   # cuerpo ancho tallado
    L.diag(-6, 7, 0, 0, lambda a, p, x, y: '#c9a46a' if a % 4 else '#a02020')
    L.diag(10, 12, -1, 1, '#2a180d', lambda a, p, x, y: p <= 0 and a - 10 <= 1 + p)    # gancho
    for (x, y, c) in [(10, 1, '#2e9e4f'), (11, 1, '#d43c2c'), (12, 0, '#2e9e4f')]:
        L.set(x, y, c)
    fin(L, 'ARS_ATLATL')


def machete():
    L = Lienzo()
    mango(L, '#6b4423', '#4a2c17', a0=-12, a1=-5)
    L.diag(-11, -7, 0, 0, '#d8d8d8', lambda a, p, x, y: a in (-11, -7))           # remaches
    L.diag(-4, 11, -1, 2, lambda a, p, x, y: '#dcdcdc' if p == 2 else '#a9a9a9',
           lambda a, p, x, y: (p <= 1) or a >= 2)
    L.diag(11, 12, -1, 2, '#a9a9a9', lambda a, p, x, y: p >= 0 and p - (a - 11) <= 2 and not (a == 12 and p > 1))
    L.diag(-4, -4, -2, 3, '#555555')
    # moño tricolor colgando del mango
    for (x, y, c) in [(2, 11, '#2e8b3a'), (1, 12, '#2e8b3a'), (3, 12, '#f2f2f2'), (2, 13, '#f2f2f2'), (4, 13, '#c62828'), (3, 14, '#c62828')]:
        L.set(x, y, c)
    fin(L, 'ARS_MACHETE_REVOLUCION')


def charro():
    L = Lienzo()
    mango(L, '#1a1a1a', '#2b2b2b', pomo='#c9a227')
    L.diag(-11, -7, 0, 0, '#cfcfcf', lambda a, p, x, y: a in (-11, -9, -7))
    L.diag(-6, -5, -3, 3, lambda a, p, x, y: '#e0b83a' if abs(p) < 3 else '#a07c18')
    L.diag(-4, 11, -1, 1, lambda a, p, x, y: '#cfd6dc' if p == 1 else ('#151515' if p == 0 else '#262626'))
    L.diag(12, 13, 0, 0, '#cfd6dc')
    L.diag(3, 3, 0, 0, '#8b0000')
    fin(L, 'ARS_ESPADA_CHARRO')


def colmillo():
    L = Lienzo()
    mango(L, '#3f5a2a', '#2c4020', pomo='#7a1010')
    L.diag(-10, -7, -1, 1, '#556b2f', lambda a, p, x, y: abs(p) == 1 and a % 2 == 0)  # púas
    L.diag(-5, 11, -1, 2, lambda a, p, x, y: '#efe6cf' if a < 7 else mix(hx('#efe6cf'), hx('#9e1b1b'), (a - 6) / 6),
           lambda a, p, x, y: p <= 1 + (1 if 0 <= a <= 6 else 0) and p >= -1 + (1 if a > 7 else 0))
    L.diag(12, 13, 0, 1, '#9e1b1b', lambda a, p, x, y: a + p <= 13)
    L.diag(-6, -6, -2, 2, '#4a4a4a')
    fin(L, 'ARS_COLMILLO_CHUPACABRAS')


def laser():
    L = Lienzo()
    L.diag(-13, -6, -1, 1, lambda a, p, x, y: '#8c8c8c' if p == 0 else '#5e5e5e', lambda a, p, x, y: abs(p) <= (1 if a > -12 else 0))
    L.diag(-9, -9, -1, -1, '#ff3030')
    L.diag(-6, -5, -2, 2, '#bdbdbd')
    L.diag(-4, 13, -1, 1, lambda a, p, x, y: '#e9ffe9' if p == 0 else '#59ff73')
    fin(L, 'ARS_ESPADA_LASER', sombra=False, borde=False)
    L.contorno(f=0.55)          # brillo verde alrededor
    for y in range(16):
        for x in range(16):
            a, p = x - y, x + y - 15
            if L.get(x, y) and -4 <= a <= 13 and abs(p) == 2:
                L.set(x, y, '#1f7a2e')
    S['ARS_ESPADA_LASER'] = L.imagen()


# ---------------- hacha, martillo, guadaña ----------------
def martillo():
    L = Lienzo()
    mango(L, '#4a3424', '#5c4130', a0=-12, a1=3, pomo='#6d6d6d')
    L.diag(4, 10, -5, 5, lambda a, p, x, y: '#7d7d7d' if (a + p) % 4 else '#6a6a6a')
    L.diag(6, 8, -3, 3, '#3fd0ff', lambda a, p, x, y: (a, p) in ((7, 0), (6, -1), (8, 1), (7, -2), (7, 2)))  # runa
    L.diag(4, 10, -5, 5, '#9a9a9a', lambda a, p, x, y: a == 10)
    fin(L, 'ARS_MARTILLO_COLOSO')


def cucuy():
    L = Lienzo()
    filas = [
        "................",
        ".....eee........",
        "....ePPPk.......",
        "...ePPPPPk..h...",
        "...ePPRPPPkh....",
        "...ePPPPPkh.....",
        "....ePPPkh......",
        ".....eekh.......",
        ".......h........",
        "......h.........",
        ".....H..........",
        "....h...........",
        "...h............",
        "..H.............",
        ".s..............",
        "................",
    ]
    L.ascii(filas, {'e': '#8a5aaa', 'P': '#4b2463', 'k': '#24112f', 'R': '#ff2a2a', 'h': '#2b2b2b', 'H': '#7a1010', 's': '#3b1f4d'})
    fin(L, 'ARS_HACHA_CUCUY')


def guadana():
    L = Lienzo()
    mango(L, '#3a2a20', '#efe6cf', a0=-13, a1=7)      # mango con huesos
    filas = [
        "................",
        "....HHHH........",
        "..HHhhhhHH......",
        ".HhhhhhhhhHH....",
        "Hhh..HHHhhhhHB..",
        "hH.......HHhhBB.",
        "...........HHB..",
    ]
    pal = {'H': '#c9c2b0', 'h': '#e9e4d6', 'B': '#f0a020'}
    for y, f in enumerate(filas):
        for x, ch in enumerate(f):
            if ch in pal:
                L.set(x, y, pal[ch])
    L.set(13, 4, '#ff9f1a')     # cempasúchil
    fin(L, 'ARS_GUADANA_MICTLAN')


# ---------------- arcos, ballesta, tridente, escudo ----------------
def arco(cm, cc, flores, ident, estado=0):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 1, y - 14)
            if 11.6 <= d < 13.1 and x >= 1 and y <= 14 and not (x == 1 and y == 14):
                L.set(x, y, cm)
    from formas import cuerda_arco
    cuerda_arco(L, hx(cc), estado)
    for (x, y) in flores:
        L.set(x, y, '#ff7bc8')
        L.set(x + 1, y, '#fff0f8')
    fin(L, ident)


def ballesta(estado=4, ident='ARS_BALLESTA_BARBANEGRA'):
    L = Lienzo()
    linea(L, 1, 14, 10, 5, '#3b2414')                  # culata
    L.set(1, 14, '#2a180d'); L.set(2, 14, '#2a180d'); L.set(1, 13, '#2a180d')
    linea(L, 3, 2, 9, 6, '#7a7a7a'); linea(L, 9, 6, 13, 12, '#7a7a7a')     # arco de hierro
    L.set(9, 5, '#a01c1c'); L.set(10, 6, '#a01c1c')
    from formas import cuerda_ballesta
    cuerda_ballesta(L, hx('#d9d9d9'), estado)
    L.set(3, 11, '#f2f2f2'); L.set(4, 11, '#f2f2f2'); L.set(3, 12, '#f2f2f2'); L.set(4, 12, '#111111')  # calavera
    fin(L, ident, sombra=False)


def tridente():
    L = Lienzo()
    L.diag(-13, 5, 0, 0, lambda a, p, x, y: '#2e6f6a' if a % 4 else '#7fe0d0')
    L.diag(5, 6, -3, 3, '#4fb3a6')
    L.diag(7, 11, -3, 3, '#7fe0d0', lambda a, p, x, y: abs(p) in (0, 3) or (abs(p) == 2 and a == 7))
    L.diag(12, 13, 0, 0, '#c8fff6')
    L.diag(11, 11, -3, 3, '#c8fff6', lambda a, p, x, y: abs(p) == 3)
    for (x, y) in [(5, 9), (7, 7), (4, 11)]:
        L.set(x, y, '#d8d0b8')      # percebes
    fin(L, 'ARS_TRIDENTE_AHOGADO')


def chimalli():
    L = Lienzo()
    cx, cy = 7.5, 6.5
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d < 6.6:
                c = '#c9a227' if d < 1.6 else '#2fb5a5' if d < 3.2 else '#a02020' if d < 4.8 else '#f2e6c8'
                if 4.8 <= d < 6.6 and (x + y) % 3 == 0:
                    c = '#2e2e2e'
                L.set(x, y, c)
    for i, x in enumerate([3, 5, 7, 8, 10, 12]):
        for y in range(12, 15 - (i % 2)):
            L.set(x, y, '#2e9e4f' if y < 14 else '#1f6b35')
    fin(L, 'ARS_CHIMALLI')


# ---------------- armaduras jaguar / águila ----------------
CASCO = ["................", "................", "....XXXXXXXX....", "...XXXXXXXXXX...", "..XXXXXXXXXXXX..",
         "..XXXXXXXXXXXX..", "..XXX......XXX..", "..XXX......XXX..", "..XX........XX..", "................"]
PETO = ["................", "..XXX......XXX..", ".XXXXX....XXXXX.", ".XXXXXXXXXXXXXX.", ".XXXXXXXXXXXXXX.",
        "..XXXXXXXXXXXX..", "...XXXXXXXXXX...", "...XXXXXXXXXX...", "...XXXXXXXXXX...", "...XXXXXXXXXX...",
        "...XXXXXXXXXX...", "...XXXXXXXXXX...", "....XXXXXXXX....", "................"]
GREBAS = ["................", "....XXXXXXXX....", "....XXXXXXXX....", "....XXXXXXXX....", "....XXX..XXX....",
          "....XXX..XXX....", "....XXX..XXX....", "....XXX..XXX....", "....XXX..XXX....", "....XXX..XXX....",
          "....XXX..XXX....", "....XXX..XXX....", "................"]
BOTAS = ["................", "................", "................", "................", "................",
         "...XXX....XXX...", "...XXX....XXX...", "...XXX....XXX...", "...XXX....XXX...", "..XXXX....XXXX..",
         ".XXXXX....XXXXX.", ".XXXXX....XXXXX.", "................"]


def armadura(forma, base, patron, extra=None, ident=None):
    L = Lienzo()
    L.ascii(forma, {'X': base})
    L.rellenar(lambda x, y: True, lambda x, y: patron(x, y) or L.get(x, y))
    if extra:
        extra(L)
    fin(L, ident)


def jaguar(x, y):
    h = (x * 7 + y * 13) % 11
    if h in (0, 5):
        return '#2a1a0a'
    if h == 1:
        return '#b5651d'
    return None


def aguila(x, y):
    if y % 3 == 0:
        return '#8b5a2b'
    if (x + y) % 5 == 0:
        return '#d9d0c0'
    return None


def trim_azteca(L, fila):
    for x in range(16):
        if L.get(x, fila):
            L.set(x, fila, '#2fb5a5' if x % 2 else '#c9a227')


def todo_armaduras():
    J, A = '#e39a2d', '#f4f1ea'

    def casco_j(L):
        for (x, y) in [(4, 1), (11, 1)]:
            L.set(x, y, J); L.set(x, y + 1, '#2a1a0a')        # orejas
        for x in (5, 7, 8, 10):
            L.set(x, 6, '#f7f7f7')                              # colmillos
        trim_azteca(L, 5)

    def casco_a(L):
        L.set(7, 6, '#f0c020'); L.set(8, 6, '#f0c020'); L.set(7, 7, '#d09010'); L.set(8, 7, '#e0a818')  # pico
        for x in range(4, 12, 2):
            L.set(x, 1, '#8b5a2b')                               # plumas
        trim_azteca(L, 5)

    armadura(CASCO, J, jaguar, casco_j, 'ARS_JAGUAR_CASCO')
    armadura(CASCO, A, aguila, casco_a, 'ARS_AGUILA_CASCO')
    armadura(PETO, J, jaguar, lambda L: trim_azteca(L, 5), 'ARS_JAGUAR_PETO')
    armadura(PETO, A, aguila, lambda L: (trim_azteca(L, 5), L.set(7, 8, '#c9a227'), L.set(8, 8, '#c9a227')), 'ARS_AGUILA_PETO')
    armadura(GREBAS, J, jaguar, lambda L: trim_azteca(L, 3), 'ARS_JAGUAR_GREBAS')
    armadura(GREBAS, A, aguila, lambda L: trim_azteca(L, 3), 'ARS_AGUILA_GREBAS')
    armadura(BOTAS, J, jaguar, lambda L: trim_azteca(L, 9), 'ARS_JAGUAR_BOTAS')
    armadura(BOTAS, A, aguila, lambda L: trim_azteca(L, 9), 'ARS_AGUILA_BOTAS')


def todas():
    macuahuitl(); tepoztopilli(); atlatl(); chimalli(); machete(); charro(); guadana(); martillo()
    arco('#2f4f2f', '#ff9ad5', [(9, 2), (13, 7), (6, 1)], 'ARS_ARCO_XTABAY')
    ballesta(); tridente(); colmillo(); laser(); cucuy(); todo_armaduras()
    return S


if __name__ == '__main__':
    todas()
    for k, im in S.items():
        im.save(os.path.join(OUT, k.lower() + '.png'))
    print(len(S), 'sprites')
