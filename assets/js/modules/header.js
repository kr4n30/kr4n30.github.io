// Cabecera: fondo de cristal al hacer scroll y menú desplegable en móvil
// (con el foco dentro del menú mientras está abierto y vuelta al botón al cerrarlo).
export function initHeader() {
  const header = document.querySelector(".site-header");
  if (!header) return;
  const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  const button = header.querySelector(".menu-btn");
  const nav = document.getElementById("nav");
  if (!button || !nav) return;
  const isOpen = () => button.getAttribute("aria-expanded") === "true";
  const setOpen = (open, { restoreFocus = false } = {}) => {
    nav.classList.toggle("is-open", open);
    button.setAttribute("aria-expanded", String(open));
    if (open) nav.querySelector("a")?.focus();
    else if (restoreFocus) button.focus();
  };
  button.addEventListener("click", () => setOpen(!isOpen()));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) setOpen(false); });
  document.addEventListener("keydown", (e) => {
    if (!isOpen()) return;
    if (e.key === "Escape") { setOpen(false, { restoreFocus: true }); return; }
    if (e.key !== "Tab") return;
    // Ciclo de foco entre el botón del menú y los enlaces.
    const focusables = [button, ...nav.querySelectorAll("a")];
    const first = focusables[0];
    const last = focusables[focusables.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  window.matchMedia("(min-width: 821px)").addEventListener("change", (e) => { if (e.matches) setOpen(false); });
}
