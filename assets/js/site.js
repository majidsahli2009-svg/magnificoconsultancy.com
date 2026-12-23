/* Magnifico site script: menu, reveals, hero film, form, filter. No libraries. */
{ const d = document, me = d.currentScript, $ = (s, r = d) => r.querySelector(s), $$ = (s, r = d) => [...r.querySelectorAll(s)], still = matchMedia('(prefers-reduced-motion: reduce)').matches;
/* header */
const hd = $('.hd'), mb = $('#mb'), on = () => hd.classList.toggle('on', scrollY > 24); addEventListener('scroll', on, { passive: true }); on();
const shut = x => $$('.nav li.o').forEach(l => { if (l !== x) { l.classList.remove('o'); $('button', l).setAttribute('aria-expanded', false); } });
const menu = o => { hd.classList.toggle('open', o); mb.setAttribute('aria-expanded', o); mb.setAttribute('aria-label', o ? 'Close menu' : 'Menu'); d.body.style.overflow = o ? 'hidden' : ''; if (!o) shut(); };
mb.addEventListener('click', () => menu(!hd.classList.contains('open')));
$('.nav').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { const l = b.parentNode, o = l.classList.toggle('o'); b.setAttribute('aria-expanded', o); shut(l); } else if (e.target.closest('a')) { menu(false); } });
d.addEventListener('keydown', e => { if (e.key !== 'Escape') return; const l = $('.nav li.o'); if (l) { shut(); $('button', l).focus(); } else if (hd.classList.contains('open')) { menu(false); mb.focus(); } });
d.addEventListener('click', e => { if (!e.target.closest('.nav li')) shut(); }); hd.addEventListener('focusout', e => { if (e.relatedTarget && !e.relatedTarget.closest('.nav li.o')) shut(); });
matchMedia('(min-width:1025px)').addEventListener('change', () => menu(false));
/* reveals */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .06 }); $$('.rv,.wipe,.io').forEach(e => io.observe(e));
/* a table that scrolls sideways can be reached with the keyboard */
const tb = () => $$('.tb').forEach(t => { t.scrollWidth > t.clientWidth + 1 ? (t.tabIndex = 0) : t.removeAttribute('tabindex'); }); tb(); addEventListener('resize', tb);
/* hero film: only after the page is ready, on wide screens, without data saver or reduced motion */
const hv = $('#hv'), vp = $('#vp'), net = navigator.connection || {};
if (hv && hv.dataset.src && !still && !net.saveData && !/2g|3g/.test(net.effectiveType || '') && innerWidth > 760) { const go = () => { const b = hv.dataset.src; hv.innerHTML = `<source src="${b}.webm" type="video/webm"><source src="${b}.mp4" type="video/mp4">`; hv.load(); hv.addEventListener('playing', () => { hv.classList.add('on'); vp.hidden = false; }, { once: true }); hv.play().catch(() => {}); };
  if (d.readyState === 'complete') setTimeout(go, 300); else addEventListener('load', () => setTimeout(go, 300));
  let user = false; vp.addEventListener('click', () => { user = !hv.paused; user ? hv.pause() : hv.play(); vp.classList.toggle('off', user); vp.setAttribute('aria-label', user ? 'Play background film' : 'Pause background film'); });
  new IntersectionObserver(e => { if (user || !hv.currentSrc) return; e[0].isIntersecting ? hv.play().catch(() => {}) : hv.pause(); }).observe(hv); }
/* article filter */
const fl = $('.filt'); if (fl) fl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; $$('button', fl).forEach(x => x.setAttribute('aria-pressed', x === b)); $$('.arts li').forEach(l => l.hidden = b.dataset.t && l.dataset.t !== b.dataset.t); });
/* enquiry form: checked here, sent to Formspree. If Formspree wants a robot check, its own page takes over. */
const f = $('#enq'); if (f) { const st = $('#fs'), p = new URLSearchParams(location.search), k = $(`[data-k="${CSS.escape(p.get('type') || 'project')}"]`, f); if (k) k.checked = true; const so = $$('#sv option').find(o => o.textContent === p.get('service')); if (so) so.selected = true;
  const M = { n: 'Please write your name.', co: 'Please write your company name.', em: 'Please write a valid email address, such as name@company.com.', te: 'Use only numbers, spaces and +.', ms: 'Please describe the project in a few words.' }, bad = i => { const x = d.getElementById(i), v = !x.checkValidity() || (x.required && !x.value.trim()); x.setAttribute('aria-invalid', v); d.getElementById(i + '-e').textContent = v ? M[i] : ''; return v; };
  Object.keys(M).forEach(i => d.getElementById(i).addEventListener('blur', e => { if (e.target.value || e.target.hasAttribute('aria-invalid')) bad(i); }));
  f.addEventListener('submit', async e => { e.preventDefault(); const w = Object.keys(M).filter(bad); if (w.length) { d.getElementById(w[0]).focus(); return; } const b = $('button', f); b.disabled = true; st.textContent = 'Sending…';
    try { const r = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } }); if (r.ok) { location.href = 'thank-you.html'; return; } f.submit(); }
    catch { b.disabled = false; st.innerHTML = 'We could not confirm that it was sent. Please write to <a href="mailto:info@magnificoconsultancy.com">info@magnificoconsultancy.com</a> or on <a href="https://wa.me/971541616796">WhatsApp</a>. Your text is still here.'; } });
  addEventListener('pageshow', () => { $('button', f).disabled = false; }); }
/* videos: one at a time */
const vs = $$('.vids video'); vs.forEach(a => a.addEventListener('play', () => vs.forEach(b => b !== a && b.pause())));
/* visitor counters: off until a code is set in src/config.mjs */
const live = location.hostname === 'www.magnificoconsultancy.com', add = (u, a = {}) => { const t = d.createElement('script'); t.async = true; t.src = u; Object.assign(t.dataset, a); d.body.append(t); }, gc = me.dataset.gc, ga = me.dataset.ga;
if (live && gc) add('https://gc.zgo.at/count.js', { goatcounter: `https://${gc}.goatcounter.com/count` });
if (live && ga) { add('https://www.googletagmanager.com/gtag/js?id=' + ga); window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); }; gtag('consent', 'default', { ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' }); gtag('js', new Date()); gtag('config', ga); }
if (live && (gc || ga)) d.addEventListener('click', e => { const a = e.target.closest('a[href]'), h = a && a.href, n = !h ? '' : h.includes('wa.me/') ? 'whatsapp' : h.startsWith('tel:') ? 'phone' : h.startsWith('mailto:') ? 'email' : /\.(xlsx|pdf)$/.test(a.pathname) && a.host === location.host ? 'download' : ''; if (!n) return; if (window.goatcounter && goatcounter.count) goatcounter.count({ path: n + ' from ' + location.pathname, title: n, event: true }); if (window.gtag) gtag('event', 'contact_' + n); }); }
