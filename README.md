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

Las páginas legales (todas menos las portadas y la privacidad vigente) se generan con `python3 _src/legal.py`; los datos del titular están al principio de ese archivo. Los textos son plantillas orientativas, no asesoría legal.

Nueva app: copia `vandalz/` a `/<app>/`, edita textos y añade la tarjeta en `index.html`.

La web anterior está en la rama `backup-web-antigua`.

Estilo: tema «Metro nocturno» de la app VANDALZ (fuente Inter, SIL OFL 1.1, ver assets/fonts/LICENCIA-Inter.txt).

## Idiomas

La portada, VANDALZ, contacto y todas las páginas legales tienen versión en español en las rutas originales y en inglés bajo `/en/`. Los enlaces del encabezado cambian de idioma sin JavaScript y la navegación entre las páginas traducidas conserva el idioma.

Al cambiar textos de estas páginas, actualiza ambos HTML. Los recursos de `/assets/` y `/vandalz/img/` son compartidos. Edita las traducciones legales generadas en `_src/legal_en.py` y ejecuta `python3 _src/legal.py` para regenerar ambas versiones.
