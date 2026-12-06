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
