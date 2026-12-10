// Muestra con un fundido los elementos .reveal al entrar en pantalla.
// Dentro de un contenedor [data-stagger], cada hijo .reveal entra un poco después que el anterior.
const STAGGER_S = 0.09;

export function initReveal(reduced) {
  for (const group of document.querySelectorAll("[data-stagger]")) {
    [...group.querySelectorAll(":scope > .reveal")].forEach((el, i) => {
      if (!el.style.getPropertyValue("--delay")) el.style.setProperty("--delay", `${(i * STAGGER_S).toFixed(2)}s`);
    });
  }

  const items = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("is-visible"));
    return;
  }
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("is-visible");
      observer.unobserve(entry.target);
    }
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
  items.forEach((el) => observer.observe(el));
}
