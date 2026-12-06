// Abre las imágenes de la galería a pantalla completa en un <dialog> nativo.
export function initLightbox(triggers) {
  if (!triggers.length || typeof HTMLDialogElement !== "function") return;

  const dialog = document.createElement("dialog");
  dialog.className = "lightbox";
  dialog.innerHTML = `
    <button class="icon-btn" type="button" aria-label="Cerrar" autofocus>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
    </button>
    <img alt="">
    <p></p>`;
  document.body.append(dialog);
  const img = dialog.querySelector("img");
  const caption = dialog.querySelector("p");

  dialog.querySelector("button").addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });

  triggers.forEach((trigger) => {
    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      const thumb = trigger.querySelector("img");
      img.src = trigger.getAttribute("href") || thumb.src;
      img.alt = thumb.alt;
      caption.textContent = thumb.alt;
      dialog.showModal();
    });
  });
}
