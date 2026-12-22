"""Texturas de caras para objetos que se ven como bloque (maquinas, materiales, comprimidos)."""
import random, math
from formas import linea
from px import Lienzo, hx, mul, mix
from formas import paleta, T, disco, lum

def _ruido(L, P, r, base='a', var=('A', 'e'), dens=0.18):
    for y in range(16):
        for x in range(16):
            L.set(x, y, P[base])
            if r.random() < dens:
                L.set(x, y, P[r.choice(var)])

def marco(L, P, c='A', bisel=True):
    for i in range(16):
        L.set(i, 0, P['e'] if bisel else P[c]); L.set(0, i, P['e'] if bisel else P[c])
        L.set(i, 15, P[c]); L.set(15, i, P[c])

def lado_maquina(P, r):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            L.set(x, y, P['M'] if x in (0, 15) or y in (0, 15) else P['m'])
    for y in range(2, 14):
        for x in range(2, 14):
            L.set(x, y, P['a'] if (x, y) not in ((2, 2), (13, 2), (2, 13), (13, 13)) else P['M'])
    for (x, y) in [(3, 3), (12, 3), (3, 12), (12, 12)]:
        L.set(x, y, P['m'])
    for x in range(4, 12):
        L.set(x, 7, P['A']); L.set(x, 8, P['e'] if x % 2 else P['A'])
    return L.imagen()

def arriba_maquina(P, r):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            L.set(x, y, P['M'] if x in (0, 15) or y in (0, 15) else P['m'])
    for y in range(3, 13):
        for x in range(3, 13):
            L.set(x, y, P['k'] if y % 2 == 0 else P['M'])
    disco(L, 7.5, 7.5, 2, P['a'])
    return L.imagen()

def frente_maquina(P, r):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            L.set(x, y, P['M'] if x in (0, 15) or y in (0, 15) else P['m'])
    v = r.randrange(8)
    brillo = P['c'] if r.random() < 0.5 else P['e']
    if v == 0:      # pantalla
        for y in range(3, 10):
            for x in range(3, 13):
                L.set(x, y, P['k'])
        for x in range(4, 12):
            L.set(x, 6 + (1 if x % 3 == 0 else 0) - (1 if x % 4 == 1 else 0), brillo)
        for x in (4, 7, 10):
            L.set(x, 12, P['a']); L.set(x + 1, 12, P['A'])
    elif v == 1:    # boca de horno
        for y in range(8, 14):
            for x in range(3, 13):
                L.set(x, y, P['k'])
        for x in range(4, 12):
            L.set(x, 12, P['o'] if x % 2 else P['y']); L.set(x, 11, P['o'] if x % 3 == 0 else P['k'])
        for x in range(3, 13):
            L.set(x, 3, P['a']); L.set(x, 5, P['a'])
    elif v == 2:    # rejilla + luces
        for y in range(3, 12, 2):
            for x in range(3, 13):
                L.set(x, y, P['k'])
        for x in (4, 7, 10):
            L.set(x, 13, brillo)
    elif v == 3:    # nucleo circular
        disco(L, 7.5, 7.5, 5, P['M'])
        disco(L, 7.5, 7.5, 3.6, P['a'])
        disco(L, 7.5, 7.5, 1.8, brillo)
    elif v == 4:    # compuerta
        for y in range(2, 14):
            for x in range(3, 13):
                L.set(x, y, P['a'] if x not in (7, 8) else P['A'])
        L.set(6, 8, P['c']); L.set(9, 8, P['c'])
    elif v == 5:    # ventilador
        disco(L, 7.5, 7.5, 5.2, P['k'])
        for i in range(4):
            ang = i * math.pi / 2 + 0.4
            for t in range(1, 5):
                L.set(int(7.5 + math.cos(ang) * t), int(7.5 + math.sin(ang) * t), P['a'])
        disco(L, 7.5, 7.5, 1, P['m'])
    elif v == 6:    # manometro + tuberias
        disco(L, 5.5, 5.5, 2.8, P['w']); linea(L, 5, 5, 7, 4, P['r'])
        for x in range(9, 14):
            L.set(x, 4, P['a']); L.set(x, 9, P['a'])
        for y in range(4, 10):
            L.set(12, y, P['A'])
        for x in range(3, 13):
            L.set(x, 12, brillo if x % 2 else P['M'])
    else:           # bobina brillante
        for y in range(3, 13):
            for x in range(5, 11):
                L.set(x, y, brillo if y % 2 else P['a'])
        for y in (2, 13):
            for x in range(4, 12):
                L.set(x, y, P['M'])
    # franja de color propia
    if r.random() < 0.6:
        for x in range(1, 15):
            L.set(x, 1, P['c'] if x % 2 else P['a'])
    return L.imagen()

def bloque_material(P, r, nivel=0):
    L = Lienzo()
    _ruido(L, P, r)
    marco(L, P)
    if nivel:
        for y in range(16):
            for x in range(16):
                if x in (2, 13) and 2 <= y <= 13 or y in (2, 13) and 2 <= x <= 13:
                    L.set(x, y, P['A'])
        for i in range(min(nivel, 6)):
            L.set(4 + i * 2 - (1 if nivel > 4 else 0), 11, P['c'])
    return L.imagen()

def bloque_fantasma(P, r):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15):
                L.set(x, y, P['e'])
            elif (x + y) % 2 == 0:
                L.set(x, y, P['a'] if r.random() > 0.15 else P['A'])
    return L.imagen()

def jaula(P, r):
    L = Lienzo()
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15) or x % 4 == 0 or y % 5 == 0:
                L.set(x, y, P['M'] if (x + y) % 3 else P['k'])
            elif 5 <= x <= 10 and 5 <= y <= 10:
                L.set(x, y, P['a'])
    return L.imagen()
