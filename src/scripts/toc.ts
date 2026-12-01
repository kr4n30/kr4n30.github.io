/**
 * Páginas legales: resalta en el índice la sección visible (scroll-spy) y
 * añade a cada sección un botón «copiar enlace». Sin JS el índice y las anclas
 * siguen funcionando.
 */
function initScrollSpy(): void {
  const links = [...document.querySelectorAll<HTMLAnchorElement>('[data-toc] a[href^="#"]')];
  if (links.length === 0 || !('IntersectionObserver' in window)) return;

  const byId = new Map<string, HTMLAnchorElement[]>();
  for (const link of links) {
    const id = decodeURIComponent(link.hash.slice(1));
    byId.set(id, [...(byId.get(id) ?? []), link]);
  }

  const visible = new Set<string>();
  const order = [...byId.keys()];
  const update = (): void => {
    const current = order.find((id) => visible.has(id));
    for (const [id, anchors] of byId) {
      for (const anchor of anchors) {
        if (id === current) anchor.setAttribute('aria-current', 'true');
        else anchor.removeAttribute('aria-current');
      }
    }
  };

  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) visible.add(entry.target.id);
        else visible.delete(entry.target.id);
      }
      update();
    },
    { rootMargin: '-80px 0px -55% 0px' },
  );

  for (const id of order) {
    const heading = document.getElementById(id);
    if (heading) observer.observe(heading);
  }
}

let toastTimer: number | undefined;
/** Región viva creada al iniciar (vacía), para que los lectores de pantalla anuncien los cambios. */
function ensureToast(): HTMLElement {
  let node = document.querySelector<HTMLElement>('[data-toast]');
  if (!node) {
    node = document.createElement('p');
    node.className = 'toast';
    node.dataset['toast'] = '';
    node.setAttribute('role', 'status');
    document.body.append(node);
  }
  return node;
}

function toast(message: string): void {
  const node = ensureToast();
  node.textContent = message;
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => {
    node.textContent = '';
  }, 2000);
}

function initCopyLinks(): void {
  const template = document.querySelector<HTMLTemplateElement>('[data-copy-template]');
  if (!template || !navigator.clipboard) return;
  const copied = template.dataset['copied'] ?? '';
  ensureToast();

  for (const heading of document.querySelectorAll<HTMLHeadingElement>('.legal-section > h2[id]')) {
    const button = template.content.firstElementChild?.cloneNode(true);
    if (!(button instanceof HTMLButtonElement)) continue;
    const title = heading.firstChild?.textContent?.trim() ?? '';
    button.setAttribute('aria-label', `${button.getAttribute('aria-label') ?? ''}: ${title}`);
    button.addEventListener('click', () => {
      const url = new URL(`#${heading.id}`, window.location.href).href;
      navigator.clipboard.writeText(url).then(
        () => {
          toast(copied);
        },
        () => {
          window.location.hash = heading.id;
        },
      );
    });
    heading.append(button);
  }
}

export function initToc(): void {
  initScrollSpy();
  initCopyLinks();
}
