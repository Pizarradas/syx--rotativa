// Rotativa · modo claro/oscuro. Sin preferencia guardada manda el sistema (prefers-color-scheme).
(() => {
  const raiz = document.documentElement;
  const leer = () => { try { return localStorage.getItem('rotativa-tema'); } catch { return null; } };
  const guardar = (v) => { try { localStorage.setItem('rotativa-tema', v); } catch { /* sin almacenamiento */ } };
  const guardado = leer();
  if (guardado === 'dark' || guardado === 'light') raiz.dataset.theme = guardado;
  const oscuroAhora = () => raiz.dataset.theme ? raiz.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  const boton = document.querySelector('[data-rotativa-tema]');
  if (!boton) return;
  const pintar = () => {
    const osc = oscuroAhora();
    boton.setAttribute('aria-pressed', String(osc));
    boton.setAttribute('aria-label', osc ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro');
  };
  boton.addEventListener('click', () => { const v = oscuroAhora() ? 'light' : 'dark'; raiz.dataset.theme = v; guardar(v); pintar(); });
  pintar();
})();
