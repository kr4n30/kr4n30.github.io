---
doc: privacy
lang: es
title: Política de privacidad
description: Qué datos tratan las apps de kr4n30 (Video to Frame y CheatBook) y esta web, para qué, con qué base legal y cómo ejercer tus derechos.
updated: 2026-12-01
version: '1.0'
summary:
  - label: Responsable
    value: '{{owner.name}} · {{email}}'
  - label: Qué no hacemos
    value: '**No** hay cuentas, **no** subimos tus vídeos ni tus archivos, **no** vendemos datos y **no** tenemos servidores propios con datos personales.'
  - label: Qué datos se tratan
    value: 'En la versión gratuita, Google trata el identificador de publicidad, la IP y datos técnicos para mostrar anuncios. Con tu permiso, estadísticas de uso. Siempre, informes de fallos técnicos y los datos de compra que gestiona Google Play.'
  - label: Bases legales
    value: 'Tu **consentimiento** (anuncios personalizados y estadísticas), el **contrato** (Premium) y el **interés legítimo** (fallos y prevención del fraude).'
  - label: Destinatarios
    value: 'Google (AdMob, Firebase, Google Play) y GitHub (alojamiento de esta web). Transferencias a EE. UU. con el Marco de Privacidad de Datos y cláusulas tipo.'
  - label: Tus derechos
    value: 'Acceso, rectificación, supresión, oposición, limitación, portabilidad y retirar el consentimiento en **Ajustes → Opciones de privacidad** de cada app o escribiendo a {{email}}. Puedes reclamar ante la AEPD.'
  - label: Más información
    value: 'Sigue leyendo (segunda capa) o consulta [cómo eliminar tus datos](/eliminar-datos/).'
history:
  - version: '1.0'
    date: 2026-12-01
    changes: 'Publicación en kr4n30.tech. Una sola política para todas las apps y para la web, por capas y en español e inglés.'
---

## 1. Quién es el responsable

| Dato                             | Detalle                       |
| -------------------------------- | ----------------------------- |
| Responsable                      | {{owner.name}}                |
| NIF                              | {{owner.taxId}}               |
| Domicilio                        | {{owner.address}}             |
| Correo (también para privacidad) | [{{email}}](mailto:{{email}}) |

Esta política se aplica a las apps Android publicadas en Google Play con el nombre de desarrollador **kr4n30** (hoy, **Video to Frame** y **CheatBook**) y a esta web, {{domain}}. No hemos nombrado Delegado de Protección de Datos porque esta actividad no lo exige (art. 37 RGPD y art. 34 LOPDGDD).

## 2. Lo esencial: tus archivos no salen de tu móvil

- **No hay cuentas.** No te pedimos registrarte, ni tu nombre, ni tu correo para usar las apps.
- **Video to Frame procesa los vídeos solo en tu dispositivo.** Accede únicamente al vídeo que eliges con el selector de fotos del sistema (sin permiso para leer toda tu galería) y nunca lo sube a ningún servidor. Las capturas se guardan en el almacenamiento privado de la app y, solo si las exportas, en tu galería (`Pictures/VideoToFrame`).
- **CheatBook** guarda en tu móvil tus favoritos, tu progreso de coleccionables y tus marcas del mapa. No salen de tu dispositivo.
- **No tenemos servidores propios** con datos de usuarios. Los datos que se describen abajo los tratan los proveedores (sobre todo Google) que hacen funcionar los anuncios, las compras y las estadísticas.
- La copia de seguridad de Android puede incluir las preferencias de la app (por ejemplo, el tema o el estado Premium) si la tienes activada; Video to Frame excluye de ella tus capturas.

## 3. Qué datos se tratan, para qué y con qué base legal

| Tratamiento                                         | Datos                                                                                                                                            | Finalidad                                                                                             | Base legal                                                                                                                                                                                                   | Conservación                                                                                                    |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| **Anuncios** (solo versión gratuita) · Google AdMob | ID de publicidad, IP, ubicación aproximada derivada de la IP, datos técnicos del dispositivo, interacción con los anuncios, diagnósticos del SDK | Mostrar y medir anuncios, limitar su frecuencia, prevenir el fraude y, si lo aceptas, personalizarlos | **Consentimiento** (art. 6.1.a RGPD y art. 22.2 LSSI) para guardar o leer información en el dispositivo y para anuncios personalizados. Sin consentimiento, Google puede mostrar anuncios limitados (ver §5) | La que fija Google como responsable; consulta su política                                                       |
| **Consentimiento** · Google UMP (TCF v2.2)          | Tus elecciones (cadena TC) guardadas en el móvil                                                                                                 | Recordar y demostrar lo que has elegido                                                               | **Obligación legal** de poder demostrar el consentimiento (art. 6.1.c y 7.1 RGPD)                                                                                                                            | Hasta que lo cambies o borres los datos de la app                                                               |
| **Estadísticas de uso** · Firebase Analytics        | Eventos de uso (p. ej. captura, exportación, vista de Premium), ID de instancia de la app, modelo y versión del sistema, país aproximado         | Saber qué funciones se usan para mejorarlas                                                           | **Consentimiento** (art. 6.1.a RGPD). **Desactivado** hasta que aceptas                                                                                                                                      | 14 meses como máximo                                                                                            |
| **Informes de fallos** · Firebase Crashlytics       | Traza del fallo, modelo, versión del sistema y de la app, ID de instalación de Crashlytics                                                       | Detectar y corregir errores                                                                           | **Interés legítimo** en que la app funcione (art. 6.1.f RGPD). No incluye el ID de publicidad ni datos de uso                                                                                                | 90 días                                                                                                         |
| **Compras Premium** · Google Play Billing           | ID del producto, estado, número de pedido y token de la compra. **Nunca** tu tarjeta                                                             | Activar, mantener y restaurar Premium                                                                 | **Ejecución del contrato** (art. 6.1.b RGPD)                                                                                                                                                                 | Mientras dure Premium y los plazos legales (fiscales y de consumo)                                              |
| **Verificación de compras** · Play Integrity        | Veredicto de integridad del dispositivo y de la app, token de compra                                                                             | Evitar compras falsas                                                                                 | **Interés legítimo** en prevenir el fraude (art. 6.1.f RGPD)                                                                                                                                                 | Solo el tiempo de la comprobación. **Hoy no está activa**; si la activamos, actualizaremos esta política        |
| **Valoraciones** · Play In-App Review               | Lo gestiona Google Play; la app no recibe tu puntuación ni tu comentario                                                                         | Permitirte valorar la app sin salir de ella                                                           | **Interés legítimo** (art. 6.1.f RGPD); publicar la reseña es decisión tuya                                                                                                                                  | Según Google Play                                                                                               |
| **Contacto**                                        | Lo que nos escribas y tu correo                                                                                                                  | Responderte y atender tus derechos                                                                    | **Consentimiento** y, para los derechos, **obligación legal** (art. 6.1.a y 6.1.c RGPD)                                                                                                                      | Hasta resolver la consulta y, bloqueados, el plazo de prescripción de posibles responsabilidades (hasta 3 años) |
| **Esta web** · GitHub Pages                         | IP, fecha y hora, página pedida y navegador (registros del servidor)                                                                             | Servir la web y protegerla de abusos                                                                  | **Interés legítimo** en la seguridad (art. 6.1.f RGPD)                                                                                                                                                       | La que fija GitHub; consulta su declaración                                                                     |

La ponderación del **interés legítimo**: los informes de fallos y la prevención del fraude son necesarios para que la app funcione y sea segura, usan datos técnicos y seudónimos, no se usan para publicidad y su impacto en tu privacidad es mínimo. Aun así, puedes **oponerte** escribiéndonos (§9).

## 4. Permisos de las apps

| Permiso                                         | Para qué                                                                                 | Apps           |
| ----------------------------------------------- | ---------------------------------------------------------------------------------------- | -------------- |
| Internet y estado de la red                     | Anuncios, compras, estadísticas y, en CheatBook, descargar actualizaciones del contenido | Todas          |
| Facturación de Google Play (`BILLING`)          | Comprar y restaurar Premium                                                              | Todas          |
| ID de publicidad (`AD_ID`)                      | Solo para anuncios. Con Premium no se inicia AdMob                                       | Todas          |
| Notificaciones (`POST_NOTIFICATIONS`), opcional | Mostrar el progreso de las exportaciones. Si no lo concedes, la app funciona igual       | Video to Frame |

Las apps **no** piden permisos de ubicación, contactos, cámara, micrófono ni de acceso a toda tu galería.

## 5. Publicidad, consentimiento y perfilado

- **Primera vez:** en el Espacio Económico Europeo, el Reino Unido y Suiza verás el formulario de consentimiento de Google (UMP), certificado para el **IAB TCF v2.2**. Puedes **aceptar**, **rechazar** o **elegir** por finalidades y proveedores. Rechazar es tan fácil como aceptar.
- **Hasta que decides**, las estadísticas no se activan y la app aplica el Modo de consentimiento de Google en «denegado».
- **Si rechazas**, Google puede mostrarte **anuncios limitados**: no usan identificadores ni almacenamiento del dispositivo para fines publicitarios, aunque Google necesita tratar tu IP para entregarlos y prevenir el fraude.
- **Perfilado:** si aceptas los anuncios personalizados, Google y sus socios publicitarios pueden crear un perfil con tus intereses para elegir los anuncios. **Nosotros no creamos perfiles** ni tomamos decisiones automatizadas con efectos jurídicos sobre ti (art. 22 RGPD).
- **Cambiar tu elección:** en cualquier momento en **Ajustes → Opciones de privacidad** de cada app. Retirar el consentimiento no afecta a lo tratado antes.
- **ID de publicidad:** puedes eliminarlo o restablecerlo en **Ajustes de Android → Privacidad → Anuncios** (o **Google → Todos los servicios → Anuncios**, según el modelo).
- **Premium:** si compras Premium, la app no inicia AdMob y no se muestran anuncios.

## 6. Destinatarios y encargados

- **Google Ireland Limited** (Gordon House, Barrow Street, Dublín 4, Irlanda): AdMob y Google Play actúan como **responsables independientes** de sus tratamientos, según las [condiciones de protección de datos entre responsables de Google](https://business.safety.google/controllerterms/). Firebase actúa como **encargado** según sus [condiciones de tratamiento de datos](https://firebase.google.com/terms/data-processing-terms).
- **GitHub, Inc.** (88 Colin P. Kelly Jr. St., San Francisco, CA 94107, EE. UU.) aloja esta web en GitHub Pages y registra la IP de los visitantes por seguridad. Más información en la [declaración de privacidad de GitHub](https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement).
- Solo comunicaremos datos a autoridades cuando una ley nos obligue.

Más información: [cómo usa Google los datos de las apps de sus partners](https://policies.google.com/technologies/partner-sites), [publicidad de Google](https://policies.google.com/technologies/ads) y [privacidad de Firebase](https://firebase.google.com/support/privacy).

## 7. Transferencias internacionales

Google y GitHub pueden tratar datos en **EE. UU.** Ambos están adheridos al **Marco de Privacidad de Datos UE-EE. UU.**, que cuenta con una decisión de adecuación de la Comisión Europea (10 de julio de 2023, art. 45 RGPD). Además usan **cláusulas contractuales tipo** aprobadas por la Comisión (art. 46.2.c RGPD). El Tribunal General confirmó la validez del Marco en 2025; hay un recurso pendiente ante el Tribunal de Justicia de la UE (asunto C-703/25 P). Si cambia, actualizaremos esta política.

## 8. Menores

Las apps no están dirigidas a menores de **14 años**, la edad mínima para consentir el tratamiento de datos en España (art. 7 LOPDGDD). Si eres padre, madre o tutor y crees que un menor nos ha facilitado datos, escríbenos y los eliminaremos.

## 9. Tus derechos

Puedes ejercer los derechos de **acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad**, y **retirar tu consentimiento**, escribiendo a [{{email}}](mailto:{{email}}) con el asunto «Protección de datos». Es gratuito.

- Te responderemos en **un mes**, ampliable dos meses más si la solicitud es compleja; si es así, te lo diremos dentro del primer mes (art. 12.3 RGPD).
- Como no tenemos cuentas, para localizar datos que trata Google puede que te pidamos el identificador que muestra la app en **Ajustes → Opciones de privacidad**. No te pediremos más datos de los necesarios.
- Si crees que no hemos atendido bien tu solicitud, puedes reclamar ante la **Agencia Española de Protección de Datos** (C/ Jorge Juan 6, 28001 Madrid · [www.aepd.es](https://www.aepd.es)) o ante la autoridad de tu país.

Cómo borrar los datos paso a paso: [Eliminar datos](/eliminar-datos/).

## 10. Seguridad

Las comunicaciones de las apps con Google van cifradas (HTTPS/TLS) y esta web solo se sirve por HTTPS. Los archivos que creas con las apps se quedan en el almacenamiento privado de la app, protegido por Android, salvo que tú los exportes. Aplicamos el principio de mínimo dato: si una función no necesita un dato, no se recoge.

## 11. Enlaces a terceros

Las apps y esta web enlazan a servicios de terceros, como Google Play y, en CheatBook, recursos de la comunidad como mapas. Al abrirlos, sus responsables tratan tus datos con sus propias políticas, que te recomendamos leer.

## 12. Cambios en esta política

Si cambiamos esta política, actualizaremos la fecha y la versión de arriba y el historial de cambios. Si el cambio es importante o afecta a tu consentimiento, te lo indicaremos en la app y, si hace falta, te lo volveremos a pedir.
