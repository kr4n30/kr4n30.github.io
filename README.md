# kr4n30.github.io

Web de las apps de kR4N30 en Google Play.

- `/vandalz/` — VANDALZ
- `/vandalz/privacidad/` — Política de privacidad de VANDALZ (vigente, sin cuentas)
- `/vandalz/privacidad/cuentas/` — Borrador de la política para cuando haya cuentas (noindex)
- `/vandalz/terminos/` — Términos y condiciones
- `/vandalz/normas/` — Normas de la comunidad y denuncias (Hall Of Fame)
- `/vandalz/eliminar-cuenta/` — Eliminar cuenta y datos (URL que pide Google Play)
- `/aviso-legal/` — Aviso legal (LSSI)
- `/contacto/` — Contacto y soporte

## Cómo está hecha

Web estática para GitHub Pages, sin compilación ni dependencias.

- `assets/css/main.css` importa los módulos por capas: `tokens` (colores y fuentes), `base`, `layout` (cabecera, fondo y pie), `components` (botones y tarjetas), `gallery` (galería y visor), `hero`, `doc` (páginas legales) y `motion` (animaciones).
- `assets/js/main.js` (módulo ES) carga `assets/js/modules/`: `starfield` (fondo de estrellas), `typewriter` (titular que se escribe), `reveal` (aparición al hacer scroll), `header` (cabecera y menú móvil) , `parallax` (tarjetas flotantes) y `lightbox` (ver capturas en grande). Todo respeta «reducir movimiento».
- Las páginas se generan con `python3 _src/build.py`: plantilla común en `_src/layout.py`, portadas en `_src/pages.py` (textos largos en `_src/partials/`) y legales en `_src/legal.py`. Edita ahí y vuelve a generar.

Nueva app: añade su función en `_src/pages.py` y su tarjeta en la portada.

La web anterior está en la rama `backup-web-antigua`.

Los textos legales son plantillas orientativas, no asesoría legal.

Fuente Inter (SIL OFL 1.1, ver `assets/fonts/LICENCIA-Inter.txt`).
