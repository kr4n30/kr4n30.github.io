"""Une varias capturas del mismo encuadre a distintas horas en una sola imagen, en franjas diagonales.

Uso: python3 _src/cortes_horas.py salida.webp cielo_6.0.png:06:00 cielo_9.0.png:09:00 ...
Cada argumento es <imagen>[:<etiqueta>]. Las imágenes deben tener el mismo tamaño y encuadre.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SLANT = 0.18          # inclinación de los cortes (fracción del ancho total)
LINE = (245, 243, 255, 200)


def load_font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main(out, specs):
    shots = []
    for spec in specs:
        path, _, label = spec.partition(":")
        shots.append((Image.open(path).convert("RGB"), label or Path(path).stem))
    w, h = shots[0][0].size
    n = len(shots)
    slant = SLANT * w
    band = (w + slant) / n
    result = Image.new("RGB", (w, h))
    lines = []
    for i, (img, _) in enumerate(shots):
        img = img.resize((w, h))
        x0 = i * band - slant  # borde izquierdo de la franja abajo
        x1 = (i + 1) * band - slant
        poly = [(x0 + slant, 0), (x1 + slant, 0), (x1, h), (x0, h)]
        if i == 0:
            poly = [(-w, 0)] + poly[1:3] + [(-w, h)]
        if i == n - 1:
            poly = poly[:1] + [(2 * w, 0), (2 * w, h)] + poly[3:]
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        result.paste(img, (0, 0), mask)
        if i < n - 1:
            lines.append(((x1 + slant, 0), (x1, h)))

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for a, b in lines:
        draw.line([a, b], fill=LINE, width=max(2, w // 640))
    font = load_font(max(18, w // 48))
    for i, (_, label) in enumerate(shots):
        cx = (i + 0.5) * band - slant + slant * 0.12  # centro de la franja cerca de abajo
        cx = min(max(cx, w * 0.06), w * 0.94)
        tw = draw.textlength(label, font=font)
        y = h - font.size * 2.4
        pad = font.size * 0.45
        draw.rounded_rectangle([cx - tw / 2 - pad, y - pad, cx + tw / 2 + pad, y + font.size + pad],
                               radius=font.size, fill=(12, 11, 22, 190), outline=(167, 139, 250, 160))
        draw.text((cx - tw / 2, y), label, font=font, fill=(245, 243, 255, 255))
    result = Image.alpha_composite(result.convert("RGBA"), overlay).convert("RGB")
    result.save(out, quality=84)
    print("Guardada", out, result.size)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
