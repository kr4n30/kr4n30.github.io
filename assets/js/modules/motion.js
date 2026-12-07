// Respeta la preferencia del sistema «reducir movimiento».
export function prefersReducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}
