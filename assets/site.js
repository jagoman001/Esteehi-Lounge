{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // mobile menu
  const top = $('.top'), btn = $('.menu-btn');
  if (btn) btn.addEventListener('click', () => {
    const open = top.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });

  // year
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());

  // open now, using Lagos time. close hour past midnight is written as 24+.
  const hours = { 0: [12, 23], 1: [12, 24], 2: [12, 24], 3: [12, 24], 4: [12, 24], 5: [12, 27], 6: [12, 27] };
  const lagos = new Date(new Date().toLocaleString('en-US', { timeZone: 'Africa/Lagos' }));
  const day = lagos.getDay(), h = lagos.getHours() + lagos.getMinutes() / 60;
  const prev = hours[(day + 6) % 7];
  const lateFromYesterday = h < prev[1] - 24;
  const [o, c] = hours[day];
  const isOpen = lateFromYesterday || (h >= o && h < c);
  const fmt = x => { x %= 24; return x === 0 ? '12am' : x < 12 ? x + 'am' : x === 12 ? '12pm' : (x - 12) + 'pm'; };
  const closeAt = lateFromYesterday ? prev[1] : c;
  $$('[data-open-now]').forEach(el => {
    el.textContent = isOpen ? `Lounge open now until ${fmt(closeAt)}` : h < o ? `Lounge opens today at ${fmt(o)} · hotel open 24/7` : 'Lounge closed · opens 12pm · hotel open 24/7';
    el.classList.toggle('is-open', isOpen);
  });

  // room galleries
  $$('.gallery').forEach(g => {
    const s = $('.slides', g);
    const go = d => s.scrollBy({ left: d * s.clientWidth, behavior: 'smooth' });
    $('.g-prev', g).addEventListener('click', () => go(-1));
    $('.g-next', g).addEventListener('click', () => go(1));
    s.addEventListener('keydown', ev => {
      if (ev.key === 'ArrowRight') { ev.preventDefault(); go(1); }
      if (ev.key === 'ArrowLeft') { ev.preventDefault(); go(-1); }
    });
  });

  // "Book X" buttons preselect the room
  const sel = $('#room-select');
  $$('[data-room]').forEach(a => a.addEventListener('click', () => {
    if (!sel) return;
    const opt = [...sel.options].find(o => o.text.startsWith(a.dataset.room + ' '));
    if (opt) sel.value = opt.value;
  }));

  // forms -> WhatsApp message
  $$('form[data-wa]').forEach(f => f.addEventListener('submit', ev => {
    ev.preventDefault();
    const lines = [...new FormData(f)].filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`);
    const intro = f.dataset.kind === 'catering'
      ? 'Hello Esteehi Lounge, I would like a catering quote.'
      : 'Hello Esteehi Lounge, I would like to book a room.';
    const url = `https://wa.me/${f.dataset.wa}?text=${encodeURIComponent([intro, ...lines].join('\n'))}`;
    const a = document.createElement('a');
    a.href = url; a.target = '_blank'; a.rel = 'noopener';
    document.body.append(a); a.click(); a.remove();
  }));

  // menu: search + active chip
  const q = $('#q');
  if (q) {
    q.addEventListener('input', () => {
      const t = q.value.trim().toLowerCase();
      let any = false;
      $$('.mcat').forEach(cat => {
        let catHit = false;
        $$('.mgroup', cat).forEach(g => {
          let gHit = false;
          $$('li', g).forEach(li => {
            const hit = !t || li.textContent.toLowerCase().includes(t) || $('h3', g).textContent.toLowerCase().includes(t);
            li.hidden = !hit; gHit ||= hit;
          });
          g.hidden = !gHit; catHit ||= gHit;
        });
        cat.hidden = !catHit; any ||= catHit;
      });
      $('#empty').hidden = any;
    });
    const chips = $$('.chips a');
    const spy = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) chips.forEach(c => c.classList.toggle('on', c.hash === '#' + en.target.id));
    }), { rootMargin: '-45% 0px -50% 0px' });
    $$('.mcat').forEach(s => spy.observe(s));
  }
}
