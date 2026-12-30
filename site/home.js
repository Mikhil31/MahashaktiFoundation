// Home page: day turns to night, a circle draws itself around 30,000, and the temple photos circle the heading before they settle into a grid.
(() => {
  const $ = q => document.querySelector(q), still = matchMedia('(prefers-reduced-motion:reduce)'), clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ease = t => t * t * (3 - 2 * t), part = (p, a, b) => ease(clamp((p - a) / (b - a)));
  const nav = $('.nav'), dawn = $('.dawn'), count = $('.count'), dial = $('.dial'), num = $('.dial b'), scenes = [...document.querySelectorAll('.sc')], marks = [...document.querySelectorAll('.marks g')], full = $('.full'), span = $('.span'), ring = $('.ring'), inner = $('.ring-in'), title = $('.ring h2'), tiles = [...document.querySelectorAll('.ring li')]; let asked = false, shown = '', scene = -1, at = [], head;
  const through = e => { const r = e.getBoundingClientRect(); return clamp(-r.top / (r.height - innerHeight)); }, set = (e, k, v) => e.style.setProperty(k, v.toFixed(3));
  const middle = e => { let x = e.offsetWidth / 2, y = e.offsetHeight / 2; for (let n = e; n && n !== inner; n = n.offsetParent) { x += n.offsetLeft; y += n.offsetTop; } return { x, y, w: e.offsetWidth }; };
  const size = [1, .84, 1.14, .9, 1.08, .86, 1.12, .88, 1, .85, 1.15, .92], slot = tiles.map((_, i) => i), END = .42 * 1.9 * .275 + .1375; let R, arc;
  // how big the circle and its photos are on this screen
  function measure() {
    at = tiles.map(t => { const i = t.querySelector('img'), m = middle(i); t.style.transformOrigin = `50% ${i.offsetHeight / 2}px`; return m; }); head = middle(title); const W = inner.offsetWidth, H = innerHeight, wide = W > 767, top = wide ? 88 : 64, foot = wide ? 0 : 78, room = H - top - foot, w = wide ? Math.min(W * (W < 1100 ? .19 : .125), room * .31, 250) : Math.min(W * .25, room * .17);
    R = { wide, w, cx: W / 2, cy: top + room / 2, rx: Math.min(W / 2 - w * .575 - (wide ? 24 : 5), 820), ry: room / 2 - w * .46 - 10 };
    // photos sit the same distance apart all the way round, not bunched at the sides
    arc = [0]; for (let k = 1; k <= 360; k++) { const u = (k - .5) * Math.PI / 180; arc.push(arc[k - 1] + Math.hypot(R.rx * Math.cos(u), R.ry * Math.sin(u))); }
    // each photo gets the place on the circle nearest to where it will land, so they don't cross over each other
    const far = (i, k) => { const q = on(k / 12 + END); return (q.x - at[i].x) ** 2 + (q.y - at[i].y) ** 2; };
    for (let go = true, n = 0; go && n < 40; n++) { go = false; for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) if (far(i, slot[j]) + far(j, slot[i]) < far(i, slot[i]) + far(j, slot[j]) - 1) { [slot[i], slot[j]] = [slot[j], slot[i]]; go = true; } }
  }
  // a point on the circle: 0 is the top, .5 the bottom
  function on(t) { const L = (t % 1) * arc[360]; let k = arc.findIndex(v => v > L); if (k < 1) k = 360; const u = (k - 1 + (L - arc[k - 1]) / (arc[k] - arc[k - 1])) * Math.PI / 180; return { x: R.cx + R.rx * Math.sin(u), y: R.cy - R.ry * Math.cos(u) }; }
  function circle() {
    const r = ring.getBoundingClientRect(), H = innerHeight; if (r.top > H * 1.1 || r.bottom < -H) return;
    const p = clamp(-r.top / (r.height - inner.offsetHeight)), come = clamp((H - r.top) / H), turn = (come * .5 + Math.min(p, .42) * 1.9) * .275;
    tiles.forEach((t, i) => {
      const s = part(p, .42 + i * .012, .84 + i * .012), q = on(slot[i] / 12 + turn), o = at[i], small = R.w * size[i] / o.w;
      t.style.transform = `translate(${((q.x - o.x) * (1 - s)).toFixed(1)}px,${((q.y - o.y) * (1 - s)).toFixed(1)}px) scale(${(small + (1 - small) * s).toFixed(4)})`;
      set(t, '--s', clamp((s - .8) * 5));
    });
    const s = part(p, .42, .84); title.style.opacity = Math.max(1 - s * 8, (s - .9) * 10).toFixed(2); title.style.transform = `translate(${((R.cx - head.x) * (1 - s)).toFixed(1)}px,${((R.cy - head.y) * (1 - s)).toFixed(1)}px) scale(${R.cx > 550 || s > .5 ? 1 : .76})`; ring.classList.toggle('done', p > .9);
  }
  // the numbers. goal: how much of the circle each one fills. marks: how many parts the circle is cut into
  const goal = [1, 1 / 12, 2 / 3, 1, 1], cut = [12, 12, 15, 3, 0], say = [f => `${Math.max(1, Math.round(f * 12))} of 12 ashrams`, f => `${Math.max(1, Math.round(f * 30))} of 360 acres`, (f, g) => g > .4 ? '10 to 15 km' : `${Math.max(1, Math.round(f * 10))} km`, f => `${Math.min(3, Math.floor(f * 3 + .02) + 1)} of 3 meals`, f => `${(Math.max(1, Math.round(f * 300)) * 100).toLocaleString('en-IN')} people`];
  function numbers() {
    const r = count.getBoundingClientRect(); if (r.top > innerHeight || r.bottom < 0) return;
    const q = Math.min(through(count) * 5.15, 4.999), k = Math.floor(q), f = q - k, three = clamp((f - .04) / .6) * 3, j = Math.min(2, Math.floor(three));
    const fill = k === 3 ? (j + ease(clamp((three - j) / .65))) / 3 : ease(clamp((f - .05) / .5)), out = k === 4 ? 0 : part(f, .76, 1), wide = k === 2 ? part(f, .56, .68) : 0;
    scenes.forEach((s, i) => { s.style.transform = i <= k ? 'none' : `translateY(${i === k + 1 ? ((1 - out) * 101).toFixed(2) : 101}%)`; });
    // the dot always moves forward: while a photo leaves, the line runs on round to the top and starts again
    const b = goal[k] * fill, end = b + (1 - b) * out, from = out;
    full.style.strokeDasharray = `${Math.max(0, end - from).toFixed(4)} 2`; full.style.strokeDashoffset = (-from).toFixed(4); $('.end').style.transform = `rotate(${(end * 360).toFixed(1)}deg)`; $('.from').style.transform = `rotate(${(from * 360).toFixed(1)}deg)`;
    span.style.strokeDasharray = `0 .6667 ${(wide / 3).toFixed(4)} 2`; set(dial, '--span', wide * (1 - part(out, 0, .3)));
    if (k !== scene) { scene = k; marks.forEach(g => g.classList.toggle('on', +g.dataset.n === cut[k])); }
    const text = say[k](fill, wide); if (text !== shown) num.textContent = shown = text;
  }
  // donate: the photo and the lit row follow the scroll, or the row under the mouse
  const give = $('.donate'), ways = [...document.querySelectorAll('.donate li')], shots = [...document.querySelectorAll('.dpics img')]; let over = -1, lit = null;
  function donate() {
    const r = give.getBoundingClientRect(), H = innerHeight; if (r.top > H || r.bottom < 0) return;
    if (r.top < H * .62) give.classList.add('go');
    let k = -1;
    if (over > -1) k = over;
    else if (r.height > H * 2) { const p = through(give); k = p < .14 ? -1 : Math.min(2, Math.floor((p - .14) / .27)); }
    else if (give.classList.contains('go')) { const y = H * .56, d = ways.map(w => { const b = w.getBoundingClientRect(); return b.top <= y && b.bottom > y; }); k = d.indexOf(true); }
    if (k === lit) return; lit = k; ways.forEach((w, i) => w.classList.toggle('on', i === k)); shots.forEach((s, i) => s.classList.toggle('on', i === k + 1));
  }
  if (!still.matches) {
    give.classList.add('live'); [...ways, $('.donate .gnote')].forEach((w, i) => w.style.setProperty('--k', i));
    ways.forEach((w, i) => { w.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { over = i; donate(); } }); w.addEventListener('pointerleave', () => { over = -1; donate(); }); w.addEventListener('focusin', () => { give.classList.add('go'); over = i; donate(); }); w.addEventListener('focusout', () => { over = -1; donate(); }); });
  }
  function draw() {
    asked = false; nav.classList.toggle('solid', scrollY > innerHeight * .25);
    if (still.matches) return;
    const p = through(dawn);
    set(dawn, '--night', part(p, .16, .72)); set(dawn, '--glow', Math.sin(Math.PI * part(p, .08, .86))); set(dawn, '--one', 1 - part(p, .10, .30)); set(dawn, '--two', part(p, .56, .74)); dawn.classList.toggle('late', p > .3);
    numbers();
    circle(); donate();
  }
  const wake = () => { if (!asked) { asked = true; requestAnimationFrame(draw); } };
  // fetch the temple photos before the visitor gets there
  for (const box of [count, ring, give]) new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { box.querySelectorAll('img').forEach(i => i.loading = 'eager'); o.disconnect(); } }, { rootMargin: '250% 0px' }).observe(box); tiles.forEach((t, i) => set(t, '--i', i));
  // a click on a temple photo opens its side panel and blurs the page behind it
  const side = $('.side'), parts = [...side.querySelectorAll('article')];
  const shut = () => { if (!side.open || side.classList.contains('bye')) return; side.classList.add('bye'); setTimeout(() => { side.close(); }, still.matches ? 0 : 190); };
  ring.addEventListener('click', e => {
    const a = e.target.closest('[data-side]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return; e.preventDefault(); if (side.open) return;
    const id = 'side-' + a.dataset.side; parts.forEach(p => { p.hidden = p.id !== id; }); side.setAttribute('aria-labelledby', 'sn-' + a.dataset.side);
    document.body.style.paddingRight = innerWidth - document.documentElement.clientWidth + 'px'; side.showModal(); side.scrollTop = 0;
  });
  side.addEventListener('click', e => { if (e.target === side || e.target.closest('.side-x')) shut(); }); side.addEventListener('cancel', e => { e.preventDefault(); shut(); });
  side.addEventListener('close', () => { side.classList.remove('bye'); document.body.style.paddingRight = ''; });
  measure(); addEventListener('scroll', wake, { passive: true }); new ResizeObserver(() => { measure(); wake(); }).observe(inner); addEventListener('resize', () => { measure(); wake(); }); still.addEventListener('change', () => location.reload()); draw();
})();
