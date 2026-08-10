document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('form');
  if (form) {
    form.addEventListener('submit', () => {
      form.querySelector('button').textContent = 'Generating...';
    });
  }
});
