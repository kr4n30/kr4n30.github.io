// Foco de luz que sigue al cursor dentro de los elementos [data-spotlight] (pone --mx/--my).
export function initSpotlight(reduced) {
  if (reduced || !window.matchMedia("(pointer: fine)").matches) return;
  document.addEventListener("pointermove", (e) => {
    const el = e.target.closest?.("[data-spotlight]");
    if (!el) return;
    const r = el.getBoundingClientRect();
    el.style.setProperty("--mx", `${e.clientX - r.left}px`);
    el.style.setProperty("--my", `${e.clientY - r.top}px`);
  }, { passive: true });
}
