# kr4n30.github.io

Portfolio de diseño, programación y apps de kR4N30.

- `/vandalz/` — VANDALZ
- `/vandalz/privacidad/` — Política de privacidad de VANDALZ (vigente, sin cuentas)
- `/vandalz/privacidad/cuentas/` — Borrador de la política para cuando haya cuentas (noindex)
- `/vandalz/terminos/` — Términos y condiciones
- `/vandalz/normas/` — Normas de la comunidad y denuncias (Hall Of Fame)
- `/vandalz/eliminar-cuenta/` — Eliminar cuenta y datos (URL que pide Google Play)
- `/aviso-legal/` — Aviso legal (LSSI)
- `/contacto/` — Contacto y soporte

Las páginas legales (todas menos las portadas y la privacidad vigente) se generan con `python3 _src/legal.py`; los datos del titular están al principio de ese archivo. Los textos son plantillas orientativas, no asesoría legal.

La web anterior está en la rama `backup-web-antigua`.

Estilo: tema «Metro nocturno» de la app VANDALZ (fuente Inter, SIL OFL 1.1, ver assets/fonts/LICENCIA-Inter.txt).

## Cookies y analítica

`assets/consent.js` muestra el aviso de cookies en todas las páginas y solo carga Firebase Analytics (proyecto `vandalz`, `G-W7XNDQYQ3J`) si el visitante acepta. Los enlaces con `data-cookie-settings` (el «Cookies» del pie) vuelven a abrir el aviso. Toda página nueva necesita `<script src="/assets/consent.js" defer></script>` antes de `</body>`. Las cookies se explican en el aviso legal, sección 5.

## Idiomas

La portada, VANDALZ, contacto y todas las páginas legales tienen versión en español en las rutas originales y en inglés bajo `/en/`. Los enlaces del encabezado cambian de idioma sin JavaScript y la navegación entre las páginas traducidas conserva el idioma.

Para las páginas de VANDALZ y de privacidad vigente, actualiza ambos HTML. Los recursos de `/assets/` y `/vandalz/img/` son compartidos. Edita las traducciones legales generadas en `_src/legal_en.py` y ejecuta `python3 _src/legal.py` para regenerar ambas versiones.

## Portada del portfolio

1. Añade una entrada a `projects` en `_src/portfolio.json`. Usa la entrada de VANDALZ como ejemplo. El nombre, la imagen y sus dimensiones se comparten. Cada idioma tiene su URL, categoría, descripción y texto alternativo.
2. Ejecuta `python3 _src/portfolio.py` para regenerar `index.html` y `en/index.html`. Solo hace falta Python 3.
3. Sube el catálogo y las dos portadas generadas a GitHub Pages a través de la rama del sitio.

Los textos generales están en `copy` dentro del mismo catálogo. Edita `_src/portfolio.html` para cambiar la estructura de la portada y `_src/portfolio-card.html` para cambiar todas las tarjetas. Los estilos están en `assets/portfolio.css`.
