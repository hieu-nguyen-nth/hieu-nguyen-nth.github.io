/* A reading preference shared by the homepage, resume, and full stories. */
(() => {
  const root = document.documentElement;
  let current = 'dark';
  try {
    const saved = localStorage.getItem('hieu-reading-theme');
    if (saved === 'light' || saved === 'dark') current = saved;
  } catch { /* The site still works when storage is unavailable. */ }
  root.dataset.theme = current;
  function update() {
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', current === 'dark' ? '#1b1a18' : '#faf9f5');
    document.querySelectorAll('[data-theme-toggle]').forEach(button => {
      const next = current === 'dark' ? 'light' : 'dark';
      button.hidden = false;
      button.setAttribute('aria-label', `Switch to ${next} theme`);
      button.querySelector('[data-theme-label]').textContent = next === 'light' ? 'Light' : 'Dark';
      button.querySelector('.theme-symbol').textContent = next === 'light' ? '☀' : '☾';
    });
  }
  document.addEventListener('DOMContentLoaded', () => {
    update();
    document.querySelectorAll('[data-theme-toggle]').forEach(button => button.addEventListener('click', () => {
      current = current === 'dark' ? 'light' : 'dark';
      root.dataset.theme = current;
      try { localStorage.setItem('hieu-reading-theme', current); } catch { /* Optional preference. */ }
      update();
    }));
  });
})();
