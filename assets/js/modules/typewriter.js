// Escribe y borra por turnos las palabras de data-words (separadas por «|»).
const TYPE_MS = 85;
const ERASE_MS = 45;
const HOLD_MS = 1800;

export function initTypewriter(el, reduced) {
  const words = (el.dataset.words || "").split("|").map((w) => w.trim()).filter(Boolean);
  const target = el.querySelector(".typed");
  if (!target || words.length === 0) return;
  target.textContent = words[0];
  if (reduced || words.length === 1) return;

  let index = 0;
  let length = words[0].length;
  let step = -1; // -1 borra, +1 escribe

  function tick() {
    length += step;
    target.textContent = words[index].slice(0, length);
    let delay = step < 0 ? ERASE_MS : TYPE_MS;
    if (step < 0 && length === 0) {
      index = (index + 1) % words.length;
      step = 1;
    } else if (step > 0 && length === words[index].length) {
      step = -1;
      delay = HOLD_MS;
    }
    setTimeout(tick, delay);
  }
  setTimeout(tick, HOLD_MS);
}
