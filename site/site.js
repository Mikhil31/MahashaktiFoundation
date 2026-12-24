// What every page shares: the phone menu, sections that rise in, and the questions that open and close smoothly.
(() => {
  const $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)], still = matchMedia('(prefers-reduced-motion:reduce)');
  const menu = $('.menu'); document.addEventListener('click', e => { if (menu.open && (!menu.contains(e.target) || e.target.closest('.menu a'))) menu.open = false; }); menu.addEventListener('keydown', e => { if (e.key === 'Escape') { menu.open = false; menu.firstElementChild.focus(); } });
  const rise = new IntersectionObserver(L => L.forEach(v => { if (v.isIntersecting) { v.target.classList.add('seen'); rise.unobserve(v.target); } }), { rootMargin: '0px 0px -10% 0px' }); $$('.rise').forEach(e => rise.observe(e));

  // questions: the answer slides open and shut, and opening one closes the last
  const all = $$('.ask details');
  const move = (d, open) => {
    const box = d.querySelector('.ans'), from = d.open ? box.offsetHeight : 0; d.anim?.cancel(); d.classList.toggle('on', open); if (open) d.open = true;
    if (still.matches) { d.open = open; return; }
    const to = open ? box.scrollHeight : 0; d.anim = box.animate({ height: [from + 'px', to + 'px'], opacity: [from ? 1 : 0, open ? 1 : 0] }, { duration: open ? 420 : 300, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'both' });
    d.anim.onfinish = () => { if (!open) d.open = false; d.anim.cancel(); };
  };
  all.forEach(d => d.firstElementChild.addEventListener('click', e => { e.preventDefault(); const open = !d.classList.contains('on'); if (open) all.forEach(o => o !== d && o.classList.contains('on') && move(o, false)); move(d, open); }));
})();
