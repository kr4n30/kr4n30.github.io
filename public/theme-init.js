/*
 * Se carga en <head> de forma síncrona (≈300 bytes) para aplicar el tema guardado
 * antes del primer pintado y evitar el parpadeo. Es un archivo externo: la CSP
 * no necesita 'unsafe-inline'. localStorage solo guarda «theme» (light|dark).
 */
(function () {
  var root = document.documentElement;
  root.classList.add('js');
  try {
    var theme = localStorage.getItem('theme');
    if (theme === 'light' || theme === 'dark') root.setAttribute('data-theme', theme);
  } catch (error) {
    /* Almacenamiento bloqueado: se usa el tema del sistema. */
  }
})();
