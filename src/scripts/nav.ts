/**
 * Menú móvil basado en <details> (funciona sin JS). Con JS además se cierra
 * con Escape, al pulsar fuera o al elegir un enlace.
 */
export function initNav(): void {
  const menu = document.querySelector<HTMLDetailsElement>('[data-nav-menu]');
  if (!menu) return;
  const summary = menu.querySelector('summary');

  const close = (focusSummary = false): void => {
    if (!menu.open) return;
    menu.open = false;
    if (focusSummary) summary?.focus();
  };

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') close(true);
  });
  document.addEventListener('click', (event) => {
    if (event.target instanceof Node && !menu.contains(event.target)) close();
  });
  menu.addEventListener('click', (event) => {
    if (event.target instanceof HTMLAnchorElement) close();
  });
}
