const projects = {
  greenlens: { tag: 'SUSTAINABILITY / JULY 2025', title: 'Greenlens', paragraphs: ['An interactive web app that makes environmental risks easier to see—and gives people a starting point for advocacy.', 'Working with fellow Microsoft interns, I helped create a color-coded map that highlights environmental risks and dangers. Our team earned 3rd place among 20 international teams in the Environmental Sustainability Challenge at Microsoft’s inaugural Global Intern Hackathon.'] },
  minecraft: { tag: 'AI & FRONTEND / JANUARY–APRIL 2025', title: 'Minecraft Clip Summarizer', paragraphs: ['An AI-powered web app that summarizes Minecraft gameplay.', 'I led frontend development with HTML and CSS, building a user-friendly experience. I collaborated with other engineering students to integrate Transformers and Video LLaVA models into the application.'] },
  research: { tag: 'GENENTECH / SUMMER 2023', title: 'Who gets left out of healthcare AI?', paragraphs: ['As a Genentech AI Research Fellow, I authored “Identifying Bias in AI Through Healthcare Data Set Assessment,” examining skin-type bias in clinical image-based AI models for skin cancer diagnosis.', 'I developed and evaluated a CNN image classifier using transfer learning, Python, and machine learning libraries, assessing performance with AUC-ROC curves and confusion matrices.'] }
};
const dialog = document.querySelector('#project-dialog');
document.querySelectorAll('[data-project]').forEach(button => button.addEventListener('click', () => {
  const project = projects[button.dataset.project];
  document.querySelector('#dialog-tag').textContent = project.tag;
  document.querySelector('#dialog-title').textContent = project.title;
  document.querySelector('#dialog-body').replaceChildren(...project.paragraphs.map(text => { const p = document.createElement('p'); p.textContent = text; return p; }));
  dialog.showModal();
}));
document.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { const rect = dialog.getBoundingClientRect(); if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close(); });
