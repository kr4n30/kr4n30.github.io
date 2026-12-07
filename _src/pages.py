"""Portada, página de VANDALZ, privacidad vigente, contacto y 404."""
import re
from pathlib import Path

from layout import CORREO, GITHUB, ROOT, UPDATED, doc_page, icon, render

PARTIALS = Path(__file__).resolve().parent / "partials"


def stagger(html, cls):
    """Añade .reveal con un retardo creciente a cada elemento con la clase `cls`."""
    n = 0

    def add(m):
        nonlocal n
        n += 1
        return f'{m.group(1)}{cls} reveal" style="--delay:{(n - 1) % 4 * 0.08:.2f}s"'
    return re.sub(rf'(class="[^"]*?){cls}"', add, html)


LEGAL_LINKS = f"""<div class="links">
  <a class="glass link-card reveal" href="/vandalz/privacidad/">{icon("shield")}<h3>Privacidad</h3><p>Qué datos usa el juego y tus derechos.</p></a>
  <a class="glass link-card reveal" style="--delay:.08s" href="/vandalz/terminos/">{icon("scale")}<h3>Términos</h3><p>Las reglas para usar VANDALZ.</p></a>
  <a class="glass link-card reveal" style="--delay:.16s" href="/vandalz/normas/">{icon("users")}<h3>Normas de la comunidad</h3><p>Qué se puede publicar y cómo denunciar.</p></a>
  <a class="glass link-card reveal" style="--delay:.24s" href="/vandalz/eliminar-cuenta/">{icon("trash")}<h3>Eliminar cuenta</h3><p>Borra tu cuenta y tus datos.</p></a>
</div>"""

GALLERY = [
    ("se-alquila", "big", 1200, 675, "Barrio con vida", "Toldos, aires acondicionados, persianas y carteles de «Se alquila» en los bajos."),
    ("goteos", "tall", 475, 750, "Goteos", "Si cargas pintura, gotea y baja por la chapa."),
    ("skinny", "tall", 400, 700, "Skinny", "Líneas finas y nítidas."),
    ("noche", "wide", 1200, 675, "De noche", "Las ventanas se encienden según la hora real."),
    ("oro", "", 485, 750, "Oro cromado", "Con overspray."),
    ("calle", "", 1200, 675, "Calle cerrada", "Una calle entera alrededor de la valla."),
]


def gallery():
    items = []
    for i, (name, size, w, h, title, text) in enumerate(GALLERY):
        src = f"/vandalz/img/detalles/{name}.webp"
        items.append(
            f'<a class="shot {size} reveal" style="--delay:{i % 4 * 0.08:.2f}s" href="{src}" data-lightbox>'
            f'<img src="{src}" alt="{title}: {text}" width="{w}" height="{h}" loading="lazy">'
            f'<span class="shot-cap"><b>{title}</b><span>{text}</span></span></a>'
        )
    return f"""<section class="section" id="detalles">
  <div class="section-head reveal"><p class="eyebrow">detalles</p><h2>Cada rincón cuenta</h2><p>Capturas reales del juego: la calle, la luz y la pintura. Toca una para verla en grande.</p></div>
  <div class="gallery">
    {chr(10).join("    " + it for it in items).strip()}
  </div>
</section>
"""


def home():
    main = f"""<div class="wrap">
<section class="hero">
  <div>
    <p class="eyebrow reveal">kR4N30 · estudio independiente</p>
    <h1 class="reveal" style="--delay:.08s" data-typewriter data-words="Graffiti|Juegos|Apps|Arte urbano">
      <span class="typed">Graffiti</span><span class="caret" aria-hidden="true"></span><br>
      <span class="accent">en tu móvil</span>
    </h1>
    <p class="lead reveal" style="--delay:.16s">Apps y juegos para Android hechos a mano en España, inspirados en la cultura urbana. Spray realista, escenarios en 3D y mucho detalle.</p>
    <div class="actions reveal" style="--delay:.24s">
      <a class="btn primary" href="#apps">Ver mis apps {icon("arrow")}</a>
      <a class="btn" href="/contacto/">Contactar</a>
    </div>
    <div class="socials reveal" style="--delay:.32s">
      <a class="icon-btn" href="{GITHUB}" aria-label="GitHub" rel="me noopener">{icon("github")}</a>
      <a class="icon-btn" href="mailto:{CORREO}" aria-label="Email">{icon("mail")}</a>
    </div>
  </div>
  <div class="scene" data-parallax aria-hidden="true">
    <div class="ring"></div><div class="ring two"></div>
    <div class="float code" data-depth="26">&lt;/&gt;</div>
    <div class="float tag" data-depth="14" style="--bob-delay:-2s">godot 4 · android</div>
    <div class="float icon" data-depth="10" style="--bob-delay:-1s"><img src="/vandalz/img/icon.webp" alt="" width="122" height="122"></div>
    <div class="float can" data-depth="32" style="--bob-delay:-3s">{icon("spray")}</div>
    <div class="float orb" data-depth="40" style="--bob-delay:-4.5s"></div>
  </div>
  <a class="scroll-hint" href="#apps" aria-label="Bajar a las apps"></a>
</section>

<section class="section" id="apps">
  <div class="section-head reveal"><p class="eyebrow">01 · apps</p><h2>Mis apps</h2><p>Proyectos para Android, pensados para móvil y tablet.</p></div>
  <a class="glass app-card reveal" href="/vandalz/">
    <div class="media"><img src="/vandalz/img/cocheras_metro.webp" alt="Tren de metro en unas cocheras, escenario de VANDALZ" width="1142" height="376" loading="lazy"></div>
    <div class="body">
      <img class="app-icon" src="/vandalz/img/icon.webp" alt="" width="72" height="72" loading="lazy">
      <div style="display:flex;gap:8px;flex-wrap:wrap"><span class="chip violet"><span class="dot"></span>Próximamente en Google Play</span><span class="chip">Arte y diseño</span></div>
      <h3>VANDALZ</h3>
      <p>Pinta graffiti con spray realista sobre trenes y escenarios en 3D, con boquillas reales, goteos, cromo y el cielo de la hora real.</p>
      <span class="more">Ver VANDALZ {icon("arrow")}</span>
    </div>
  </a>
</section>

<section class="section" id="contacto" style="padding-top:0">
  <div class="glass cta reveal">
    <p class="eyebrow" style="justify-content:center">02 · contacto</p>
    <h2>¿Hablamos?</h2>
    <p>Dudas, ideas, fallos o colaboraciones. Escríbeme y te respondo en unos días.</p>
    <div class="actions"><a class="btn primary" href="mailto:{CORREO}">{icon("mail")} {CORREO}</a><a class="btn" href="/contacto/">Soporte</a></div>
  </div>
</section>
</div>"""
    render("/", "kR4N30 · Apps y juegos para Android", "Apps y juegos para Android de kR4N30, inspirados en la cultura urbana y el graffiti.", main, og_image="/vandalz/img/cocheras_metro.webp")


def vandalz():
    sections = (PARTIALS / "vandalz-secciones.html").read_text(encoding="utf-8")
    sections = sections.replace("<section", '<section class="section"').replace('class="section" id', 'class="section" id')
    sections = sections.replace('<div class="head">', '<div class="head reveal">')
    for cls in ("feature", "cap", "card selected", "card"):
        sections = stagger(sections, cls)
    sections = sections.replace(' style="border-radius:var(--r-card)"', "")
    main = f"""<div class="wrap">
<section class="hero app">
  <div>
    <h1 class="sr-only">VANDALZ</h1>
    <img class="brand-logo reveal" src="/vandalz/img/logo.webp" alt="VANDALZ" width="1100" height="332">
    <p class="lead reveal" style="--delay:.1s">Tu bote de spray en el bolsillo. Pinta graffiti sobre trenes, andenes y chapas en 3D, con boquillas de verdad y el cielo de la hora real.</p>
    <div class="actions reveal" style="--delay:.2s">
      <span class="btn primary" aria-disabled="true">{icon("play")} Próximamente en Google Play</span>
      <a class="btn" href="#detalles">Ver detalles</a>
    </div>
  </div>
  <a class="scroll-hint" href="#funciones" aria-label="Bajar a las funciones"></a>
</section>
{sections}
{gallery()}
<section class="section" id="legal">
  <div class="section-head reveal"><p class="eyebrow">legal</p><h2>Información legal</h2><p>Todo lo que necesitas saber sobre tus datos y el uso de VANDALZ.</p></div>
  {LEGAL_LINKS}
</section>

<section class="section" style="padding-top:0">
  <div class="glass cta reveal">
    <p class="eyebrow" style="justify-content:center">próximamente</p>
    <h2>Black Book y Hall of Fame</h2>
    <p>Guarda tus bocetos en tu Black Book y, cuando quieras, publícalos en el Hall of Fame para que la comunidad les dé like y los comente.</p>
    <div class="actions"><a class="btn primary" href="mailto:{CORREO}?subject=VANDALZ">{icon("mail")} Contactar</a><a class="btn" href="/contacto/">Soporte</a></div>
  </div>
</section>
</div>"""
    render("/vandalz/", "VANDALZ · Graffiti en 3D para Android",
           "VANDALZ: pinta graffiti con spray realista sobre trenes y escenarios en 3D. Boquillas reales, goteos, cromo y el cielo de la hora real.",
           main, og_image="/vandalz/img/cocheras_metro.webp", preload_logo=True)


def privacy():
    body = (PARTIALS / "privacidad-vigente.html").read_text(encoding="utf-8")
    body = f'    <p class="updated">Última actualización: {UPDATED}</p>\n{body}'
    doc_page("/vandalz/privacidad/", "Política de privacidad", "VANDALZ", "shield", body, subtitle="VANDALZ · com.kr4n30.vandalz")


def contact():
    body = f"""    <p class="updated">Respondemos normalmente en unos días</p>
    <p>Escríbenos a <strong><a href="mailto:{CORREO}">{CORREO}</a></strong>. Pon en el asunto el nombre de la app y uno de estos motivos:</p>
    <div class="table-scroll"><table>
      <tr><th>Motivo</th><th>Qué incluir</th></tr>
      <tr><td><strong>Ayuda</strong>: algo no funciona</td><td>Modelo del móvil o tablet, versión de Android y qué ha pasado.</td></tr>
      <tr><td><strong>Denuncia</strong>: contenido que incumple las <a href="/vandalz/normas/">normas</a></td><td>Nick, pieza o comentario y por qué.</td></tr>
      <tr><td><strong>Privacidad</strong>: tus datos</td><td>Qué derecho quieres ejercer (acceso, rectificación, supresión, oposición, portabilidad). Ver la <a href="/vandalz/privacidad/">política de privacidad</a>.</td></tr>
      <tr><td><strong>Borrar cuenta</strong></td><td>Escribe desde el email de tu cuenta e indica tu nick. Ver <a href="/vandalz/eliminar-cuenta/">Eliminar cuenta</a>.</td></tr>
    </table></div>
    <div class="actions" style="margin-top:22px"><a class="btn primary" href="mailto:{CORREO}?subject=VANDALZ">{icon("mail")} Escribir un email</a></div>"""
    doc_page("/contacto/", "Contacto y soporte", "kR4N30", "mail", body, section="/contacto/")


def not_found():
    main = f"""<div class="wrap"><section class="hero app" style="min-height:70vh"><div>
  <p class="eyebrow reveal" style="justify-content:center">error 404</p>
  <h1 class="reveal">Aquí no hay nada <span class="accent">pintado</span></h1>
  <p class="lead reveal">Esta página no existe o se ha movido.</p>
  <div class="actions reveal"><a class="btn primary" href="/">Volver al inicio {icon("arrow")}</a></div>
</div></section></div>"""
    render("/404-tmp/", "404 · kR4N30", "Página no encontrada.", main, robots='\n<meta name="robots" content="noindex">')
    tmp = ROOT / "404-tmp" / "index.html"
    tmp.replace(ROOT / "404.html")
    tmp.parent.rmdir()


def build():
    home()
    vandalz()
    privacy()
    contact()
    not_found()
