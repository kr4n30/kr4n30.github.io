/**
 * Botón de tema: sistema → claro → oscuro. Guarda la elección en localStorage
 * (clave «theme»), que es lo único que la web guarda en tu navegador.
 */
type ThemeChoice = 'system' | 'light' | 'dark';
const ORDER: ThemeChoice[] = ['system', 'light', 'dark'];
const STORAGE_KEY = 'theme';

const readChoice = (): ThemeChoice => {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    return stored === 'light' || stored === 'dark' ? stored : 'system';
  } catch {
    return 'system';
  }
};

const saveChoice = (choice: ThemeChoice): void => {
  try {
    if (choice === 'system') localStorage.removeItem(STORAGE_KEY);
    else localStorage.setItem(STORAGE_KEY, choice);
  } catch {
    /* Sin almacenamiento: el cambio dura hasta recargar. */
  }
};

function apply(choice: ThemeChoice, button: HTMLButtonElement): void {
  const root = document.documentElement;
  if (choice === 'system') root.removeAttribute('data-theme');
  else root.setAttribute('data-theme', choice);

  button.dataset['state'] = choice;
  const label = button.dataset[`label${choice[0]?.toUpperCase()}${choice.slice(1)}`];
  if (label) {
    button.setAttribute('aria-label', label);
    button.title = label;
  }
}

export function initTheme(): void {
  const button = document.querySelector<HTMLButtonElement>('[data-theme-toggle]');
  if (!button) return;
  apply(readChoice(), button);
  button.addEventListener('click', () => {
    const next = ORDER[(ORDER.indexOf(readChoice()) + 1) % ORDER.length] ?? 'system';
    saveChoice(next);
    apply(next, button);
  });
}
