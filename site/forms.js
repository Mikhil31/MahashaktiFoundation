// The register form and the Contact form. They open WhatsApp with the details filled in, as on the client's other sites, and the visitor presses send there.
// To collect entries in a sheet instead, put its web address in SEND_TO.
(() => {
  const SEND_TO = '', WHATSAPP = '919449904569';
  const whole = (v, a, b) => /^\d+$/.test(v) && +v >= a && +v <= b;
  const ok = { name: v => v.length > 1, phone: v => /^(\+?91|0)?\d{10}$/.test(v.replace(/[\s-]/g, '')), city: v => v.length > 1, about: v => v !== '', message: () => true, age: v => whole(v, 1, 120), people: v => whole(v, 1, 999) };
  document.querySelectorAll('.form').forEach(form => {
    const msg = form.querySelector('.msg'), all = [...form.querySelectorAll('.f input, .f select, .f textarea')], button = form.querySelector('button'); let busy = false;
    const about = form.querySelector('#about'), pick = about && [...about.options].find(o => o.dataset.key && o.dataset.key === new URLSearchParams(location.search).get('about')); if (pick) pick.selected = true;
    const show = (i, bad) => { i.setAttribute('aria-invalid', bad); const e = document.getElementById(i.id + '-e'); if (e) e.hidden = !bad; };
    const check = i => { const good = ok[i.name](i.value.trim()); show(i, !good); return good; };
    all.forEach(i => { i.addEventListener('blur', e => { if (e.relatedTarget !== button && i.value) check(i); }); i.addEventListener('input', () => show(i, false)); });
    const say = (text, link) => { msg.textContent = text; if (link) { const a = document.createElement('a'); a.href = link; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Open WhatsApp'; msg.append(' ', a); } msg.hidden = false; msg.focus(); };
    form.addEventListener('submit', async e => {
      e.preventDefault(); const bad = all.filter(i => !check(i))[0]; if (bad) return bad.focus(); if (busy) return;
      if (!SEND_TO) {
        const lines = [...new FormData(form)].filter(([, v]) => v.trim()).map(([k, v]) => `${form.querySelector(`[name="${k}"]`).dataset.label}: ${v.trim()}`), link = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(form.dataset.subject + '\n\n' + lines.join('\n'))}`;
        window.open(link, '_blank', 'noopener'); return say('WhatsApp is opening with your details. Press send there to reach us. If it didn’t open:', link);
      }
      busy = true;
      try { const r = await fetch(SEND_TO, { method: 'POST', body: new FormData(form) }); if (!r.ok) throw 0; say('Your details have been sent. We’ll get in touch.'); form.reset(); } catch { say('Your details were not sent. Please try again.'); }
      busy = false;
    });
  });
})();
