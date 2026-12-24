// The route is worked out from where the stops sit, so it always runs clear of the content. A photo of a real road is bent along it, and scrolling drives the bus.
(() => {
  const $ = q => document.querySelector(q), $$ = q => [...document.querySelectorAll(q)], hero = $('.hero'), nav = $('.nav'), trip = $('.journey'), tar = $('.tar'), bus = $('.bus'), stops = $$('.stop');
  const wide = matchMedia('(min-width:768px)'), still = matchMedia('(prefers-reduced-motion:reduce)'), clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), num = v => v.toFixed(2);
  let P = [], cum = [], S = [], keys = [], tiles = [], s = null, bw, bh, vh, W, H, roadW, busy = false, last = 0;
  const TILE = 700, road = new Image(); road.src = 'img/scene/road.webp';

  const topOf = e => { let y = 0; for (; e && e !== trip; e = e.offsetParent) y += e.offsetTop; return y; };
  const leftOf = e => { let x = 0; for (; e && e !== trip; e = e.offsetParent) x += e.offsetLeft; return x; };
  function setup() {
    W = trip.clientWidth; H = trip.offsetHeight; vh = innerHeight; bw = bus.offsetWidth; bh = bus.offsetHeight; const big = wide.matches; roadW = big ? 142 : 84;
    const far = big ? [W * .5 - Math.min(W * .33, 520), W * .5 + Math.min(W * .33, 520)] : [W * .16, W * .80];
    S = stops.map(e => { const l = e.querySelector('.lane'), ph = e.querySelector('.photo'), y = topOf(e), h = e.offsetHeight; return { e, y, h, x: leftOf(l) + l.offsetWidth / 2, py: big ? y + h / 2 : ph ? y + ph.offsetHeight * .45 : y + Math.min(h * .4, 200) }; });
    // bezier pieces: straight past each stop, a wide swing in the gap between two stops
    P = []; const bez = (a, b, c, d) => { const n = Math.ceil(Math.hypot(d[0] - a[0], d[1] - a[1]) / 5) + 12; for (let i = 0; i < n; i++) { const t = i / n, u = 1 - t; P.push([0, 1].map(k => u ** 3 * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t ** 3 * d[k])); } };
    let p = [big ? W * .68 : W * .8, -160];
    S.forEach((q, i) => {
      const y0 = q.y - 10, y1 = q.y + q.h + 10, gap = y0 - p[1], side = i ? (big ? (p[0] + q.x) / 2 > W / 2 ? far[0] : far[1] : far[1]) : far[0];
      if (big || i) { const my = p[1] + gap * .5, k = gap * .5; bez(p, [p[0], p[1] + k * .92], [side, my - k * 1.02], [side, my]); bez([side, my], [side, my + k * 1.02], [q.x, y0 - k * .92], [q.x, y0]); }
      else bez(p, [p[0], p[1] + gap * .75], [q.x, y0 - gap * .75], [q.x, y0]);
      bez([q.x, y0], [q.x + (i % 2 ? 6 : -6), y0 + q.h / 3], [q.x + (i % 2 ? -6 : 6), y1 - q.h / 3], [q.x, y1]); p = [q.x, y1];
    });
    // at the end the road turns along the shore and leaves the page beside the sea
    const sea = $('.sea').offsetHeight, yc = H - sea - (big ? 30 : 22), dir = big ? -1 : 1, r = Math.max(60, yc - p[1]), out = big ? -240 : W + 200; bez(p, [p[0], p[1] + r * .75], [p[0] + dir * r * .25, yc], [p[0] + dir * r, yc]); const m = [p[0] + dir * r, yc]; bez(m, [m[0] + dir * 160, yc], [out - dir * 260, yc + 26], [out, yc + 14]); P.push([out, yc + 14]); const stopX = big ? W * .27 : W * .66;
    cum = [0]; for (let i = 1; i < P.length; i++) cum.push(cum[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
    const top = trip.getBoundingClientRect().top + scrollY, max = Math.min(document.documentElement.scrollHeight, top + H) - vh; keys = [[top - vh * .95, 60]];
    S.forEach((q, i) => { let j = P.findIndex((v, k) => v[1] >= q.py && Math.abs(v[0] - q.x) < 9); q.s = cum[j < 0 ? P.length - 1 : j]; keys.push([Math.min(max - 2, top + q.py - vh * .56), q.s], [Math.min(max - 1, top + q.py - vh * (i === S.length - 1 ? .5 : .40)), q.s]); });
    { let j = P.length - 1; while (j > 0 && (P[j][0] - stopX) * dir > 0) j--; keys.push([max, cum[j]]); }
    // the road is painted in pieces, and only near the screen
    tiles.forEach(t => eye.unobserve(t)); tiles = Array.from({ length: Math.ceil(H / TILE) }, (_, i) => { const c = document.createElement('canvas'); c.style.top = i * TILE + 'px'; c.i = i; return c; }); tar.replaceChildren(...tiles); tiles.forEach(t => eye.observe(t)); wake();
  }
  function paint(c) {
    if (c.done || !road.complete || !road.naturalWidth || !P.length) return; const dpr = Math.min(devicePixelRatio || 1, wide.matches ? 1.5 : 2.5), y0 = c.i * TILE, g = c.getContext('2d'); c.width = W * dpr; c.height = TILE * dpr; c.done = true; g.imageSmoothingQuality = 'high';
    const tw = road.naturalWidth, th = road.naturalHeight, k = tw / roadW, step = 1.2; let old = null;
    let a = 0; while (a < P.length - 1 && P[a][1] < y0 - roadW) a++; let b = P.length - 1; while (b > 0 && P[b][1] > y0 + TILE + roadW) b--;
    // soft dirt: many wide, faint strokes, then loose patches along both sides
    g.setTransform(dpr, 0, 0, dpr, 0, -y0 * dpr); g.lineJoin = 'round'; const a0 = Math.max(0, a - 40), b0 = Math.min(P.length - 1, b + 40);
    for (let q = 0; q < 14; q++) { g.beginPath(); g.moveTo(...P[a0]); for (let i = a0 + 1; i <= b0; i++) g.lineTo(...P[i]); g.strokeStyle = 'rgba(140,117,84,.085)'; g.lineWidth = roadW * (.98 - q * .031); g.stroke(); }
    for (let k_ = Math.floor(cum[a0] / 21); k_ * 21 < cum[b0]; k_++) { const h1 = Math.abs(Math.sin(k_ * 12.9898) * 43758.5453) % 1, h2 = Math.abs(Math.sin(k_ * 78.233) * 12543.123) % 1, i = Math.min(P.length - 2, idx(k_ * 21)), n = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) || 1, e = (k_ % 2 ? 1 : -1) * roadW * (.27 + h1 * .15), x = P[i][0] - (P[i + 1][1] - P[i][1]) / n * e, y = P[i][1] + (P[i + 1][0] - P[i][0]) / n * e, r = roadW * (.10 + h2 * .13), f = g.createRadialGradient(x, y, 0, x, y, r), c = h1 > .5 ? '112,90,62' : '156,132,97'; f.addColorStop(0, `rgba(${c},.42)`); f.addColorStop(1, `rgba(${c},0)`); g.fillStyle = f; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
    for (let i = Math.max(1, a), d = cum[Math.max(0, a - 1)]; i <= b; i++) for (; d < cum[i]; d += step) {
      const t = (d - cum[i - 1]) / (cum[i] - cum[i - 1]), x = P[i - 1][0] + (P[i][0] - P[i - 1][0]) * t, y = P[i - 1][1] + (P[i][1] - P[i - 1][1]) * t, q = P[Math.min(i + 1, P.length - 1)], r = P[Math.max(i - 2, 0)], n = Math.hypot(q[0] - r[0], q[1] - r[1]) || 1, cx = (q[1] - r[1]) / n, sx = -(q[0] - r[0]) / n;
      g.setTransform(cx * dpr, sx * dpr, -sx * dpr, cx * dpr, x * dpr, (y - y0) * dpr); const A = Math.atan2(sx, cx), bend = old === null ? 0 : Math.abs(Math.atan2(Math.sin(A - old), Math.cos(A - old))), hh = step + .9 + bend * roadW * .45; old = A; g.drawImage(road, 0, (d * k) % (th - 8), tw, Math.max(2, hh * k), -roadW / 2, -hh / 2, roadW, hh);
    }
  }
  const eye = new IntersectionObserver(L => L.forEach(v => { const c = v.target; if (v.isIntersecting) paint(c); else if (c.done) { c.width = c.height = 0; c.done = false; } }), { rootMargin: '900px 0px' });
  const seen = new IntersectionObserver(L => L.forEach(v => v.target.classList.toggle('live', v.isIntersecting)), { rootMargin: '100px 0px' }); $$('.reg').forEach(r => seen.observe(r));

  const idx = d => { let a = 0, b = cum.length - 1; while (b - a > 1) { const m = (a + b) >> 1; cum[m] <= d ? a = m : b = m; } return a; };
  const pt = d => { d = clamp(d, 0, cum.at(-1)); const a = idx(d), t = (d - cum[a]) / (cum[a + 1] - cum[a] || 1); return [P[a][0] + (P[a + 1][0] - P[a][0]) * t, P[a][1] + (P[a + 1][1] - P[a][1]) * t]; };
  // halfway between even speed along the road and even speed down the page, so the bus stays in view on the wide swings
  const travel = (a, b, t) => { const ya = pt(a)[1], yb = pt(b)[1]; t = t * .65 + t * t * (3 - 2 * t) * .35; let lo = a, hi = b; for (let i = 0; i < 17; i++) { const m = (lo + hi) / 2; ((m - a) / (b - a) + (pt(m)[1] - ya) / (yb - ya || 1)) / 2 < t ? lo = m : hi = m; } return lo; };
  const where = y => { if (y <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (y < keys[i][0]) { const [y0, a] = keys[i - 1], [y1, b] = keys[i]; return b - a < 1 ? a : travel(a, b, (y - y0) / (y1 - y0)); } return keys.at(-1)[1]; };

  function frame(now) {
    const y = scrollY, dt = Math.min(48, now - last || 16); last = now; let want = where(y); if (still.matches) want = (S.filter(q => q.s <= want + 1).at(-1) || S[0]).s;
    s = s === null || still.matches || Math.abs(want - s) > 2600 ? want : s + (want - s) * (1 - Math.exp(-dt / 120));
    const L = bh * .31, [ax, ay] = pt(s + L), [bx, by] = pt(s - L), turn = Math.atan2(bx - ax, ay - by) * 180 / Math.PI;
    bus.style.transform = `translate3d(${num((ax + bx) / 2 - bw / 2)}px,${num((ay + by) / 2 - bh / 2)}px,0)`; bus.firstElementChild.style.transform = `rotate(${num(turn)}deg)`;
    for (const q of S) { const near = still.matches ? 1 : clamp((s - (q.s - bh * 5.5)) / (bh * 4.2)); if (near !== q.near) { q.near = near; q.e.style.setProperty('--open', num(near)); q.e.classList.toggle('in', near > .3); } }
    if (y < vh * 1.2) hero.style.setProperty('--p', still.matches ? 0 : num(clamp(y / vh))); nav.classList.toggle('solid', y > vh * .72);
    if (!still.matches && Math.abs(want - s) > .2) requestAnimationFrame(frame); else busy = false;
  }
  function wake() { if (!busy) { busy = true; last = 0; requestAnimationFrame(frame); } }
  road.onload = () => tiles.forEach(c => { const r = c.getBoundingClientRect(); if (r.bottom > -900 && r.top < innerHeight + 900) paint(c); });
  addEventListener('scroll', wake, { passive: true }); new ResizeObserver(setup).observe(trip); let w0 = innerWidth; addEventListener('resize', () => { if (innerWidth !== w0 || Math.abs(innerHeight - vh) > 120) { w0 = innerWidth; setup(); } });
  requestAnimationFrame(() => requestAnimationFrame(() => $('.opening').classList.add('in')));

  if (matchMedia('(hover:hover)').matches && !still.matches) $$('.frame').forEach(f => {
    const t = f.firstElementChild; f.addEventListener('pointermove', e => { const b = f.getBoundingClientRect(); t.style.setProperty('--ry', num(((e.clientX - b.left) / b.width - .5) * 9) + 'deg'); t.style.setProperty('--rx', num((.5 - (e.clientY - b.top) / b.height) * 7) + 'deg'); });
    f.addEventListener('pointerleave', () => { t.style.setProperty('--rx', '0deg'); t.style.setProperty('--ry', '0deg'); });
  });

  // landing video: loads after the still picture and rests while out of sight
  const film = $('.slides video'), spot = $('.spot');
  const SPOTS = ['The Hooghly, Kolkata', 'On the road, Himachal Pradesh', 'Har Ki Pauri, Haridwar', 'Jwalamukhi temple, from above', 'Kanyakumari, where India meets the sea']; let shot = 0; // each shot lasts 4.2 seconds, set in source/videos.py
  film.addEventListener('timeupdate', () => { const n = Math.floor((film.currentTime + .5) / 4.2) % 5; if (n === shot) return; shot = n; spot.classList.add('off'); setTimeout(() => { spot.firstElementChild.textContent = SPOTS[shot]; spot.classList.remove('off'); }, 220); });
  if (!still.matches && !navigator.connection?.saveData) {
    const play = () => film.play().then(() => { film.classList.add('on'); }).catch(() => {});
    addEventListener('load', () => { film.src = wide.matches ? film.dataset.wide : film.dataset.phone; new IntersectionObserver(([v]) => v.isIntersecting ? play() : film.pause()).observe(film); });
    // the sea at the end of the road: fetched just before it comes into view
    const waves = $('.sea video'); new IntersectionObserver(([v]) => { if (!v.isIntersecting) return waves.pause(); if (!waves.src) waves.src = wide.matches ? waves.dataset.wide : waves.dataset.phone; waves.play().then(() => waves.classList.add('on')).catch(() => {}); }, { rootMargin: '500px 0px' }).observe(waves);
  }

  // ---- the card
  const card = $('.card'), sheet = $('.sheet'), K = Math.cos(22 * Math.PI / 180), Z = 300 / (29.5 * K), esc = v => v.replace(/&/g, '&amp;'); let from = null;
  function fill(t, id) {
    const x = (t.at[0] - 68) * K * Z, y = (37.3 - t.at[1]) * Z, n = INDIA[t.st].match(/-?[\d.]+ -?[\d.]+/g).map(v => v.split(' ').map(Number)), X = n.map(v => v[0]), Y = n.map(v => v[1]), bw = Math.max(...X) - Math.min(...X), bh = Math.max(...Y) - Math.min(...Y), v = Math.max(bw * 1.35, bh * 1.9, 62), cx = (Math.max(...X) + Math.min(...X)) / 2, cy = (Math.max(...Y) + Math.min(...Y)) / 2, r = v / 46;
    const land = Object.entries(INDIA).map(([k, d]) => `<path d="${d}" fill="${k === t.st ? '#f2a273' : '#fbfaf5'}" stroke="${k === t.st ? '#b0441c' : '#c3cdd1'}" stroke-width="${num(k === t.st ? v / 130 : v / 260)}"/>`), at = Object.keys(INDIA).indexOf(t.st); land.push(land.splice(at, 1)[0]);
    sheet.innerHTML = `<div class="bar"><div><span class="k">Temple in ${esc(t.st)}</span><h2 id="card-t">${t.n}</h2></div><button class="x" type="button" aria-label="Close"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg></button></div>
<div class="facts">${t.f.map(([a, b]) => `<div><span class="k">${a}</span><b>${b}</b></div>`).join('')}</div>
<div class="big"><img src="img/photos/${t.ph[0]}.webp" alt="${esc(t.alt)}">${t.ph.length > 1 ? `<div class="thumbs">${t.ph.map((p, i) => `<button type="button" aria-label="Photo ${i + 1} of ${t.ph.length}" aria-pressed="${!i}" data-p="${p}"><img src="img/photos/th/${p}.webp" alt="" width="62" height="46"></button>`).join('')}</div>` : ''}</div>
<div class="tiles"><section class="tile map"><svg viewBox="${num(cx - v / 2)} ${num(cy - v * .62)} ${num(v)} ${num(v * 1.24)}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${land.join('')}<circle cx="${num(x)}" cy="${num(y)}" r="${num(r * 1.7)}" fill="#fff"/><circle cx="${num(x)}" cy="${num(y)}" r="${num(r)}" fill="#580608"/></svg><h3>Where it is</h3><p><span class="k">State</span>${esc(t.st)}</p></section>
<section class="tile go"><h3>The last stretch</h3><span class="k">${t.go[0]}</span><b>${t.go[1]}</b><p>${t.go[2]}</p></section>
<section class="tile fest"><h3>Festivals</h3><ul>${t.fe.map(([a, b]) => `<li>${a}<span>${b}</span></li>`).join('')}</ul></section>
<section class="tile more-text">${t.mo.map(([a, b]) => `<div><h3>${a}</h3><p>${b}</p></div>`).join('')}</section></div><a class="btn full" href="${id}.html">Open the ${t.n} page</a>`; dressButtons(sheet);
  }
  document.addEventListener('click', e => { const m = e.target.closest('.more'); if (m) { fill(TEMPLES[m.dataset.t], m.dataset.t); card.style.removeProperty('--drag'); card.showModal(); sheet.scrollTop = 0; } });
  card.addEventListener('click', e => { if (e.target === card || e.target.closest('.x')) return card.close(); const b = e.target.closest('[data-p]'); if (b) { const i = card.querySelector('.big>img'); i.src = `img/photos/${b.dataset.p}.webp`; b.parentNode.querySelectorAll('button').forEach(q => q.setAttribute('aria-pressed', q === b)); } });
  card.addEventListener('pointerdown', e => { const b = e.target.closest('.bar'); if (!b || wide.matches || e.target.closest('.x')) return; from = e.clientY; card.setPointerCapture(e.pointerId); card.classList.add('held'); });
  card.addEventListener('pointermove', e => { if (from !== null) card.style.setProperty('--drag', Math.max(0, e.clientY - from) + 'px'); });
  const drop = e => { if (from === null) return; const out = e.clientY - from > 90; from = null; card.classList.remove('held'); if (out) card.close(); else card.style.removeProperty('--drag'); }; card.addEventListener('pointerup', drop); card.addEventListener('pointercancel', drop);
})();
