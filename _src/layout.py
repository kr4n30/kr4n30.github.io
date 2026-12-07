"""Plantilla común de todas las páginas: cabecera, fondo de estrellas, pie y scripts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CORREO = "kr4n30@gmail.com"
GITHUB = "https://github.com/kr4n30"
UPDATED = "6 de diciembre de 2026"

ICONS = {
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.4 5.4 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65S8.93 17.38 9 18v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "external": '<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "play": '<path d="M5 3.5v17a.8.8 0 0 0 1.2.7l14.6-8.5a.8.8 0 0 0 0-1.4L6.2 2.8A.8.8 0 0 0 5 3.5Z" fill="currentColor" stroke="none"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "trash": '<path d="M3 6h18M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2m3 0-1 14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2L4 6"/><path d="M10 11v6M14 11v6"/>',
    "scale": '<path d="M12 3v18M5 21h14M3 7h18"/><path d="m6 7-3 7a3 3 0 0 0 6 0Zm12 0-3 7a3 3 0 0 0 6 0Z"/>',
    "spray": '<path d="M9 9h6v12a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1Z"/><path d="M10 9V6h4v3M11 6V4h2v2"/><path d="M16 4h1M18 2.5l1-.5M18 5.5l1 .5"/>',
}


def icon(name, size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg viewBox="0 0 24 24"{s} fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


NAV = [("/", "Inicio"), ("/vandalz/", "VANDALZ"), ("/contacto/", "Contacto")]
FOOT = [
    ("/vandalz/privacidad/", "Privacidad"),
    ("/vandalz/terminos/", "Términos"),
    ("/vandalz/normas/", "Normas"),
    ("/vandalz/eliminar-cuenta/", "Eliminar cuenta"),
    ("/aviso-legal/", "Aviso legal"),
    ("/contacto/", "Contacto"),
]


def render(path, title, description, main, *, section=None, robots="", og_image=None, preload_logo=False):
    """Escribe ROOT/<path>/index.html. `section` marca el enlace activo del menú."""
    active = section or path
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>' for href, label in NAV
    )
    foot = "".join(f'<a href="{href}">{label}</a>' for href, label in FOOT)
    og = f'\n<meta property="og:image" content="https://kr4n30.github.io{og_image}">' if og_image else ""
    extra = '\n<link rel="preload" href="/vandalz/img/logo.webp" as="image">' if preload_logo else ""
    html = f"""<!DOCTYPE html>
<html lang="es" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#0C0B16">{robots}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">{og}
<link rel="icon" href="/vandalz/img/icon.webp">
<link rel="preload" href="/assets/fonts/Inter-Bold.woff2" as="font" type="font/woff2" crossorigin>{extra}
<link rel="stylesheet" href="/assets/css/main.css">
<script type="module" src="/assets/js/main.js"></script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="bg" aria-hidden="true"><canvas data-starfield></canvas></div>

<header class="site-header"><div class="wrap">
  <a class="logo" href="/" aria-label="kR4N30, inicio"><span class="br">&lt;</span>kR4N<b>30</b><span class="br">/&gt;</span></a>
  <nav class="nav" id="nav" aria-label="Principal">{nav}</nav>
  <div class="header-icons">
    <a class="icon-btn hide-sm" href="{GITHUB}" aria-label="GitHub" rel="me noopener">{icon("github")}</a>
    <a class="icon-btn hide-sm" href="mailto:{CORREO}" aria-label="Email">{icon("mail")}</a>
    <button class="icon-btn menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menú">{icon("menu")}</button>
  </div>
</div></header>

<main id="contenido">
{main}
</main>

<footer class="site-footer"><div class="wrap">
  <span>© 2026 kR4N30 · Hecho en España</span>
  <nav aria-label="Legal">{foot}</nav>
</div></footer>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def doc_page(path, title, kicker, icon_name, body, *, subtitle=None, robots="", section="/vandalz/"):
    main = f"""<div class="wrap narrow">
  <article class="glass doc reveal">
    <div class="head">{icon(icon_name)}<div><h1>{title}</h1><p>{subtitle or kicker}</p></div></div>
{body}
  </article>
</div>"""
    render(path, f"{title} · {kicker}", f"{title} de {kicker}.", main, section=section, robots=robots)
