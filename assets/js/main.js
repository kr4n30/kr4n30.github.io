// Punto de entrada: arranca cada módulo solo si su elemento existe en la página.
import { initTypewriter } from "./modules/typewriter.js";
import { initReveal } from "./modules/reveal.js";
import { initHeader } from "./modules/header.js";
import { initParallax } from "./modules/parallax.js";
import { initSpotlight } from "./modules/spotlight.js";
import { initTilt } from "./modules/tilt.js";
import { prefersReducedMotion } from "./modules/motion.js";

document.documentElement.classList.remove("no-js");

const reduced = prefersReducedMotion();
initHeader();
initReveal(reduced);
document.querySelectorAll("[data-typewriter]").forEach((el) => initTypewriter(el, reduced));
initParallax(document.querySelector("[data-parallax]"), reduced);
initSpotlight(reduced);
initTilt(reduced);
