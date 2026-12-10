"""Genera `assets/icons/fa-pro.svg` con solo los iconos que usa la web.

Descarga los sprites de Font Awesome Pro del repositorio fa-pro, extrae los
`<symbol>` necesarios y los deja en local. Así la web no carga la hoja de
estilos completa (650 KB), ni el JS (13 MB), ni fuentes de iconos: solo un SVG
de unos pocos KB que se cachea con la página.

Uso, desde la raíz del repositorio:

    python3 _src/icons.py                  # regenera el sprite (usa la caché)
    python3 _src/icons.py --refresh        # vuelve a descargar los sprites
    python3 _src/icons.py --check          # valida las referencias de las páginas
    python3 _src/icons.py --search train   # busca nombres de iconos disponibles

Los sprites descargados se guardan en `_src/.cache/` (ignorada por git).
"""

import argparse
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(__file__).resolve().parent / ".cache"
OUT = ROOT / "assets/icons/fa-pro.svg"

# Iconos que usa la web: estilo -> nombres tal y como aparecen en el sprite.
ICONS = {
    "solid": (
        "train", "spray-can", "cloud-sun", "palette", "marker", "arrows-rotate", "rotate",
        "arrow-right", "circle-check", "clock", "trophy", "shield-halved", "file-lines",
        "lightbulb", "camera", "map-location-dot", "wand-magic-sparkles",
        "code", "mobile-screen-button", "terminal", "cube",
    ),
    "regular": ("envelope",),
    "brands": ("github", "instagram"),
}

SOURCES = (
    "https://raw.githubusercontent.com/amplifiedhq/fa-pro/main/sprites/{style}.svg",
    "https://amplifiedhq.github.io/fa-pro/sprites/{style}.svg",
)

HEADER = """<?xml version="1.0" encoding="UTF-8"?>
<!--
  Font Awesome Pro 6.4.2 — subconjunto de iconos usado por kr4n30.github.io.
  Copyright Fonticons, Inc. Licencia: https://fontawesome.com/license
  No redistribuir este archivo fuera del sitio. Ver LICENSE.txt.
  Generado con: python3 _src/icons.py
-->"""

SYMBOL_RE = re.compile(
    r'<symbol[^>]*id="([^"]+)"[^>]*viewBox="([^"]+)"[^>]*>(.*?)</symbol>', re.S
)
REFERENCE_RE = re.compile(r"fa-pro\.svg#([a-z0-9-]+)")


def download(style, refresh=False):
    """Devuelve el sprite del estilo indicado, de caché o de la red."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cached = CACHE / f"{style}.svg"
    if cached.exists() and not refresh:
        return cached.read_text(encoding="utf-8")

    problems = []
    for template in SOURCES:
        url = template.format(style=style)
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "krn30-icons/1.0"})
            with urllib.request.urlopen(request, timeout=30) as response:
                text = response.read().decode("utf-8")
            cached.write_text(text, encoding="utf-8")
            return text
        except Exception as error:  # red caída, 404, timeout…
            problems.append(f"  {url}: {error}")

    if cached.exists():
        print(f"aviso: no se pudo descargar «{style}», uso la caché local", file=sys.stderr)
        return cached.read_text(encoding="utf-8")

    sys.exit("No se pudo descargar el sprite «%s»:\n%s" % (style, "\n".join(problems)))


def symbols(style, refresh=False):
    text = download(style, refresh)
    found = {}
    for match in SYMBOL_RE.finditer(text):
        found[match.group(1)] = (match.group(2), match.group(3))
    return found


def build(refresh=False):
    parts = [HEADER, '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true">']
    written = []
    missing = []

    for style, names in ICONS.items():
        available = symbols(style, refresh)
        for name in names:
            if name not in available:
                missing.append(f"{style}/{name}")
                continue
            view_box, inner = available[name]
            # Sin fill/stroke: el color lo pone el CSS con currentColor.
            inner = re.sub(r'\s(?:class|style|fill|stroke)="[^"]*"', "", inner)
            parts.append(f'  <symbol id="{name}" viewBox="{view_box}">{inner.strip()}</symbol>')
            written.append(name)

    if missing:
        sys.exit(
            "Iconos no encontrados en el repositorio: "
            + ", ".join(missing)
            + "\nBusca el nombre correcto con: python3 _src/icons.py --search <texto>"
        )

    parts.append("</svg>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(written)} iconos, {OUT.stat().st_size} bytes")
    print("  " + ", ".join(written))


def sprite_ids():
    if not OUT.exists():
        sys.exit(f"Falta {OUT.relative_to(ROOT)}: ejecuta antes python3 _src/icons.py")
    return {match.group(1) for match in SYMBOL_RE.finditer(OUT.read_text(encoding="utf-8"))}


def check():
    ids = sprite_ids()
    used = set()
    missing = {}
    for page in ROOT.rglob("*.html"):
        if ".git" in page.parts or "_src" in page.parts:
            continue
        found = set(REFERENCE_RE.findall(page.read_text(encoding="utf-8")))
        used |= found
        unknown = found - ids
        if unknown:
            missing[page.relative_to(ROOT)] = unknown

    for page, unknown in missing.items():
        print(f"✗ {page}: {', '.join(sorted(unknown))}")
    unused = ids - used
    if unused:
        print("aviso: en el sprite pero sin usar:", ", ".join(sorted(unused)))
    if missing:
        sys.exit("Hay referencias a iconos que no están en el sprite.")
    print(f"✓ {len(used)} iconos referenciados y presentes en {OUT.relative_to(ROOT)}")


def search(term):
    term = term.lower()
    for style in ("solid", "regular", "brands"):
        try:
            available = symbols(style)
        except SystemExit:
            continue
        hits = sorted(name for name in available if term in name)
        if hits:
            print(f"{style}: " + ", ".join(hits))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="vuelve a descargar los sprites")
    parser.add_argument("--check", action="store_true", help="valida las referencias del HTML")
    parser.add_argument("--search", metavar="TEXTO", help="busca nombres de iconos")
    args = parser.parse_args()

    if args.search:
        search(args.search)
    elif args.check:
        check()
    else:
        build(args.refresh)


if __name__ == "__main__":
    main()
