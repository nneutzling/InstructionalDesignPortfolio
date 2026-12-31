// Case studies open in a dialog on top of the page
const find = h => { const d = h && document.getElementById(h.split('#')[1]); return d && d.tagName === 'DIALOG' ? d : null; };
const show = d => { if (!d.open) { d.showModal(); d.scrollTop = 0; } };
document.addEventListener('click', e => {
  if (e.target.closest('.close') || e.target.tagName === 'DIALOG') return e.target.closest('dialog').close();
  const a = e.target.closest('a[href*="#"]'), d = a && !e.ctrlKey && !e.metaKey && find(a.getAttribute('href'));
  if (d) { e.preventDefault(); show(d); }
});
const linked = find(location.hash);
if (linked) show(linked);
// The timeline fills in as you scroll
const fills = [...document.querySelectorAll('.fill')];
const fill = () => fills.forEach(f => {
  const r = f.parentElement.getBoundingClientRect();
  f.style.height = Math.max(0, Math.min(r.height - 100, innerHeight * .6 - r.top - 40)) + 'px';
});
addEventListener('scroll', fill, { passive: true });
addEventListener('resize', fill);
fill();
