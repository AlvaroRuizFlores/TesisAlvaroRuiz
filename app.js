// Cambio de tema (se recuerda entre páginas)
const raiz = document.documentElement;
document.querySelector('.brocha').onclick = () => {
  raiz.dataset.tema = raiz.dataset.tema === 'papel' ? '' : 'papel';
  try { localStorage.setItem('tema', raiz.dataset.tema); } catch (e) {}
};

// Libros: cruzan la pantalla, salen por un lado, entran por el otro y rebotan
const cielo = document.querySelector('.cielo');
const libros = [...document.querySelectorAll('.libro')].map((el, i) => ({
  el, w: el.offsetWidth, h: el.offsetHeight,
  x: el.offsetLeft, y: el.offsetTop,
  vx: (i % 2 ? -1 : 1) * (28 + i * 3), vy: (i % 3 - 1) * 14 + 4
}));
libros.forEach(l => { l.el.style.left = l.el.style.top = '0'; });

const quieto = l => l.el.matches(':hover, :focus-visible');
const pintar = () => libros.forEach(l =>
  l.el.style.transform = `translate(${l.x}px, ${l.y}px) rotate(${l.vx / 12}deg)`);

function chocar(a, b) {
  const dx = b.x - a.x, dy = b.y - a.y;
  const sx = a.w - Math.abs(dx), sy = a.h - Math.abs(dy);
  if (sx <= 0 || sy <= 0) return;
  const eje = sx < sy ? 'x' : 'y', v = 'v' + eje;
  const dir = Math.sign(eje === 'x' ? dx : dy) || 1;
  // separación gradual para que el rebote se vea suave
  const empuje = Math.min(sx, sy) * 0.12 * dir;
  if (!quieto(a)) a[eje] -= empuje;
  if (!quieto(b)) b[eje] += empuje;
  if ((b[v] - a[v]) * dir < 0) [a[v], b[v]] = [b[v], a[v]];
}

let antes = performance.now();
function mover(ahora) {
  const dt = Math.min((ahora - antes) / 1000, 0.05);
  antes = ahora;
  const W = cielo.clientWidth, H = cielo.clientHeight - 24;
  for (const l of libros) {
    if (quieto(l)) continue;
    l.x += l.vx * dt;
    l.y += l.vy * dt;
    if (l.x > W) l.x = -l.w;
    else if (l.x < -l.w) l.x = W;
    if (l.y < 0) l.vy = Math.abs(l.vy);
    if (l.y > H - l.h) l.vy = -Math.abs(l.vy);
    // mantiene un desplazamiento lateral constante tras los choques
    if (Math.abs(l.vx) < 20) l.vx = l.vx < 0 ? -20 : 20;
  }
  libros.forEach((a, i) => libros.slice(i + 1).forEach(b => chocar(a, b)));
  pintar();
  requestAnimationFrame(mover);
}
pintar();
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) requestAnimationFrame(mover);
