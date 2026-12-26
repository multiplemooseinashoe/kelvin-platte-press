// The wide drawings: start at the named place, and let a mouse drag them. Touch, trackpads and arrow keys scroll them already.
for (const walk of document.querySelectorAll('.walk')) {
  const img = walk.querySelector('img');
  const start = () => { walk.scrollLeft = img.offsetWidth * walk.dataset.start - walk.clientWidth / 2; };
  if (img.complete) start(); else img.addEventListener('load', start, { once: true });
  let from = null;
  walk.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button || e.offsetY > walk.clientHeight) return;
    from = { x: e.clientX, left: walk.scrollLeft };
    walk.setPointerCapture(e.pointerId);
    walk.classList.add('held');
  });
  walk.addEventListener('pointermove', e => { if (from) walk.scrollLeft = from.left + from.x - e.clientX; });
  for (const end of ['pointerup', 'pointercancel']) walk.addEventListener(end, () => { from = null; walk.classList.remove('held'); });
}
