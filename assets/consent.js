/* Aviso de cookies y Firebase Analytics (Google Analytics 4).
   Analytics solo se carga si el visitante pulsa «Aceptar». La elección se guarda
   en localStorage (almacenamiento técnico necesario, no necesita consentimiento).
   Cualquier enlace con data-cookie-settings vuelve a abrir el aviso. */
(() => {
  const KEY = "kr4n30-cookies";          // "granted" | "denied"
  const SDK = "https://www.gstatic.com/firebasejs/13.4.0/";
  const firebaseConfig = {
    apiKey: "AIzaSyBTmwxPIAPqsFPGTrF37nCxZ8NFE2pxGKQ",
    authDomain: "vandalz.firebaseapp.com",
    projectId: "vandalz",
    storageBucket: "vandalz.firebasestorage.app",
    messagingSenderId: "709101583755",
    appId: "1:709101583755:web:2934d67a93fd48392f438e",
    measurementId: "G-W7XNDQYQ3J",
  };

  const en = document.documentElement.lang === "en";
  const T = en ? {
    title: "Cookies",
    text: "We would like to use Google Analytics cookies to count visits and see which pages are read. They are only set if you accept. You can change your choice at any time from «Cookies» at the bottom of the page.",
    more: "More information", accept: "Accept", reject: "Reject",
    link: "/en/aviso-legal/#s5",
  } : {
    title: "Cookies",
    text: "Nos gustaría usar cookies de Google Analytics para contar las visitas y saber qué páginas se leen. Solo se instalan si aceptas. Puedes cambiar tu elección cuando quieras desde «Cookies», al pie de la página.",
    more: "Más información", accept: "Aceptar", reject: "Rechazar",
    link: "/aviso-legal/#s5",
  };

  const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const save = (value) => { try { localStorage.setItem(KEY, value); } catch {} };

  let loaded = false;
  async function loadAnalytics() {
    if (loaded) return;
    loaded = true;
    try {
      const { initializeApp } = await import(SDK + "firebase-app.js");
      const { getAnalytics, isSupported } = await import(SDK + "firebase-analytics.js");
      if (await isSupported()) getAnalytics(initializeApp(firebaseConfig));
    } catch (error) {
      console.warn("Analytics no disponible", error);
    }
  }

  // Borra las cookies de Google Analytics (_ga, _ga_XXXX) al retirar el consentimiento.
  function clearAnalyticsCookies() {
    const host = location.hostname;
    for (const pair of document.cookie.split(";")) {
      const name = pair.split("=")[0].trim();
      if (!name.startsWith("_ga")) continue;
      for (const domain of ["", host, "." + host]) {
        document.cookie = `${name}=; Max-Age=0; path=/${domain ? "; domain=" + domain : ""}`;
      }
    }
  }

  function style() {
    if (document.getElementById("cookie-style")) return;
    const css = document.createElement("style");
    css.id = "cookie-style";
    css.textContent = `
.cookie-banner{position:fixed;left:16px;right:16px;bottom:16px;z-index:100;max-width:560px;margin:0 auto;padding:18px 20px;border-radius:var(--r-card,20px);background:rgba(14,17,23,.92);border:1px solid var(--glass-edge,rgba(74,81,96,.62));backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);box-shadow:0 12px 40px rgba(0,0,0,.5);color:var(--on-surface,#F7F9FC);font:inherit;line-height:1.5}
.cookie-banner h2{font-size:1.05rem;margin:0 0 6px}
.cookie-banner p{font-size:.92rem;color:var(--on-surface-variant,#D0D8E3);margin:0}
.cookie-banner .cookie-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.cookie-banner .cookie-actions .btn{flex:1 1 120px;justify-content:center;cursor:pointer;font-family:inherit}`;
    document.head.appendChild(css);
  }

  function showBanner() {
    if (document.querySelector(".cookie-banner")) return;
    style();
    const box = document.createElement("section");
    box.className = "cookie-banner";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-labelledby", "cookie-title");
    box.innerHTML = `<h2 id="cookie-title">${T.title}</h2>
<p>${T.text} <a href="${T.link}">${T.more}</a>.</p>
<div class="cookie-actions">
  <button type="button" class="btn sm" data-choice="denied">${T.reject}</button>
  <button type="button" class="btn sm primary" data-choice="granted">${T.accept}</button>
</div>`;
    box.addEventListener("click", (event) => {
      const choice = event.target.closest("[data-choice]")?.dataset.choice;
      if (!choice) return;
      const before = read();
      save(choice);
      box.remove();
      if (choice === "granted") loadAnalytics();
      else if (before === "granted" || loaded) {
        clearAnalyticsCookies();
        location.reload();   // descarga Analytics de la página
      }
    });
    document.body.appendChild(box);
    box.querySelector('[data-choice="granted"]').focus({ preventScroll: true });
  }

  document.addEventListener("click", (event) => {
    if (!event.target.closest("[data-cookie-settings]")) return;
    event.preventDefault();
    showBanner();
  });

  const choice = read();
  if (choice === "granted") loadAnalytics();
  else if (choice !== "denied") showBanner();
})();
