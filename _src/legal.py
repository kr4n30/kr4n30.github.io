"""Genera las páginas legales de kr4n30.github.io con el estilo de la web (assets/css/main.css).

Uso, desde la raíz del repositorio:  python3 _src/legal.py
Los datos del titular y los textos se cambian aquí; después se vuelve a generar.
La portada del portfolio se genera con _src/portfolio.py. La de VANDALZ se edita a mano.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---- Datos del titular -------------------------------------------------------
TITULAR = "kR4N30"  # nombre del responsable; sin NIF mientras no haya actividad económica
CORREO = "kr4n30@gmail.com"
EMAIL = f'<a href="mailto:{CORREO}">{CORREO}</a>'
EMAIL_LINK = EMAIL
PAIS = "España"
UPDATED = "7 de diciembre de 2026"
MIN_AGE = 14  # edad mínima para crear una cuenta (consentimiento digital en España, art. 7 LOPDGDD)
# -----------------------------------------------------------------------------

SPRITE_ICONS = {"mail": "envelope"}
ICONS = {
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/>',
    "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "trash": '<path d="M3 6h18M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2m3 0-1 14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2L4 6"/><path d="M10 11v6M14 11v6"/>',
    "scale": '<path d="M12 3v18M5 21h14M3 7h18"/><path d="m6 7-3 7a3 3 0 0 0 6 0Zm12 0-3 7a3 3 0 0 0 6 0Z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
}
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
FOOT = (
    '<span>© 2026 kR4N30</span>\n  <span><a href="/vandalz/privacidad/">Privacidad</a> · '
    '<a href="/vandalz/terminos/">Términos</a> · <a href="/vandalz/normas/">Normas</a> · '
    '<a href="/vandalz/eliminar-cuenta/">Eliminar cuenta</a> · <a href="/aviso-legal/">Aviso legal</a> · '
    '<a href="/contacto/">Contacto</a> · <a href="/aviso-legal/#s5" data-cookie-settings>Cookies</a></span>'
)


def page(path, title, description, subtitle, icon, inner, robots="", lang="es"):
    english = lang == "en"
    prefix = "/en" if english else ""
    domain = "https://kr4n30.github.io"
    other_path = path if english else "/en" + path
    other_lang, label = ("es", "Español") if english else ("en", "English")
    foot = FOOT
    if english:
        for original, translation in (
            ("Privacidad", "Privacy"), ("Términos", "Terms"), ("Normas", "Community rules"),
            ("Eliminar cuenta", "Delete account"), ("Aviso legal", "Legal notice"), ("Contacto", "Contact"),
        ):
            foot = foot.replace(f">{original}</a>", f">{translation}</a>")
    metadata = (
        f'<link rel="canonical" href="{domain}{prefix}{path}">\n'
        f'<link rel="alternate" hreflang="es" href="{domain}{path}">\n'
        f'<link rel="alternate" hreflang="en" href="{domain}/en{path}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{domain}{path}">'
    )
    in_app = path.startswith("/vandalz/")
    back = f'<a href="/vandalz/">{BACK}VANDALZ</a>' if in_app else f'<a href="/">{BACK}Apps</a>'
    nav = (
        '<a href="/"><svg class="icon" aria-hidden="true" focusable="false"><use href="/assets/icons/fa-pro.svg#file-lines"></use></svg> Apps</a>'
        if in_app else '<a href="/vandalz/"><svg class="icon" aria-hidden="true" focusable="false"><use href="/assets/icons/fa-pro.svg#spray-can"></use></svg> VANDALZ</a>'
    )
    flag_code = "es" if english else "gb"
    switch = f'<a class="language-link" href="{other_path}" hreflang="{other_lang}" lang="{other_lang}"><svg class="nav-flag" aria-hidden="true" focusable="false"><use href="/assets/icons/flags.svg#{flag_code}"></use></svg> {label}</a>'
    if english:
        nav = nav.replace('href="/', 'href="/en/', 1)
        back, foot, inner = (
            fragment.replace('href="/', 'href="/en/') for fragment in (back, foot, inner)
        )
    if icon in SPRITE_ICONS:
        icon_svg = (
            '<svg class="icon" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/fa-pro.svg#{SPRITE_ICONS[icon]}"></use></svg>'
        )
    else:
        icon_svg = (
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</svg>'
        )
    skip = "Skip to content" if english else "Saltar al contenido"
    menu_label = "Menu" if english else "Menú"
    nav_label = "Main navigation" if english else "Navegación principal"
    html = f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#090D13">{robots}
<link rel="icon" href="/vandalz/img/icon.webp">
<link rel="preload" href="/assets/fonts/Inter-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/main.css">
<link rel="stylesheet" href="/assets/css/icons.css">
<!-- Font Awesome Pro 6.4.2 — referencia: https://github.com/amplifiedhq/fa-pro -->
<link rel="stylesheet" href="https://amplifiedhq.github.io/fa-pro/css/all.css" media="print" onload="this.media='all'">
{metadata}
<script type="module" src="/assets/js/main.js"></script>
</head>
<body>
<a class="skip" href="#contenido">{skip}</a>
<div class="bg" aria-hidden="true"></div>
<header class="site-header"><div class="wrap">
  <a class="logo" href="{prefix}/" aria-label="kR4N30, inicio"><img src="/assets/logo.webp" alt="kR4N30" width="107" height="29"></a>
  <nav class="nav" id="nav" aria-label="{nav_label}">
    {back}
    {nav}
    {switch}
  </nav>
  <div class="header-icons">
    <button class="icon-btn menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="{menu_label}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</div></header>

<main id="contenido"><div class="wrap narrow">
  <article class="glass doc reveal">
    <div class="head">
      {icon_svg}
      <div><h1 style="font-size:clamp(1.6rem,4vw,2.2rem)">{title.split(" — ")[-1]}</h1><p class="sub">{subtitle}</p></div>
    </div>
{inner}
  </article>
</div></main>

<footer class="site-footer"><div class="wrap">
  {foot}
</div></footer>
<script src="/assets/consent.js" defer></script>
</body>
</html>
"""
    out = ROOT / (prefix + path).strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def doc(path, title, kicker, intro, sections, icon="doc", subtitle=None, robots="", extra_top="", lang="es"):
    toc = "".join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(sections, 1))
    secs = "".join(f'<h2 id="s{i}">{i}. {h}</h2>\n{c}\n' for i, (h, c) in enumerate(sections, 1))
    updated, index_label, contents = (
        ("Last updated: December 7, 2026", "Table of contents", "Contents")
        if lang == "en" else (f"Última actualización: {UPDATED}", "Índice", "Contenido")
    )
    inner = f"""    <p class="muted">{updated}</p>
{extra_top}{intro}
<nav class="toc" aria-label="{index_label}"><strong>{contents}</strong><ol>{toc}</ol></nav>
{secs}"""
    description = f"{kicker} — {title}." if lang == "en" else f"{title} de {kicker}."
    page(path, f"{kicker} — {title}", description, subtitle or kicker, icon, inner, robots, lang)


# ============================================================================ Privacidad
doc("/vandalz/privacidad/cuentas/", "Política de privacidad (con cuentas)", "VANDALZ", robots='\n<meta name="robots" content="noindex">', icon="shield", subtitle="Borrador para cuando lleguen las cuentas", extra_top='<p class="note warn"><strong>Borrador.</strong> Esta versión se aplicará cuando VANDALZ tenga cuentas y Hall of Fame. Hoy rige la <a href="/vandalz/privacidad/">política de privacidad vigente</a>.</p>\n', intro=
    f"""<p>Esta política explica qué datos personales trata la app <strong>VANDALZ</strong> para Android y esta web, para qué los usamos y qué derechos tienes. Se aplica el Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</p>
<div class="note"><strong>En resumen:</strong> puedes jugar como invitado sin dar ningún dato; tus bocetos se quedan en tu móvil. Solo si creas una cuenta guardamos tu email, tu nick y las piezas que subas. No vendemos tus datos, no hay publicidad y no usamos tu GPS.</div>""",
    sections=[
        ("Responsable del tratamiento", f"""<ul>
<li><strong>Responsable:</strong> {TITULAR}</li>
<li><strong>Contacto:</strong> {EMAIL_LINK}</li>
<li><strong>País:</strong> {PAIS}</li></ul>
<p>Puedes escribirnos para cualquier cuestión sobre tus datos.</p>"""),
        ("Qué datos tratamos", """<h3>Si juegas como invitado</h3>
<p>No creamos ninguna cuenta ni enviamos tus bocetos a internet. Tu Black Book se guarda solo en tu dispositivo y se borra al desinstalar la app.</p>
<h3>Si creas una cuenta</h3>
<div class="table-scroll"><table>
<tr><th>Dato</th><th>Para qué</th></tr>
<tr><td>Email y contraseña (cifrada), o tu cuenta de Google (email e identificador)</td><td>Crear tu cuenta e iniciar sesión</td></tr>
<tr><td>Nick (nombre de writer)</td><td>Identificarte en el Hall of Fame. Es público</td></tr>
<tr><td>Piezas: capas, texturas, miniaturas, escenario y fechas</td><td>Guardar tu Black Book online y, si lo decides, publicarlas</td></tr>
<tr><td>Likes, comentarios y votos</td><td>Funciones sociales del Hall of Fame. Los comentarios y el nick son públicos</td></tr>
<tr><td>Denuncias y decisiones de moderación</td><td>Mantener la comunidad segura</td></tr>
<tr><td>Datos técnicos (dirección IP, identificadores del dispositivo y de la app, registros de errores)</td><td>Seguridad, prevención de abusos y que el servicio funcione</td></tr>
</table></div>
<h3>Ubicación y clima</h3>
<p>VANDALZ <strong>no pide permiso de ubicación ni usa el GPS</strong>. Para colocar el sol y la luna, la app calcula una posición aproximada a partir del país de tu idioma o tu zona horaria, <strong>solo en tu dispositivo</strong>. Para el clima, la app consulta el tiempo de la ciudad del escenario (no la tuya) al servicio Open‑Meteo, que recibe tu dirección IP como cualquier web."""),
        ("Para qué y con qué base legal", """<ul>
<li><strong>Prestar el servicio</strong> (cuenta, Black Book online, publicar, comentar): ejecución del contrato que aceptas con los <a href="/vandalz/terminos/">Términos</a> (art. 6.1.b RGPD).</li>
<li><strong>Seguridad, prevención de fraude y moderación</strong>: interés legítimo en proteger a los usuarios y el servicio (art. 6.1.f RGPD), y cumplimiento de obligaciones legales como la Ley de Servicios Digitales (art. 6.1.c RGPD).</li>
<li><strong>Responder a tus mensajes</strong>: tu solicitud y nuestro interés legítimo.</li>
</ul>
<p>No usamos tus datos para publicidad, no hacemos perfiles comerciales y no tomamos decisiones automatizadas con efectos legales sobre ti.</p>"""),
        ("Con quién compartimos los datos", """<p>No vendemos ni cedemos tus datos. Solo los tratan estos proveedores, que actúan por nuestra cuenta:</p>
<ul>
<li><strong>Google Firebase</strong> (Google Ireland Ltd. y Google LLC): inicio de sesión (Authentication), base de datos (Firestore) y archivos (Storage). <a href="https://firebase.google.com/support/privacy">Privacidad de Firebase</a>.</li>
<li><strong>Inicio de sesión con Google</strong>: si lo usas, Google nos facilita tu email e identificador. <a href="https://policies.google.com/privacy">Privacidad de Google</a>.</li>
<li><strong>Open‑Meteo</strong>: datos del clima; solo recibe la ciudad del escenario y tu IP. <a href="https://open-meteo.com/en/terms">Términos de Open‑Meteo</a>.</li>
<li><strong>Google Play</strong>: descarga y actualizaciones de la app, según la política de Google.</li>
</ul>
<p>Lo que publicas en el Hall of Fame (piezas, nick y comentarios) lo puede ver cualquier usuario. También podremos comunicar datos a las autoridades cuando la ley lo exija.</p>"""),
        ("Transferencias internacionales", """<p>Google puede tratar datos fuera del Espacio Económico Europeo, por ejemplo en Estados Unidos. Estas transferencias se amparan en el Marco de Privacidad de Datos UE‑EE. UU. y en las cláusulas contractuales tipo de la Comisión Europea.</p>"""),
        ("Cuánto tiempo los guardamos", """<ul>
<li><strong>Cuenta, piezas, likes y votos:</strong> mientras tengas la cuenta. Al borrarla se eliminan (ver <a href="/vandalz/eliminar-cuenta/">Eliminar cuenta</a>).</li>
<li><strong>Comentarios:</strong> se conservan para no romper las conversaciones, pero sin tu nick: pasan a firmarse como «usuario eliminado».</li>
<li><strong>Nick:</strong> queda reservado para que nadie pueda hacerse pasar por ti, sin ningún otro dato asociado.</li>
<li><strong>Copias de seguridad:</strong> se borran solas en un máximo de 90 días.</li>
<li><strong>Denuncias y moderación:</strong> hasta 1 año, o más si hace falta para un procedimiento legal.</li>
</ul>"""),
        ("Tus derechos", f"""<p>Puedes ejercer en cualquier momento tus derechos de <strong>acceso, rectificación, supresión, oposición, limitación y portabilidad</strong> escribiendo a {EMAIL_LINK}. Te responderemos en un plazo máximo de un mes.</p>
<p>Si crees que no hemos tratado bien tus datos, puedes reclamar ante la <a href="https://www.aepd.es">Agencia Española de Protección de Datos</a>.</p>"""),
        ("Menores", f"""<p>Para crear una cuenta hay que tener al menos <strong>{MIN_AGE} años</strong> (o la edad mínima de tu país para dar tu consentimiento, si es mayor). Los menores de esa edad pueden jugar como invitados, sin cuenta. Si descubrimos una cuenta de un menor de esa edad, la eliminaremos. Si eres madre, padre o tutor y crees que tu hijo ha creado una cuenta, escríbenos.</p>"""),
        ("Seguridad", """<p>Las comunicaciones van cifradas (HTTPS), las contraseñas las gestiona Firebase de forma cifrada y las reglas de la base de datos impiden que otros usuarios lean tus piezas privadas o tus capas.</p>"""),
        ("Esta web", """<p>kr4n30.github.io está alojada en GitHub Pages. No usa publicidad. Solo usa Google Analytics (a través de Firebase) si lo aceptas en el aviso de cookies; los detalles están en el <a href="/aviso-legal/#s5">aviso legal</a>. GitHub puede registrar tu dirección IP por motivos de seguridad, según su <a href="https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement">declaración de privacidad</a>.</p>"""),
        ("Cambios", """<p>Si cambiamos esta política, actualizaremos la fecha de arriba y, si el cambio es importante, te avisaremos en la app.</p>"""),
    ])

# ============================================================================ Términos
doc("/vandalz/terminos/", "Términos y condiciones", "VANDALZ", icon="scale", extra_top='<p class="note">Las cuentas, el Black Book online y el Hall of Fame llegarán en una próxima versión. Las partes de estos términos que hablan de ellos se aplicarán desde entonces.</p>\n', intro=
    f"""<p>Estos términos regulan el uso de la app <strong>VANDALZ</strong> (en adelante, «la app»), ofrecida por {TITULAR} («nosotros»). Al usar la app aceptas estos términos. Si no estás de acuerdo, no la uses.</p>
<div class="note warn"><strong>Importante:</strong> VANDALZ es un juego de ficción. No promovemos ni apoyamos pintar sin permiso en propiedad pública o privada, que en España puede ser delito o infracción. Pinta en la app o en muros legales.</div>""",
    sections=[
        ("El servicio", """<p>La app permite pintar graffiti en escenarios 3D, guardar bocetos en un Black Book y, con una cuenta, guardarlos en la nube y publicarlos en el Hall of Fame, dar likes y comentar. Puedes jugar como invitado sin cuenta. Podemos cambiar, mejorar o retirar funciones.</p>"""),
        ("Edad mínima", f"""<p>Para crear una cuenta debes tener al menos <strong>{MIN_AGE} años</strong>, o la edad mínima para dar tu consentimiento en tu país si es mayor. Si eres menor de edad, usa la app con conocimiento de tus padres o tutores.</p>"""),
        ("Tu cuenta", """<ul>
<li>Puedes registrarte con email y contraseña o con tu cuenta de Google. Los datos deben ser reales y eres responsable de mantener tu acceso en secreto.</li>
<li>Tu <strong>nick es único, público y no se puede cambiar</strong>. No uses nicks que suplanten a otras personas o marcas, ni ofensivos.</li>
<li>Una cuenta es personal: no la vendas ni la compartas.</li>
<li>Puedes borrar tu cuenta cuando quieras desde la app o desde <a href="/vandalz/eliminar-cuenta/">esta página</a>.</li>
</ul>"""),
        ("Tu contenido", """<ul>
<li>Las piezas que creas <strong>son tuyas</strong>. Nosotros no reclamamos su propiedad.</li>
<li>Tus piezas son <strong>privadas por defecto</strong>. Solo se hacen públicas si tú decides publicarlas en el Hall of Fame.</li>
<li>Al publicar una pieza o un comentario nos das una licencia gratuita, mundial y no exclusiva para alojarlo, mostrarlo dentro de la app y en materiales de promoción de VANDALZ (por ejemplo, capturas de la tienda), mientras siga publicado. La licencia termina cuando lo despublicas o borras tu cuenta, salvo copias ya distribuidas en materiales de promoción.</li>
<li>Los demás usuarios pueden ver tus piezas publicadas, pero no descargar tus capas ni remezclarlas.</li>
<li>Garantizas que tienes derecho a publicar lo que subes y que cumple las <a href="/vandalz/normas/">Normas de la comunidad</a>.</li>
</ul>"""),
        ("Conducta y moderación", """<p>Debes cumplir las <a href="/vandalz/normas/">Normas de la comunidad</a>. Podemos retirar contenido, limitar funciones o suspender o cerrar cuentas que las incumplan, y te informaremos del motivo y de cómo recurrir, salvo que la ley lo impida.</p>"""),
        ("Propiedad intelectual de la app", """<p>La app, su código, escenarios, logotipos, música y diseño pertenecen a kR4N30 o a sus licenciantes. Te damos una licencia personal, no exclusiva e intransferible para usar la app en tus dispositivos. No puedes copiarla, descompilarla, revenderla ni usar trucos o programas que alteren su funcionamiento.</p>"""),
        ("Precio", """<p>La app es gratuita. Si en el futuro hay contenido de pago (por ejemplo, escenarios Pro), se comprará a través de Google Play con sus condiciones, y te informaremos antes del precio.</p>"""),
        ("Disponibilidad y responsabilidad", """<p>Intentamos que la app funcione bien, pero se ofrece «tal cual», sin garantizar que esté siempre disponible o sin errores. Haz copias de lo importante: si juegas como invitado, tus bocetos solo están en tu móvil. No respondemos del contenido publicado por otros usuarios ni de los daños indirectos, salvo dolo o negligencia grave, y siempre sin limitar los derechos que te reconoce la ley como consumidor.</p>"""),
        ("Fin del servicio", """<p>Puedes dejar de usar la app y borrar tu cuenta cuando quieras. Si decidimos cerrar el servicio online, avisaremos con al menos 30 días de antelación para que puedas guardar tus piezas.</p>"""),
        ("Cambios en los términos", """<p>Podemos actualizar estos términos. Si el cambio es importante, te avisaremos en la app antes de que se aplique. Si sigues usando la app después, entenderemos que los aceptas.</p>"""),
        ("Ley aplicable", f"""<p>Se aplica la ley española. Si eres consumidor, podrás acudir a los tribunales de tu domicilio. Para cualquier duda o reclamación escríbenos a {EMAIL_LINK}.</p>"""),
    ])

# ============================================================================ Normas
doc("/vandalz/normas/", "Normas de la comunidad", "VANDALZ", icon="users", extra_top='<p class="note">El Hall of Fame llegará en una próxima versión. Estas normas se aplicarán desde que se pueda publicar.</p>\n', intro=
    """<p>El Hall of Fame es un sitio para enseñar estilo, no para hacer daño. Estas normas se aplican a todo lo que publicas: piezas, nick y comentarios.</p>""",
    sections=[
        ("Lo que no se permite", """<ul>
<li>Desnudos, contenido sexual o cualquier contenido que sexualice a menores.</li>
<li>Odio, insultos o acoso por raza, origen, religión, género, orientación sexual, discapacidad u otra condición.</li>
<li>Amenazas, violencia explícita o apología del terrorismo.</li>
<li>Datos personales de otras personas (nombres reales, teléfonos, direcciones) o fotos de personas sin su permiso.</li>
<li>Contenido que copie obras ajenas sin permiso o use marcas para engañar.</li>
<li>Promover delitos, como indicar lugares concretos para pintar sin permiso o vender droga.</li>
<li>Spam, publicidad, enlaces fraudulentos o suplantar a otros writers.</li>
</ul>"""),
        ("Denunciar contenido", f"""<p>Cada pieza, comentario y perfil tiene la opción <strong>Denunciar</strong>. Elige el motivo y, si quieres, añade una explicación. También puedes escribir a {EMAIL_LINK} indicando el nick y la pieza o comentario y por qué crees que incumple las normas o la ley.</p>
<p>Revisamos las denuncias lo antes posible. Si es contenido que pone en riesgo a menores lo retiramos de inmediato y lo comunicamos a las autoridades.</p>"""),
        ("Bloquear usuarios", """<p>Desde el perfil de un usuario puedes <strong>bloquearlo</strong>: dejarás de ver sus piezas y comentarios. Puedes desbloquearlo cuando quieras.</p>"""),
        ("Qué hacemos si se incumplen", """<ul>
<li>Retirar la pieza o el comentario.</li>
<li>Avisar a la cuenta.</li>
<li>Impedir publicar o comentar durante un tiempo.</li>
<li>Cerrar la cuenta si las infracciones son graves o se repiten.</li>
</ul>
<p>Cuando retiremos algo tuyo te explicaremos el motivo.</p>"""),
        ("Recurrir una decisión", f"""<p>Si crees que nos hemos equivocado, escríbenos a {EMAIL_LINK} en los 6 meses siguientes explicando por qué. Revisaremos el caso y te responderemos. También puedes acudir a un organismo de resolución extrajudicial certificado o a los tribunales.</p>"""),
    ])

# ============================================================================ Eliminar cuenta
doc("/vandalz/eliminar-cuenta/", "Eliminar tu cuenta y tus datos", "VANDALZ", icon="trash", extra_top='<p class="note"><strong>Hoy VANDALZ no tiene cuentas</strong>: todo se guarda solo en tu dispositivo. Para borrarlo, ve a <strong>Ajustes de Android → Apps → VANDALZ → Almacenamiento → Borrar datos</strong> o desinstala la app. Lo de abajo se aplicará cuando haya cuentas.</p>\n', intro=
    """<p>Puedes borrar tu cuenta de <strong>VANDALZ</strong> (desarrollada por kR4N30) cuando quieras, tengas o no la app instalada.</p>""",
    sections=[
        ("Desde la app", """<ol>
<li>Abre VANDALZ e inicia sesión.</li>
<li>Ve a <strong>Cuenta</strong> → <strong>Borrar cuenta</strong>.</li>
<li>Confirma. La cuenta se borra en ese momento.</li>
</ol>"""),
        ("Sin la app", f"""<p>Envía un email a {EMAIL_LINK} con el asunto <strong>«Borrar cuenta VANDALZ»</strong> desde el email de tu cuenta, indicando tu nick. Si no puedes escribir desde ese email, te pediremos una forma de comprobar que la cuenta es tuya. La borraremos en un máximo de 30 días y te confirmaremos cuando esté hecho.</p>"""),
        ("Qué se borra", """<ul>
<li>Tu cuenta y tu email.</li>
<li>Todas tus piezas: Black Book online y piezas publicadas en el Hall of Fame, con sus capas, texturas y miniaturas.</li>
<li>Tus likes y tus votos a comentarios.</li>
</ul>
<div class="note warn">Borrar la cuenta <strong>no se puede deshacer</strong> y tus piezas online se pierden. Los bocetos que tengas guardados solo en tu móvil siguen ahí hasta que desinstales la app.</div>"""),
        ("Qué se conserva", """<ul>
<li><strong>Comentarios:</strong> se quedan para no romper las conversaciones, pero firmados como «usuario eliminado», sin tu nick.</li>
<li><strong>Nick:</strong> queda reservado para que nadie lo vuelva a registrar y se haga pasar por ti. No se guarda ningún otro dato con él.</li>
<li><strong>Copias de seguridad:</strong> se borran solas en un máximo de 90 días.</li>
<li><strong>Datos de moderación:</strong> si tu cuenta tenía denuncias o sanciones, podemos guardar lo necesario hasta 1 año para cumplir la ley.</li>
</ul>"""),
        ("Borrar solo algunos datos", f"""<p>No hace falta borrar la cuenta para quitar cosas: puedes despublicar o borrar piezas desde tu Black Book. Para cualquier otro dato, escríbenos a {EMAIL_LINK}.</p>"""),
    ])

# ============================================================================ Aviso legal
doc("/aviso-legal/", "Aviso legal", "kR4N30", icon="doc", intro=
    """<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI), estos son los datos del titular de esta web y de los juegos de kR4N30.</p>""",
    sections=[
        ("Titular", f"""<ul>
<li><strong>Titular:</strong> {TITULAR}, persona física</li>
<li><strong>Marca:</strong> kR4N30</li>
<li><strong>País:</strong> {PAIS}</li>
<li><strong>Email:</strong> {EMAIL_LINK}</li>
<li><strong>Web:</strong> https://kr4n30.github.io</li>
</ul>"""),
        ("Objeto", """<p>Esta web informa sobre los juegos de kR4N30 y publica sus condiciones legales y vías de soporte. Es un proyecto personal sin actividad económica: los juegos son gratuitos y no tienen publicidad ni compras. Si eso cambia, este aviso se completará con los datos fiscales que correspondan.</p>"""),
        ("Propiedad intelectual", """<p>Los textos, logotipos (incluido el logo de VANDALZ) y diseños de esta web son de kR4N30, salvo que se indique otra cosa. No se pueden reproducir sin permiso. La fuente Inter se usa con licencia SIL Open Font License.</p>"""),
        ("Responsabilidad", """<p>Intentamos que la información sea correcta y esté actualizada, pero no respondemos de errores puntuales ni del contenido de webs externas enlazadas.</p>"""),
        ("Privacidad y cookies", f"""<p>Esta web solo usa cookies de analítica <strong>si las aceptas</strong> en el aviso que aparece en tu primera visita. Si las rechazas, o mientras no elijas, no se instala ninguna. Puedes <a href="/aviso-legal/#s5" data-cookie-settings>cambiar tu elección</a> cuando quieras desde «Cookies», al pie de cada página, o borrarlas desde tu navegador.</p>
<div class="table-scroll"><table>
<tr><th>Cookie</th><th>De quién</th><th>Para qué</th><th>Duración</th></tr>
<tr><td><code>_ga</code></td><td>Google Analytics</td><td>Distinguir visitantes sin identificarlos, para contar visitas</td><td>2 años</td></tr>
<tr><td><code>_ga_W7XNDQYQ3J</code></td><td>Google Analytics</td><td>Mantener el estado de la visita</td><td>2 años</td></tr>
</table></div>
<p>Con ellas sabemos qué páginas se visitan, desde qué tipo de dispositivo y navegador, y desde qué país o ciudad aproximada. No sabemos quién eres. Usamos Google Analytics a través de <strong>Firebase</strong> (Google Ireland Ltd. y Google LLC), que trata los datos por nuestra cuenta y puede hacerlo fuera del Espacio Económico Europeo, por ejemplo en Estados Unidos, al amparo del Marco de Privacidad de Datos UE‑EE. UU. Los datos de las visitas se guardan un máximo de 14 meses. La base legal es tu consentimiento (art. 22.2 LSSI y art. 6.1.a RGPD), que puedes retirar en cualquier momento. Puedes ejercer tus derechos escribiendo a {EMAIL_LINK} y reclamar ante la <a href="https://www.aepd.es">AEPD</a>.</p>
<p>Tu elección se guarda en tu navegador (<code>kr4n30-cookies</code>, almacenamiento local) para no volver a preguntarte. Es necesario para que el aviso funcione y no sirve para seguirte. La web está alojada en GitHub Pages; GitHub puede registrar tu dirección IP por seguridad, según su <a href="https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement">declaración de privacidad</a>.</p>
<p>La privacidad de cada juego se explica en su política, por ejemplo la <a href="/vandalz/privacidad/">de VANDALZ</a>.</p>"""),
        ("Ley aplicable", """<p>Se aplica la ley española.</p>"""),
    ])

# ============================================================================ Contacto
page("/contacto/", "kR4N30 — Contacto y soporte", "Soporte y contacto de kR4N30 y VANDALZ.", "Respondemos normalmente en unos días", "mail", f"""
    <p>Escríbenos a <strong>{EMAIL}</strong>. Pon en el asunto el nombre de la app y uno de estos motivos:</p>
    <table>
      <tr><th>Motivo</th><th>Qué incluir</th></tr>
      <tr><td><strong>Ayuda</strong>: algo no funciona</td><td>Modelo del móvil o tablet, versión de Android y qué ha pasado.</td></tr>
      <tr><td><strong>Denuncia</strong>: contenido que incumple las <a href="/vandalz/normas/">normas</a></td><td>Nick, pieza o comentario y por qué.</td></tr>
      <tr><td><strong>Privacidad</strong>: tus datos</td><td>Qué derecho quieres ejercer (acceso, rectificación, supresión, oposición, portabilidad). Ver la <a href="/vandalz/privacidad/">política de privacidad</a>.</td></tr>
      <tr><td><strong>Borrar cuenta</strong></td><td>Escribe desde el email de tu cuenta e indica tu nick. Ver <a href="/vandalz/eliminar-cuenta/">Eliminar cuenta</a>.</td></tr>
    </table>
    <div class="actions" style="justify-content:flex-start;margin-top:18px"><a class="btn primary" href="mailto:{CORREO}?subject=VANDALZ">Escribir un email</a></div>
""")

from legal_en import generate_english

generate_english(doc, TITULAR, EMAIL_LINK, MIN_AGE)
print("Páginas generadas en", ROOT)
