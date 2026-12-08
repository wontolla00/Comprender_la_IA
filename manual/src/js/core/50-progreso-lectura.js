
// Progress bar
window.addEventListener('scroll', () => {
  const el = document.documentElement;
  document.getElementById('prog-fill').style.width =
    (el.scrollTop / (el.scrollHeight - el.clientHeight) * 100) + '%';
});
// Dark mode toggle
document.querySelectorAll('.topbar button:not(.modo-btn)').forEach(btn => {
  btn.addEventListener('click', () => {
    document.body.classList.toggle('dark');
    if (window.ManualAlmacen) ManualAlmacen.set('tema', document.body.classList.contains('dark') ? 'oscuro' : 'claro');
  });
});
// Checklist
document.addEventListener('click', e => {
  if (e.target.classList.contains('check-box')) {
    e.target.classList.toggle('checked');
    e.target.textContent = e.target.classList.contains('checked') ? '✓' : '';
    guardarChecklists();
  }
});
document.addEventListener('change', e => {
  if (e.target.matches && e.target.matches('input[type="checkbox"][id]')) guardarChecklists();
});

// F4 · Persistencia de checklists: casillas con id (por id) y .check-box (por orden + texto cercano)
function claveCheckBox(el, i) {
  return i + ':' + (el.parentElement ? el.parentElement.textContent.replace(/\s+/g, ' ').trim().slice(0, 30) : '');
}
function guardarChecklists() {
  if (!window.ManualAlmacen) return;
  const marcadas = {};
  document.querySelectorAll('input[type="checkbox"][id]').forEach(c => { if (c.checked) marcadas[c.id] = 1; });
  document.querySelectorAll('.check-box').forEach((c, i) => { if (c.classList.contains('checked')) marcadas['cb:' + claveCheckBox(c, i)] = 1; });
  ManualAlmacen.set('checklists', marcadas);
}
function restaurarChecklists() {
  if (!window.ManualAlmacen) return;
  const marcadas = ManualAlmacen.get('checklists', {});
  document.querySelectorAll('input[type="checkbox"][id]').forEach(c => {
    if (marcadas[c.id] && !c.checked) { c.checked = true; c.dispatchEvent(new Event('change', { bubbles: true })); }
  });
  document.querySelectorAll('.check-box').forEach((c, i) => {
    if (marcadas['cb:' + claveCheckBox(c, i)]) { c.classList.add('checked'); c.textContent = '✓'; }
  });
}
document.addEventListener('DOMContentLoaded', restaurarChecklists);

// F4 · Progreso de lectura por capítulo: {capituloId: % máximo alcanzado}
const capitulos = () => [...document.querySelectorAll('.chapter-header[id]')];
function actualizarEstadoProgreso() {
  const est = document.getElementById('progreso-estado');
  if (!est) return;
  if (!window.ManualAlmacen || !ManualAlmacen.disponible) { est.textContent = 'Este navegador no permite guardar tu progreso.'; return; }
  const n = Object.keys(ManualAlmacen.get('progreso', {})).length;
  est.textContent = 'Progreso guardado en este navegador: ' + n + ' de ' + capitulos().length + ' capítulos con lectura registrada.';
}
let progresoPendiente = null;
function registrarProgreso() {
  if (!window.ManualAlmacen || !ManualAlmacen.disponible) return;
  const caps = capitulos(); const y = window.scrollY + 120; let idx = -1;
  const tops = caps.map(c => c.getBoundingClientRect().top + window.scrollY);
  tops.forEach((t, i) => { if (t <= y) idx = i; });
  if (idx < 0) return;
  const fin = idx + 1 < caps.length ? tops[idx + 1] : document.documentElement.scrollHeight;
  const pct = Math.max(0, Math.min(100, Math.round((y - tops[idx]) / Math.max(1, fin - tops[idx]) * 100)));
  const prog = ManualAlmacen.get('progreso', {}); const id = caps[idx].id;
  if ((prog[id] || 0) < pct || !(id in prog)) {
    prog[id] = Math.max(prog[id] || 0, pct); ManualAlmacen.set('progreso', prog); actualizarEstadoProgreso();
  }
}
window.addEventListener('scroll', () => {
  if (progresoPendiente) return;
  progresoPendiente = setTimeout(() => { progresoPendiente = null; registrarProgreso(); }, 600);
});
document.addEventListener('DOMContentLoaded', () => {
  actualizarEstadoProgreso();
  const b = document.getElementById('btn-borrar-progreso'); if (!b) return;
  let armado = null;
  b.addEventListener('click', () => {
    if (!armado) { b.textContent = '¿Seguro? Pulsa otra vez'; armado = setTimeout(() => { armado = null; b.textContent = 'Borrar mi progreso'; }, 4000); return; }
    clearTimeout(armado); armado = null;
    if (window.ManualAlmacen) ManualAlmacen.borrarTodo();
    location.reload();
  });
});
// Active nav links
const sectionIds = [...document.querySelectorAll('[id]')].map(el => el.id);
window.addEventListener('scroll', () => {
  let current = '';
  sectionIds.forEach(id => {
    const el = document.getElementById(id);
    if (el && el.getBoundingClientRect().top < 120) current = id;
  });
  document.querySelectorAll('.topbar-nav a').forEach(a => {
    a.classList.toggle('active', a.getAttribute('href') === '#' + current);
  });
});
