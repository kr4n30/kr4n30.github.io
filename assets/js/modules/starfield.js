// Fondo de estrellas violetas que parpadean y suben muy despacio (canvas 2D).
const COLORS = ["167,139,250", "139,92,246", "196,181,253", "145,193,255"];

export function initStarfield(canvas, reduced) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  let stars = [];
  let width = 0;
  let height = 0;
  let frame = 0;

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const count = Math.round(Math.min(140, (width * height) / 9000));
    stars = Array.from({ length: count }, () => ({
      x: Math.random() * width,
      y: Math.random() * height,
      r: Math.random() * 1.6 + 0.4,
      speed: Math.random() * 0.12 + 0.02,
      phase: Math.random() * Math.PI * 2,
      color: COLORS[Math.floor(Math.random() * COLORS.length)],
    }));
  }

  function draw(time = 0) {
    ctx.clearRect(0, 0, width, height);
    for (const s of stars) {
      const alpha = 0.35 + 0.45 * Math.sin(time / 900 + s.phase) ** 2;
      ctx.beginPath();
      ctx.fillStyle = `rgba(${s.color},${alpha})`;
      ctx.shadowColor = `rgba(${s.color},${alpha})`;
      ctx.shadowBlur = s.r * 4;
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fill();
      if (!reduced) {
        s.y -= s.speed;
        if (s.y < -4) { s.y = height + 4; s.x = Math.random() * width; }
      }
    }
  }

  function loop(time) {
    draw(time);
    frame = requestAnimationFrame(loop);
  }

  resize();
  window.addEventListener("resize", resize, { passive: true });
  if (reduced) { draw(); return; }
  frame = requestAnimationFrame(loop);
  document.addEventListener("visibilitychange", () => {
    cancelAnimationFrame(frame);
    if (!document.hidden) frame = requestAnimationFrame(loop);
  });
}
