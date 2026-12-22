"""Mini-libreria de pixel art 16x16 para las texturas del servidor."""
from PIL import Image

T = None  # transparente


def hx(h):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def mul(c, f):
    return (max(0, min(255, int(c[0] * f))), max(0, min(255, int(c[1] * f))),
            max(0, min(255, int(c[2] * f))), 255)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3)) + (255,)


class Lienzo:
    def __init__(self, n=16):
        self.n = n
        self.p = [[T] * n for _ in range(n)]

    def get(self, x, y):
        if 0 <= x < self.n and 0 <= y < self.n:
            return self.p[y][x]
        return T

    def set(self, x, y, c):
        if 0 <= x < self.n and 0 <= y < self.n:
            self.p[y][x] = hx(c) if isinstance(c, str) else c

    # ---- coordenadas diagonales: a = a lo largo (abajo-izq -> arriba-der), p = de lado
    def diag(self, a0, a1, p0, p1, c, cond=None):
        for y in range(self.n):
            for x in range(self.n):
                a, p = x - y, x + y - 15
                if a0 <= a <= a1 and p0 <= p <= p1 and (cond is None or cond(a, p, x, y)):
                    self.set(x, y, c(a, p, x, y) if callable(c) else c)

    def ascii(self, filas, pal):
        for y, f in enumerate(filas):
            for x, ch in enumerate(f):
                if ch in pal and pal[ch] is not None:
                    self.set(x, y, pal[ch])

    def mascara(self):
        return [[self.p[y][x] is not None for x in range(self.n)] for y in range(self.n)]

    def rellenar(self, mask_fn, c):
        for y in range(self.n):
            for x in range(self.n):
                if self.p[y][x] is not None and mask_fn(x, y):
                    self.set(x, y, c(x, y) if callable(c) else c)

    def sombrear(self, luz=1.22, sombra=0.72):
        """Luz arriba-izquierda, sombra abajo-derecha (estilo Minecraft)."""
        o = [fila[:] for fila in self.p]
        for y in range(self.n):
            for x in range(self.n):
                c = o[y][x]
                if c is None:
                    continue
                arriba = (o[y - 1][x] if y > 0 else None) is None or (o[y][x - 1] if x > 0 else None) is None
                abajo = (o[y + 1][x] if y < self.n - 1 else None) is None or (o[y][x + 1] if x < self.n - 1 else None) is None
                if arriba and not abajo:
                    self.p[y][x] = mul(c, luz)
                elif abajo and not arriba:
                    self.p[y][x] = mul(c, sombra)

    def contorno(self, f=0.38, diagonal=False):
        """Borde oscuro del color vecino, como los objetos vanilla."""
        o = [fila[:] for fila in self.p]
        vec = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        if diagonal:
            vec += [(1, 1), (-1, -1), (1, -1), (-1, 1)]
        for y in range(self.n):
            for x in range(self.n):
                if o[y][x] is not None:
                    continue
                for dx, dy in vec:
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < self.n and 0 <= yy < self.n and o[yy][xx] is not None:
                        self.p[y][x] = mul(o[yy][xx], f)
                        break

    def imagen(self):
        im = Image.new('RGBA', (self.n, self.n), (0, 0, 0, 0))
        for y in range(self.n):
            for x in range(self.n):
                if self.p[y][x] is not None:
                    im.putpixel((x, y), self.p[y][x])
        return im
