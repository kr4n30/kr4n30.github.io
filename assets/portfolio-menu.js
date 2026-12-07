const portfolioMenu = document.querySelector('#portfolio-menu');
const projectsLink = portfolioMenu.querySelector('[href="#apps"]');

projectsLink.addEventListener('click', () => {
  portfolioMenu.open = false;
  document.querySelector('#apps').focus({ preventScroll: true });
});

portfolioMenu.addEventListener('keydown', event => {
  if (event.key === 'Escape' && portfolioMenu.open) {
    portfolioMenu.open = false;
    portfolioMenu.querySelector('summary').focus();
  }
});
