// "Enter my world": a circle opens from the click and reveals the next page
const entrance = document.querySelector('.enter-button');

if (entrance) {
  entrance.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    // Keyboard clicks have no pointer position, so use the button's center
    const box = entrance.getBoundingClientRect();
    const x = event.clientX || box.left + box.width / 2;
    const y = event.clientY || box.top + box.height / 2;
    sessionStorage.setItem('reveal', `${x},${y}`);

    // Newer browsers animate between the two pages themselves (see world.html)
    if ('PageRevealEvent' in window) return;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    // Older browsers: grow a circle over this page, then load the next one
    event.preventDefault();
    const circle = document.createElement('div');
    circle.className = 'circle-cover';
    circle.style.setProperty('--ox', `${x}px`);
    circle.style.setProperty('--oy', `${y}px`);
    document.body.append(circle);
    circle.addEventListener('animationend', () => window.location.assign(entrance.href));
  });
  // Remove the circle if the visitor comes back with the Back button
  window.addEventListener('pageshow', () => document.querySelector('.circle-cover')?.remove());
}
