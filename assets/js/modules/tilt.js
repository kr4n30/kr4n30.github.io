// Inclinación 3D ligera de las tarjetas [data-tilt] según la posición del ratón (pone --rx/--ry).
const MAX_DEG = 5;

export function initTilt(reduced) {
  if (reduced || !window.matchMedia("(pointer: fine)").matches) return;
  for (const el of document.querySelectorAll("[data-tilt]")) {
    let raf = 0;
    el.addEventListener("pointermove", (e) => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty("--rx", `${(-y * MAX_DEG).toFixed(2)}deg`);
        el.style.setProperty("--ry", `${(x * MAX_DEG).toFixed(2)}deg`);
      });
    }, { passive: true });
    el.addEventListener("pointerleave", () => {
      cancelAnimationFrame(raf);
      el.style.removeProperty("--rx");
      el.style.removeProperty("--ry");
    });
  }
}
