// Button motion: a pixel dissolve fills the button, the label rolls up and the arrow slides through. On touch screens it plays once as the button comes into view.
(() => {
  const arrow = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16M13 5l7 7-7 7"/></svg>';
  const dress = root => root.querySelectorAll('.btn').forEach(b => {
    const label = b.innerHTML.trim(), copy = document.createElement('span'); copy.innerHTML = label; copy.querySelectorAll('.vh').forEach(e => e.remove()); copy.setAttribute('aria-hidden', 'true');
    const icon = b.matches('.line-b,.more') ? '' : `<span class="b-ic" aria-hidden="true"><i>${arrow}</i><i>${arrow}</i></span>`;
    b.innerHTML = `<span class="b-fill" aria-hidden="true"></span><span class="b-label"><span>${label}</span></span>${icon}`; b.querySelector('.b-label').append(copy);
  });
  dress(document); window.dressButtons = dress; const all = [...document.querySelectorAll('.btn')];
  if (matchMedia('(hover:none)').matches && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    const eye = new IntersectionObserver(L => L.forEach(v => { if (!v.isIntersecting) return; eye.unobserve(v.target); setTimeout(() => v.target.classList.add('play'), 500); setTimeout(() => v.target.classList.remove('play'), 1900); }), { threshold: 1, rootMargin: '0px 0px -12% 0px' });
    all.forEach(b => eye.observe(b));
  }
})();
