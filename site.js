{ const d = document, still = matchMedia('(prefers-reduced-motion: reduce)').matches, top = d.querySelector('header.top'), mb = d.getElementById('mb'), nav = d.querySelector('.bar nav');
  mb.onclick = () => { const o = nav.classList.toggle('o'); mb.setAttribute('aria-expanded', o); mb.textContent = o ? 'Close' : 'Menu'; top.classList.toggle('s', o || scrollY > 30); };
  nav.onclick = e => { if (e.target.closest('a') && nav.classList.contains('o')) mb.onclick(); };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }), { threshold: .18 });
  d.querySelectorAll('.rv,.svc').forEach(e => io.observe(e));
  const say = d.querySelector('.say p'); let w = []; if (say) { say.innerHTML = say.textContent.trim().split(/\s+/).map(x => '<i>' + x + '</i>').join(' '); w = [...say.children]; }
  const film = d.querySelector('.film'), v = film && film.querySelector('video');
  if (v) { new IntersectionObserver(e => { if (e[0].isIntersecting && !still) v.play().catch(() => {}); else v.pause(); }).observe(film); }
  const on = () => { top.classList.toggle('s', scrollY > 30 || nav.classList.contains('o')); const H = innerHeight;
    if (say) { const r = say.getBoundingClientRect(), p = (H * .85 - r.top) / (r.height + H * .3); w.forEach((x, i) => x.classList.toggle('l', p > i / w.length)); }
    if (v && !still) { const r = film.getBoundingClientRect(), p = Math.max(0, Math.min(1, (H - r.top) / (H * 1.55))); v.style.setProperty('--c', (1 - p) * 26 + '%'); } };
  addEventListener('scroll', on, { passive: true }); addEventListener('resize', on); on(); }

/* Enquiry form: send it here, then show the thank-you page. If Formspree wants a robot check, use its own page. */
{ const f = document.getElementById('enq'), s = document.getElementById('fs');
  if (f && window.fetch) f.addEventListener('submit', async e => { e.preventDefault(); const b = f.querySelector('button'); b.disabled = true; s.textContent = 'Sending…';
    try { const r = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } });
      if (r.ok) { location.href = 'thank-you.html'; return; }
      f.submit(); }
    catch { b.disabled = false; s.innerHTML = 'We could not confirm that it was sent. Please write on <a href="https://wa.me/971541616796">WhatsApp</a> or to <a href="mailto:info@magnificoconsultancy.com">info@magnificoconsultancy.com</a>.'; } });
  addEventListener('pageshow', () => { if (f) f.querySelector('button').disabled = false; }); }

/* Visitor counter (goatcounter.com, no cookies). OFF until the site code is written here, e.g. 'magnifico'. Then add it to privacy.html. */
{ const code = '';
  if (code && location.hostname === 'www.magnificoconsultancy.com') { const t = document.createElement('script'); t.async = true; t.src = 'https://gc.zgo.at/count.js'; t.dataset.goatcounter = 'https://' + code + '.goatcounter.com/count'; document.body.append(t);
    document.addEventListener('click', e => { const a = e.target.closest('a[href]'), h = a && a.href, n = !h ? '' : h.includes('wa.me/') ? 'whatsapp' : h.startsWith('tel:') ? 'phone' : h.startsWith('mailto:') ? 'email' : /\.(xlsx|pdf)$/.test(a.pathname) && a.host === location.host ? 'download' : '';
      if (n && window.goatcounter && goatcounter.count) goatcounter.count({ path: n + ' from ' + location.pathname, title: n, event: true }); }); } }
