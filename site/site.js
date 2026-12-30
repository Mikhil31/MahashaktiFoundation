// What every page shares: the phone menu, sections that rise in, and the questions that open and close smoothly.
(() => {
  const $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)], still = matchMedia('(prefers-reduced-motion:reduce)');
  // the menu on small screens: a tab hangs from the top, petals open around it, and the sheet drops with the tab on its edge
  const drop = $('.drop'), tab = $('.tab'), list = $('.drop nav'), rest = $$('main,footer,.dbar,.nav');
  const setMenu = (open, focus) => { drop.classList.toggle('open', open); tab.setAttribute('aria-expanded', open); $('.tab-t').textContent = open ? 'Close' : 'Menu'; list.inert = !open; rest.forEach(e => { e.inert = open; }); document.documentElement.classList.toggle('held', open); if (focus) (open ? list.querySelector('a') : tab).focus({ preventScroll: true }); };
  tab.addEventListener('click', e => setMenu(!drop.classList.contains('open'), e.detail === 0)); drop.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false, true); }); list.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('click', e => { if (drop.classList.contains('open') && !drop.contains(e.target)) setMenu(false); }); matchMedia('(min-width:1100px)').addEventListener('change', e => { if (e.matches) setMenu(false); }); addEventListener('pageshow', () => setMenu(false));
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
