# Play Console y AdMob

## Qué pegar en Play Console

| Dónde                                                                                    | Valor                                                                    |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Cada app → Política → Contenido de la app → **Política de privacidad**                   | `https://kr4n30.tech/privacidad/`                                        |
| Cada app → Seguridad de los datos → **Eliminación de datos** (URL opcional, recomendada) | `https://kr4n30.tech/eliminar-datos/`                                    |
| Ficha de Play Store → Datos de contacto → **Sitio web** (de cada app)                    | `https://kr4n30.tech`                                                    |
| Página de desarrollador → **Sitio web**                                                  | `https://kr4n30.tech`                                                    |
| Correo de contacto                                                                       | El mismo que `email` en `src/config/site.ts` y `AppConfig.CONTACT_EMAIL` |

Pon el sitio web exactamente como `https://kr4n30.tech` (sin `www` y sin ruta): AdMob busca `app-ads.txt` en la raíz de ese dominio.

### Actualiza también las apps

En el repositorio Android, `AppConfig.LEGAL_BASE_URL` apunta a `https://kr4n30.github.io/Android/`. Cámbialo para que la app abra la web nueva:

| Constante            | Nueva URL (es)                     | Nueva URL (en)                         |
| -------------------- | ---------------------------------- | -------------------------------------- |
| `PRIVACY_POLICY_URL` | `https://kr4n30.tech/privacidad/`  | `https://kr4n30.tech/en/privacy/`      |
| `TERMS_URL`          | `https://kr4n30.tech/terminos/`    | `https://kr4n30.tech/en/terms/`        |
| `LEGAL_NOTICE_URL`   | `https://kr4n30.tech/aviso-legal/` | `https://kr4n30.tech/en/legal-notice/` |

Al poner un dominio propio en el sitio de usuario, las páginas de proyecto (`kr4n30.github.io/Android/`) pasan a servirse en `kr4n30.tech/Android/` (GitHub redirige solo). Las URL antiguas siguen funcionando mientras el repositorio Android tenga Pages activado, pero conviene unificar.

## AdMob y app-ads.txt

`https://kr4n30.tech/app-ads.txt` contiene:

```text
google.com, pub-6818233483684146, DIRECT, f08c47fec0942fa0
```

- El ID de editor se ha tomado del `ads.txt` de la web antigua (AdSense). **Comprueba en AdMob → Ajustes → Información de la cuenta** que es el mismo; si no, cámbialo en `src/config/site.ts` (`admobPublisherId`).
- Requisitos de AdMob: el archivo debe estar en la raíz del dominio del «Sitio web» de la ficha de Play, servirse como texto, y el rastreador empieza por el dominio raíz (`www` solo vale si el raíz redirige a él). Aquí el raíz lo sirve directamente y `www` redirige al raíz.
- Tras publicar: AdMob → **Apps → Ver todas → app-ads.txt** → **Buscar actualizaciones**. La verificación puede tardar hasta 24 h.

### Consentimiento (UMP, TCF v2.2)

- AdMob → **Privacidad y mensajes → RGPD**: mensaje publicado, con el botón **«No consentir»** activo y solo los socios publicitarios que uses.
- En la app, el acceso a **Ajustes → Opciones de privacidad** debe estar siempre visible en el EEE (la política lo menciona).
- Con Premium no se inicializa AdMob (lo dice la política: si cambia, actualízala).

## Lista de comprobación de «Seguridad de los datos»

Basada en las guías de Google para [AdMob](https://developers.google.com/admob/android/privacy/play-data-disclosure) y [Firebase](https://firebase.google.com/docs/android/play-data-disclosure), y en el código de las apps. **Revisa esas guías antes de enviar**: Google las actualiza.

### Respuestas generales (las dos apps)

- [ ] ¿Recoge o comparte alguno de los tipos de datos obligatorios? **Sí**.
- [ ] ¿Todos los datos se cifran en tránsito? **Sí**.
- [ ] ¿Ofreces una forma de solicitar la eliminación de datos? **Sí** → `https://kr4n30.tech/eliminar-datos/`.
- [ ] ¿La app permite crear cuentas? **No** (no aplica la eliminación de cuentas).
- [ ] Revisión de seguridad independiente (MASA): **No** (opcional).

### Video to Frame (`com.kr4n30.videotoframe`)

| Tipo de dato                                              | Recogido                                         | Compartido | Efímero | Obligatorio                               | Finalidades                                                            | SDK                                                                 |
| --------------------------------------------------------- | ------------------------------------------------ | ---------- | ------- | ----------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Ubicación → Ubicación aproximada                          | Sí                                               | Sí         | No      | No (en el EEE depende del consentimiento) | Publicidad o marketing, Estadísticas, Prevención de fraude y seguridad | AdMob (derivada de la IP)                                           |
| Actividad en la app → Interacciones con la app            | Sí                                               | Sí         | No      | No                                        | Estadísticas, Publicidad o marketing                                   | Analytics, AdMob                                                    |
| Información y rendimiento de la app → Registros de fallos | Sí                                               | No         | No      | Sí                                        | Estadísticas, Funcionalidad                                            | Crashlytics                                                         |
| Información y rendimiento de la app → Diagnósticos        | Sí                                               | No         | No      | Sí                                        | Estadísticas, Publicidad, Prevención de fraude                         | AdMob, Firebase                                                     |
| ID de dispositivo u otros identificadores                 | Sí                                               | Sí         | No      | Sí                                        | Publicidad o marketing, Estadísticas, Prevención de fraude             | AdMob (ID de publicidad, App Set ID), Firebase (IDs de instalación) |
| Fotos y vídeos                                            | **No**                                           | —          | —       | —                                         | Procesados solo en el dispositivo (no cuentan como recogida)           | —                                                                   |
| Información financiera → Historial de compras             | **No** mientras no haya verificación en servidor | —          | —       | —                                         | Play Billing lo gestiona Google Play                                   | Play Billing                                                        |

### CheatBook (`com.cheatbook.app`)

| Tipo de dato                                   | Recogido | Compartido | Efímero | Obligatorio              | Finalidades                                    | SDK                |
| ---------------------------------------------- | -------- | ---------- | ------- | ------------------------ | ---------------------------------------------- | ------------------ |
| Ubicación → Ubicación aproximada               | Sí       | Sí         | No      | No (EEE: consentimiento) | Publicidad, Estadísticas, Prevención de fraude | AdMob              |
| Actividad en la app → Interacciones con la app | Sí       | Sí         | No      | No                       | Estadísticas, Publicidad                       | Analytics, AdMob   |
| Registros de fallos / Diagnósticos             | Sí       | No         | No      | Sí                       | Estadísticas, Funcionalidad                    | Crashlytics, AdMob |
| ID de dispositivo u otros identificadores      | Sí       | Sí         | No      | Sí                       | Publicidad, Estadísticas, Prevención de fraude | AdMob, Firebase    |
| Favoritos, progreso y marcas del mapa          | **No**   | —          | —       | —                        | Solo en el dispositivo                         | —                  |

Si Firebase **no** está activo en producción (no hay `google-services.json` en el build de release), quita de las dos tablas lo marcado como Analytics/Crashlytics y las filas correspondientes de la política de privacidad.

### Otras declaraciones

- [ ] **ID de publicidad**: Sí, para publicidad o marketing y estadísticas (permiso `AD_ID` en el manifiesto).
- [ ] **Anuncios**: Sí.
- [ ] **Público objetivo**: 16-17 y 18+ (o solo 18+). No marques menores de 13 (política de Familias) ni 13-15. Coherente con «no dirigida a menores de 14».
- [ ] **CheatBook**: descripción con el aviso de app no oficial y sin marcas de terceros en el título ni en el icono.
- [ ] **Permisos de fotos y vídeos**: no se piden (selector de fotos del sistema).
