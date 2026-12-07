// Punto de entrada: arranca cada módulo solo si su elemento existe en la página.
import { initStarfield } from "./modules/starfield.js";
import { initTypewriter } from "./modules/typewriter.js";
import { initReveal } from "./modules/reveal.js";
import { initHeader } from "./modules/header.js";
import { initParallax } from "./modules/parallax.js";
import { initLightbox } from "./modules/lightbox.js";
import { prefersReducedMotion } from "./modules/motion.js";

document.documentElement.classList.remove("no-js");

const reduced = prefersReducedMotion();
initHeader();
initReveal(reduced);
initStarfield(document.querySelector("[data-starfield]"), reduced);
document.querySelectorAll("[data-typewriter]").forEach((el) => initTypewriter(el, reduced));
initParallax(document.querySelector("[data-parallax]"), reduced);
initLightbox(document.querySelectorAll("[data-lightbox]"));
