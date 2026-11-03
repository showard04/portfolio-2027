const entrance = document.querySelector('.enter-button');
const welcome = document.querySelector('.welcome');
let leaving = false;

if (entrance && welcome) {
  entrance.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    event.preventDefault();
    if (leaving) return;
    leaving = true;
    welcome.classList.add('is-leaving');
    window.setTimeout(() => window.location.assign(entrance.href), 220);
  });
  window.addEventListener('pageshow', () => {
    leaving = false;
    welcome.classList.remove('is-leaving');
  });
}
