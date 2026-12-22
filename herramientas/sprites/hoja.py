"""Hoja de muestra: cada sprite a 8x con su nombre."""
import sys, os, re
from PIL import Image, ImageDraw, ImageFont

def hoja(sprites, nombres, salida, cols=6, esc=8, titulo=''):
    celda_w, celda_h = 16 * esc + 40, 16 * esc + 46
    filas = (len(sprites) + cols - 1) // cols
    W, H = cols * celda_w + 20, filas * celda_h + 60
    im = Image.new('RGBA', (W, H), (38, 40, 46, 255))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    d.text((14, 14), titulo, fill=(240, 240, 240), font=ft)
    for i, (k, spr) in enumerate(sprites.items()):
        cx, cy = 10 + (i % cols) * celda_w, 50 + (i // cols) * celda_h
        # fondo tipo ranura de inventario
        d.rectangle([cx + 16, cy, cx + 16 + 16 * esc + 7, cy + 16 * esc + 7], fill=(139, 139, 139, 255))
        d.rectangle([cx + 19, cy + 3, cx + 16 + 16 * esc + 4, cy + 16 * esc + 4], fill=(122, 122, 122, 255))
        big = spr.resize((16 * esc, 16 * esc), Image.NEAREST)
        im.alpha_composite(big, (cx + 20, cy + 4))
        n = re.sub(r'§.', '', nombres.get(k, k)).replace('✦', '').strip()
        if len(n) > 22:
            n = n[:21] + '…'
        d.text((cx + 16, cy + 16 * esc + 12), n, fill=(230, 230, 230), font=f)
    im.save(salida)
