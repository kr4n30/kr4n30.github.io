# Guía de despliegue: repositorio, GitHub Pages, dominio y DNS

Estado del dominio comprobado el 1-12-2026:

- `kr4n30.tech` usa los servidores DNS de **Cloudflare** (`ali.ns.cloudflare.com`, `harlan.ns.cloudflare.com`).
- El apex y `www` están **en modo proxy de Cloudflare** y apuntan a un **Cloudflare Tunnel caído** (la web responde `530`, error `1033`). Hay que sustituir esos registros por los de GitHub Pages.
- Hay un `TXT` `"v=spf1 include:mx.ovh.com -all"` (correo en OVH): **no lo toques**, ni los `MX` si los tienes.
- Hay un `TXT` `"1|www.kr4n30.tech"`, resto de una redirección web de OVH: se puede borrar.

## 1. Copia de seguridad y limpieza (hecho)

- Copia del estado anterior de `main` en la rama **`backup-web-antigua`** (commit `f79900c`), ya subida al remoto.
- No existía la rama `gh-pages`, así que no hay nada que borrar.
- El proyecto nuevo está en la rama de trabajo; para pasarlo a `main` sin reescribir el historial ni hacer _force push_:

```bash
git fetch origin
git switch main && git pull --ff-only
git merge --no-ff origin/<rama-de-trabajo> -m "feat: nueva web kr4n30.tech con Astro"
git push origin main
```

Si prefieres hacerlo tú desde cero en local:

```bash
git clone https://github.com/kr4n30/kr4n30.github.io.git && cd kr4n30.github.io
git branch backup-web-antigua origin/main && git push -u origin backup-web-antigua
git rm -r -q . && git clean -fdq          # borra todo menos .git
# copia aquí el proyecto nuevo
git add -A && git commit -m "feat: nueva web kr4n30.tech con Astro" && git push origin main
# (solo si existiera) git push origin --delete gh-pages
```

## 2. Verificar el dominio en tu cuenta (antes que nada)

Evita que otra cuenta de GitHub pueda «secuestrar» `kr4n30.tech` (o subdominios) si algún día queda sin usar.

1. GitHub → foto de perfil → **Settings → Pages** (de la cuenta, no del repositorio) → **Add a domain** → `kr4n30.tech`.
2. GitHub te da un registro `TXT` del estilo `_github-pages-challenge-kr4n30` con un valor aleatorio.
3. Créalo en Cloudflare (DNS → Add record → Type `TXT`, Name `_github-pages-challenge-kr4n30`, Content: el valor).
4. Comprueba y pulsa **Verify**:

```bash
dig +short TXT _github-pages-challenge-kr4n30.kr4n30.tech
```

Deja el registro TXT puesto para siempre: GitHub lo revisa periódicamente.

## 3. Origen de Pages: GitHub Actions

Repositorio → **Settings → Pages → Build and deployment → Source: «GitHub Actions»**. Hazlo **antes** del primer push a `main`, o el job de despliegue fallará.

Con «GitHub Actions» el archivo `CNAME` del artefacto **no** configura el dominio: el dominio se guarda en los ajustes (paso 5). `public/CNAME` se mantiene como documentación y por compatibilidad.

## 4. DNS en Cloudflare

En **DNS → Records**, borra los registros actuales de `kr4n30.tech` y `www` que apuntan al túnel (tipo `CNAME` a `*.cfargotunnel.com` o `A`/`AAAA` con nube naranja) y crea estos, todos con **Proxy status: DNS only (nube gris)**:

| Tipo  | Nombre                           | Contenido                   | Proxy    |
| ----- | -------------------------------- | --------------------------- | -------- |
| A     | `@`                              | `185.199.108.153`           | DNS only |
| A     | `@`                              | `185.199.109.153`           | DNS only |
| A     | `@`                              | `185.199.110.153`           | DNS only |
| A     | `@`                              | `185.199.111.153`           | DNS only |
| AAAA  | `@`                              | `2606:50c0:8000::153`       | DNS only |
| AAAA  | `@`                              | `2606:50c0:8001::153`       | DNS only |
| AAAA  | `@`                              | `2606:50c0:8002::153`       | DNS only |
| AAAA  | `@`                              | `2606:50c0:8003::153`       | DNS only |
| CNAME | `www`                            | `kr4n30.github.io`          | DNS only |
| CAA   | `@`                              | `0 issue "letsencrypt.org"` | —        |
| TXT   | `_github-pages-challenge-kr4n30` | (el del paso 2)             | —        |

- Las IP son las publicadas por GitHub en [Managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) (verificadas el 1-12-2026). Vuelve a comprobarlas allí si pasa mucho tiempo.
- **Nunca** uses comodines (`*.kr4n30.tech`) apuntando a GitHub: permitirían el secuestro de subdominios.
- El `CAA` solo permite a Let's Encrypt emitir certificados (es la CA que usa GitHub Pages). Si más adelante activas el proxy de Cloudflare (§8), Cloudflare añade sus propias CA o tendrás que añadirlas.
- Si usas DNSSEC en Cloudflare, actívalo también en el registrador (OVH) con el registro DS que te da Cloudflare.

## 5. Dominio propio y HTTPS

> **Antes de este paso**, despliega la web nueva al menos una vez **sin** dominio propio (se verá en `https://kr4n30.github.io`) y espera uno o dos días si puedes. La web antigua registraba un _service worker_ en `kr4n30.github.io`; la nueva publica un `sw.js` que lo desactiva y borra su caché. En cuanto pongas el dominio propio, GitHub redirige `kr4n30.github.io/sw.js` y los navegadores ya no podrían recibirlo.

1. Repositorio → **Settings → Pages → Custom domain** → `kr4n30.tech` → **Save**. GitHub comprueba el DNS («DNS check successful»).
2. Espera a que se emita el certificado (de minutos a 24 h; GitHub cubre `kr4n30.tech` y `www.kr4n30.tech`).
3. Marca **Enforce HTTPS**.

GitHub redirige `www.kr4n30.tech` → `kr4n30.tech` automáticamente porque el dominio configurado es el apex.

## 6. Primer despliegue (antes del paso 5)

Haz el merge a `main` (§1) o lanza **Actions → «Desplegar en GitHub Pages» → Run workflow**. El job `build` ejecuta toda la CI (lint, tipos, knip, build, tests con axe y Lighthouse) y solo si todo pasa sube `dist/` y lo despliega.

## 7. Comprobaciones

```bash
# DNS
dig +short kr4n30.tech A          # las 4 IP 185.199.10x.153
dig +short kr4n30.tech AAAA       # las 4 IP 2606:50c0:800x::153
dig +short www.kr4n30.tech CNAME  # kr4n30.github.io.
dig +short kr4n30.tech CAA        # 0 issue "letsencrypt.org"
# Windows: nslookup -type=A kr4n30.tech

# HTTPS, redirecciones y cabeceras
curl -sI http://kr4n30.tech/ | grep -iE '^(HTTP|location)'          # 301 → https://kr4n30.tech/
curl -sI https://www.kr4n30.tech/ | grep -iE '^(HTTP|location)'     # 301 → https://kr4n30.tech/
curl -sI https://kr4n30.tech/ | grep -iE '^(HTTP|strict-transport)' # 200 y HSTS
curl -sI https://kr4n30.tech/privacidad | grep -iE '^(HTTP|location)' # 301 → /privacidad/

# Archivos que leen Google y AdMob
curl -sI https://kr4n30.tech/app-ads.txt | grep -iE '^(HTTP|content-type)'  # 200, text/plain
curl -s  https://kr4n30.tech/app-ads.txt
curl -s  https://kr4n30.tech/.well-known/security.txt
curl -s  -o /dev/null -w '%{http_code}\n' https://kr4n30.tech/no-existe/      # 404
```

## Seguridad

### Qué cubre GitHub Pages

- **HTTPS forzado** y redirección de HTTP (con «Enforce HTTPS»).
- **HSTS**: GitHub envía `Strict-Transport-Security` (en `kr4n30.github.io` se ha medido `max-age=31556952`). Compruébalo en tu dominio con `curl -sI`.
- Certificados de Let's Encrypt renovados automáticamente.

### Qué cubre la web por sí misma

- **CSP** en `<meta http-equiv>`: `default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests`. Sin `'unsafe-inline'`: Astro emite CSS y JS como archivos externos y un test lo verifica en cada build.
- `Referrer-Policy` mediante `<meta name="referrer" content="strict-origin-when-cross-origin">`.
- Enlaces externos con `rel="noopener noreferrer"`, sin formularios, sin cookies, sin terceros y `localStorage` solo para el tema.
- `/.well-known/security.txt` (RFC 9116), con `Expires` renovado en cada despliegue (180 días).

### Qué NO se puede cubrir en Pages (no admite cabeceras propias)

| Protección                                           | Por qué no                                                              | Riesgo en esta web                                                  |
| ---------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `frame-ancestors` / `X-Frame-Options` (clickjacking) | `frame-ancestors` se ignora en `<meta>` y XFO solo existe como cabecera | Bajo: no hay formularios, sesiones ni acciones que engañar a pulsar |
| `report-uri` / `report-to`                           | Se ignoran en `<meta>`                                                  | Sin informes de violaciones de CSP                                  |
| `sandbox`                                            | No se admite en `<meta>`                                                | No aplica                                                           |
| `Permissions-Policy`                                 | Solo cabecera                                                           | Bajo: la web no usa cámara, micrófono, ubicación, etc.              |
| `X-Content-Type-Options: nosniff`                    | Solo cabecera                                                           | Bajo: GitHub sirve tipos MIME correctos                             |
| `COOP` / `CORP` / `COEP`                             | Solo cabecera                                                           | Bajo: no hay datos sensibles que aislar                             |
| HSTS `preload` propio (`includeSubDomains; preload`) | No se controla la cabecera                                              | Bajo; si lo quieres, usa Cloudflare (§8)                            |

GitHub además envía `Access-Control-Allow-Origin: *`; no es un problema porque no hay contenido privado.

**Medición:** tras desplegar, analiza `kr4n30.tech` en [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) y en [securityheaders.com](https://securityheaders.com). Espera una nota **baja en securityheaders.com** (solo mira cabeceras y no ve la CSP en `<meta>`) y una nota **intermedia en Observatory** (sí tiene en cuenta la CSP en `<meta>`, pero penaliza la falta de `X-Frame-Options`/`frame-ancestors` y `nosniff`). Es un límite de GitHub Pages, no un fallo de la web. Con Cloudflare (§8) ambas pueden llegar a A/A+.

## 8. Opcional: Cloudflare en modo proxy

No es necesario. Ventaja: cabeceras de seguridad completas. Inconveniente: Cloudflare ve la IP de los visitantes (hay que añadirlo como encargado en la política de privacidad) y la renovación del certificado de GitHub puede fallar porque GitHub deja de ver sus propias IP.

1. Primero deja todo funcionando con **DNS only** y «Enforce HTTPS» activo.
2. Cloudflare → **SSL/TLS → Overview → Full (strict)**. **Edge Certificates → Always Use HTTPS: On**, **Minimum TLS 1.2**.
3. Cambia los registros `A`, `AAAA` y `www` a **Proxied** (nube naranja).
4. **Rules → Transform Rules → Modify Response Header** → regla «Cabeceras de seguridad» para _All incoming requests_ con _Set static_:
   - `Strict-Transport-Security: max-age=63072000; includeSubDomains; preload`
   - `X-Frame-Options: DENY`
   - `X-Content-Type-Options: nosniff`
   - `Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()`
   - `Cross-Origin-Opener-Policy: same-origin`
   - `Cross-Origin-Resource-Policy: same-origin`
   - `Content-Security-Policy: frame-ancestors 'none'` (se suma a la de `<meta>`)
5. Añade en la política de privacidad (§6 Destinatarios) a Cloudflare, Inc. como encargado (adherido al Marco de Privacidad de Datos).
6. Vigila el certificado de origen: si GitHub no puede renovarlo, con _Full (strict)_ la web dejará de cargar. Si ocurre, vuelve a DNS only, deja que GitHub renueve y vuelve a activar el proxy.

## 9. Ajustes recomendados del repositorio

- **Settings → Branches → Add rule** (o _Rulesets_) para `main`: requerir PR, requerir el check «Verificar y construir», bloquear _force push_ y borrado.
- **Settings → Code security**: _Dependabot alerts_ y _security updates_, _Secret scanning_ y _Push protection_, _CodeQL_ (ya hay workflow).
- **Settings → Actions → General**: _Workflow permissions: Read repository contents_ y no permitir que Actions cree o apruebe PR.
- **Settings → Environments → github-pages**: limita el despliegue a la rama `main`.
- Cuenta: 2FA activado (llave de seguridad o app TOTP).
