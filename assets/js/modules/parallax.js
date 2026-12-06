// Las tarjetas flotantes siguen un poco al ratón; cada una con su profundidad (data-depth).
export function initParallax(scene, reduced) {
  if (!scene || reduced || !window.matchMedia("(pointer: fine)").matches) return;
  const layers = [...scene.querySelectorAll("[data-depth]")];
  let raf = 0;
  window.addEventListener("pointermove", (e) => {
    const x = e.clientX / window.innerWidth - 0.5;
    const y = e.clientY / window.innerHeight - 0.5;
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(() => {
      for (const el of layers) {
        const d = Number(el.dataset.depth) || 10;
        el.style.transform = `translate3d(${(-x * d).toFixed(1)}px, ${(-y * d).toFixed(1)}px, 0)`;
      }
    });
  }, { passive: true });
}
