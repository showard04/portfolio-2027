const calm = window.matchMedia('(prefers-reduced-motion: reduce)');

// Dog: each click shows the next line and replays the hop
const dogButton = document.querySelector('.dog-button');
if (dogButton) {
  const lines = ['woof!', 'arf!', '*tail wags*'];
  const bubble = dogButton.querySelector('.woof');
  let clicks = 0;
  let timer;
  dogButton.addEventListener('click', () => {
    bubble.textContent = lines[clicks++ % lines.length];
    dogButton.classList.remove('is-petted');
    void dogButton.offsetWidth; // forces a reflow so the animation can restart
    dogButton.classList.add('is-petted');
    clearTimeout(timer);
    timer = setTimeout(() => { bubble.textContent = ''; }, 1200);
  });
}

const card = document.querySelector('.welcome-layout > .profile-card');
if (card) {
  const flipButton = card.querySelector('.flip-button');
  let turning = false;

  // Tilt: cursor position from the card's center (-0.5 to 0.5) becomes an angle
  card.addEventListener('pointermove', event => {
    if (event.pointerType !== 'mouse' || calm.matches || turning) return;
    const box = card.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width - 0.5;
    const y = (event.clientY - box.top) / box.height - 0.5;
    card.style.setProperty('--ry', `${x * 10}deg`);
    card.style.setProperty('--rx', `${-y * 10}deg`);
  });
  card.addEventListener('pointerleave', () => {
    card.style.removeProperty('--rx');
    card.style.removeProperty('--ry');
  });

  const swap = () => {
    // Keep the front's height so the page doesn't jump
    if (!card.classList.contains('is-flipped')) card.style.minHeight = `${card.offsetHeight}px`;
    const flipped = card.classList.toggle('is-flipped');
    if (!flipped) card.style.minHeight = '';
    flipButton.setAttribute('aria-pressed', String(flipped));
  };

  // Flip: turn edge-on, swap the content while it can't be seen, turn back
  card.addEventListener('click', event => {
    if (event.target.closest('a') || turning) return; // links still work
    if (calm.matches) return swap();
    turning = true;
    card.style.setProperty('--flip', '90deg');
    setTimeout(() => {
      swap();
      card.style.transition = 'none';
      card.style.setProperty('--flip', '-90deg');
      void card.offsetWidth;
      card.style.transition = '';
      card.style.removeProperty('--flip');
      turning = false;
    }, 180);
  });
}
