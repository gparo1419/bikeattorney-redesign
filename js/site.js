// Runs on every page: menu, forms and videos.

// ===== SETTINGS =====
// Paste the address of your form service (Formspree, a CRM webhook, a Vercel function...).
// While this is empty the forms validate but send nothing, and tell the visitor so.
const FORM_ENDPOINT = '';

{
const $ = (q, el = document) => el.querySelector(q);
const $$ = (q, el = document) => [...el.querySelectorAll(q)];

/* Menu */
const burger = $('#burger'), nav = $('#site-nav'), wide = matchMedia('(min-width:1321px)');
const tops = $$('.has > button', nav);
const openOnly = btn => tops.forEach(b => {
  const on = b === btn;
  b.setAttribute('aria-expanded', on);
  b.parentElement.classList.toggle('open', on);
});
const setMenu = open => {
  nav.classList.toggle('open', open);
  document.documentElement.classList.toggle('menu-open', open);
  burger.setAttribute('aria-expanded', open);
  burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  if (!open) openOnly(null);
};
burger.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
tops.forEach(b => b.addEventListener('click', () => openOnly(b.getAttribute('aria-expanded') === 'true' ? null : b)));
document.addEventListener('click', e => { if (!e.target.closest('header')) openOnly(null); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const open = tops.find(b => b.getAttribute('aria-expanded') === 'true');
  if (open) { openOnly(null); open.focus(); }
  else if (nav.classList.contains('open')) { setMenu(false); burger.focus(); }
});
nav.addEventListener('focusout', e => { if (wide.matches && e.relatedTarget && !nav.contains(e.relatedTarget)) openOnly(null); });
wide.addEventListener('change', () => setMenu(false));

/* Forms */
const now = new Date();
$$('input[type=date]').forEach(d => { d.max = [now.getFullYear(), String(now.getMonth() + 1).padStart(2, '0'), String(now.getDate()).padStart(2, '0')].join('-'); });
const problem = f => {
  if (f.required && !f.value.trim()) return f.tagName === 'SELECT' ? 'Please choose one.' : 'Please fill this in.';
  if (f.type === 'email' && f.value && !/^\S+@\S+\.\S+$/.test(f.value.trim())) return 'Please check this email address.';
  if (f.type === 'tel' && f.value && f.value.replace(/\D/g, '').length < 10) return 'Please enter a 10-digit phone number.';
  if (f.type === 'date' && !f.validity.valid) return 'Please enter a past date.';
  return '';
};
const mark = f => {
  const msg = problem(f), box = f.closest('.field');
  $('.err', box)?.remove();
  f.toggleAttribute('aria-invalid', false);
  f.removeAttribute('aria-describedby');
  if (msg) {
    box.append(Object.assign(document.createElement('p'), { className: 'err', id: f.id + '-err', textContent: msg }));
    f.setAttribute('aria-invalid', 'true');
    f.setAttribute('aria-describedby', f.id + '-err');
  }
  return !msg;
};
$$('form[data-form]').forEach(form => {
  const fields = $$('.field input,.field select,.field textarea', form), status = $('.status', form), btn = $('[type=submit]', form);
  const say = (t, bad) => { status.textContent = t; status.classList.toggle('bad', !!bad); };
  fields.forEach(f => f.addEventListener('input', () => f.hasAttribute('aria-invalid') && mark(f)));
  form.addEventListener('submit', async e => {
    e.preventDefault();
    say('');
    const bad = fields.filter(f => !mark(f));
    if (bad.length) return bad[0].focus();
    if (form.elements.website.value) return;            // spam bots fill the hidden field
    if (!FORM_ENDPOINT) return say('Preview only: the form works, but nothing was sent. It needs a form address before launch.');
    btn.disabled = true;
    try {
      const data = Object.fromEntries(new FormData(form));
      delete data.website;
      const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ form: form.dataset.form, ...data }) });
      if (!r.ok) throw new Error(r.status);
      form.reset();
      say('Thank you. We received your message.');
      window.dataLayer?.push({ event: 'form_submit_success', form: form.dataset.form });
    } catch {
      say('Sorry, that didn\'t go through. Please call 617-777-7777 or text 617-744-7777.', true);
    }
    btn.disabled = false;
  });
});

/* Videos: play in the page on a real web address, otherwise the link opens YouTube */
const canEmbed = /^https?:$/.test(location.protocol) && self === top;
$$('[data-yt]').forEach(a => a.addEventListener('click', e => {
  if (!canEmbed || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  if ($('iframe', a)) return;
  const f = document.createElement('iframe');
  f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.yt}?autoplay=1`;
  f.title = $('strong', a).textContent;
  f.allow = 'autoplay; encrypted-media; picture-in-picture';
  f.referrerPolicy = 'strict-origin-when-cross-origin';
  f.allowFullscreen = true;
  $('.thumb', a).append(f);
}));

/* Use the real YouTube cover images, and keep our photo if one fails to load */
if (canEmbed) $$('[data-yt]').forEach(a => {
  const img = $('img', a), t = new Image();
  t.onload = () => { if (t.naturalWidth > 200) { img.src = t.src; img.classList.add('yt'); } };
  t.src = `https://i.ytimg.com/vi/${a.dataset.yt}/hqdefault.jpg`;
});


/* Settlement worksheet (Massachusetts rules): financial losses, fault share and policy limit */
const calc = $('#calc');
if (calc) {
  const num = el => { const n = parseFloat(el.value.replace(/[^0-9.]/g, '')); return Number.isFinite(n) ? n : 0; };
  const usd = n => '$' + Math.round(n).toLocaleString('en-US');
  const run = () => {
    const total = $$('[data-loss]', calc).reduce((a, el) => a + num(el), 0), f = +$('#cf').value, cap = num($('#cl'));
    const after = f > 50 ? 0 : total * (1 - f / 100);
    $('#cfo').textContent = f + '%'; $('#r1').textContent = usd(total); $('#r2').textContent = usd(after);
    $('#rn').textContent = !total ? 'Enter your figures above. Nothing is saved or sent.'
      : f > 50 ? 'In Massachusetts, you recover nothing if you were more at fault than the others.'
      : cap && after > cap ? `That is ${usd(after - cap)} more than the policy limit you entered. Other coverage may be needed.`
      : 'Pain and suffering, repayments to insurers and legal costs are not included.';
  };
  calc.addEventListener('input', run); calc.addEventListener('submit', e => e.preventDefault()); run();
}
}
