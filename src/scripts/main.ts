import { initNav } from './nav';
import { initTheme } from './theme';
import { initToc } from './toc';

// Un único módulo diferido (type="module"): no bloquea el renderizado.
initTheme();
initNav();
if (document.querySelector('[data-toc]')) initToc();
