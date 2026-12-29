const still = window.matchMedia('(prefers-reduced-motion: reduce)');

// Animate the dialog from the clicked object's position up to its full size
function zoomFrames(from, dialog) {
  const a = from.getBoundingClientRect();
  const b = dialog.getBoundingClientRect();
  const x = a.left + a.width / 2 - (b.left + b.width / 2);
  const y = a.top + a.height / 2 - (b.top + b.height / 2);
  return [
    { transform: `translate(${x}px, ${y}px) scale(${a.width / b.width})`, opacity: 0 },
    { transform: 'none', opacity: 1 },
  ];
}

for (const name of ['laptop', 'mailbox']) {
  const thing = document.querySelector(`.thing-${name}`);
  const dialog = document.querySelector(`#scene-${name}`);
  const icon = thing.querySelector('svg');
  let closing = false;

  thing.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return; // open in new tab still works
    event.preventDefault();
    dialog.showModal();
    if (!still.matches) dialog.animate(zoomFrames(icon, dialog), { duration: 450, easing: 'ease-in-out' });
  });

  const close = async () => {
    if (closing) return;
    closing = true;
    if (!still.matches) {
      await dialog.animate(zoomFrames(icon, dialog), { duration: 300, easing: 'ease-in', direction: 'reverse' }).finished;
    }
    dialog.close();
    closing = false;
  };
  dialog.querySelector('.scene-close').addEventListener('click', close);
  dialog.addEventListener('cancel', event => { event.preventDefault(); close(); }); // Esc key
  dialog.addEventListener('click', event => { if (event.target === dialog) close(); }); // click outside
}

// Laptop: switch between the folder list and one project
const files = document.querySelector('.files');
document.querySelectorAll('.file').forEach(file => file.addEventListener('click', () => {
  const view = document.getElementById(file.dataset.open);
  files.hidden = true;
  view.hidden = false;
  view.querySelector('h3').focus();
  view.querySelector('.screen-back').onclick = () => {
    view.hidden = true;
    files.hidden = false;
    file.focus();
  };
}));

// Mailbox: copy the email address
document.querySelectorAll('.copy').forEach(button => button.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(button.dataset.copy);
    button.textContent = 'Copied!';
  } catch {
    button.textContent = 'Select the address above';
  }
  setTimeout(() => { button.textContent = 'Copy'; }, 1800);
}));

