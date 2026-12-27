// ===== SETTINGS =====
// Paste the address of your form service (Formspree, a CRM webhook, a Vercel function...).
// While this is empty the forms validate but send nothing, and tell the visitor so.
const FORM_ENDPOINT = '';

{
const $ = (q, el = document) => el.querySelector(q);
const $$ = (q, el = document) => [...el.querySelectorAll(q)];
const SITE = 'https://www.bikeattorney.com/';

/* Menu */
const burger = $('#burger'), menu = $('#site-nav');
const setMenu = open => {
  menu.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', open);
  burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
};
burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
menu.addEventListener('click', e => e.target.closest('a') && setMenu(false));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); burger.focus(); }
});

/* Highlight the section in view */
const links = $$('#site-nav a');
const spy = new IntersectionObserver(entries => entries.forEach(e => {
  if (e.isIntersecting) links.forEach(a => a.classList.toggle('active', a.hash === '#' + e.target.id));
}), { rootMargin: '-40% 0px -55%' });
$$('main section[id]').forEach(s => spy.observe(s));

/* Crash type details. LAUNCH: attorney to review this copy. */
const CRASH = {
  dooring: ['Dooring', 'Dooring', 'dooring.html', 'A driver or passenger opens a door into your path. You may hit the door, or swerve into traffic to miss it. Depending on the facts, the driver may be responsible even when a passenger opened the door.',
    ['Photos of the open door, the bike lane and where the car was parked', 'Names of everyone who was in the car', 'Rideshare or taxi details, if it was one']],
  yield: ['Failure to yield', 'Failure to yield', 'cycling-in-massachusetts-dangerous-motorists-fail-to-yield.html', 'Right hooks, left crosses and drivers who pull out without looking. Many happen at intersections and driveways, when a driver turns across a rider going straight.',
    ['Photos of the intersection, signals and lane markings', 'Witnesses who saw who had the right of way', 'Nearby business, home or traffic cameras']],
  commuter: ['Commuter crashes', 'Commuter crash', 'massachusetts-bicycle-accidents.html', 'A crash on the way to or from work can involve more than one insurance policy. We look at each one that may apply.',
    ['Your usual route and the time of the crash', 'Proof of missed work and lost pay', 'Your own auto and health insurance details']],
  rage: ['Road rage', 'Road rage', 'cyclists-facing-road-rage.html', 'Buzzing, brake-checking, chasing or deliberate contact. A driver who acts on purpose may face criminal charges as well as an injury claim, and insurance can be more complicated.',
    ['The plate number and a description of the driver', 'Helmet or bike camera footage', 'A police report made as soon as possible']],
  child: ['Children injured', 'Child injured', 'massachusetts-bicycle-accidents.html', 'Children are smaller, harder to see and less able to judge traffic. We help families deal with care, insurance and the time limits that apply to a child\'s claim.',
    ['Medical records from the first visit onward', 'Photos of the street, crossing or driveway', 'The bike and helmet, kept as they were']],
  road: ['Roadway defects', 'Roadway defect', 'bike-accident-common-causes.html', 'Potholes, grates, tracks, debris and utility covers can bring down any rider. There are limits and short notice deadlines on claims against a city, town or state, so call early. A contractor or utility may also be responsible.',
    ['Photos of the defect with something to show its size', 'The exact location', 'Any earlier complaints or repair work nearby']],
  defect: ['Bicycle defects', 'Bicycle defect', 'bicycle-defects.html', 'When a fork, frame, brake or other part fails, the maker, the seller or a repair shop may be responsible.',
    ['The bike and every broken part, untouched', 'Receipts, serial number and service history', 'Any recall notice']],
  night: ['Night & bad weather', 'Night or bad weather', 'cycling-at-night.html', 'Darkness, rain and glare make riding harder, but drivers still have to adjust to the conditions. We work to show what the driver could and should have seen.',
    ['Your lights, reflectors and clothing', 'Weather and street lighting at the time', 'Photos taken at the same time of day']]
};
const dlg = $('#crash');
let picked = '';
$$('[data-crash]').forEach(b => b.addEventListener('click', () => {
  const [title, option, url, text, list] = CRASH[b.dataset.crash];
  picked = option;
  $('#crash-t').textContent = title;
  $('#crash-p').textContent = text;
  $('#crash-l').replaceChildren(...list.map(t => Object.assign(document.createElement('li'), { textContent: t })));
  $('#crash-more').href = SITE + url;
  dlg.showModal();
}));
$('.x', dlg).addEventListener('click', () => dlg.close());
dlg.addEventListener('click', e => e.target === dlg && dlg.close());
$('#crash-go').addEventListener('click', () => {
  dlg.close();
  $('#cf-type').value = picked;
  $('#case-form').scrollIntoView();
  $('#cf-name').focus({ preventScroll: true });
});

/* Forms */
const today = new Date();
$('#cf-date').max = [today.getFullYear(), String(today.getMonth() + 1).padStart(2, '0'), String(today.getDate()).padStart(2, '0')].join('-');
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

/* Crash checklist */
const KEY = 'bikeattorney-checklist', boxes = $$('#ck input');
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
const saved = load();
boxes.forEach(b => { b.checked = saved.includes(b.id); });
const draw = () => {
  const n = boxes.filter(b => b.checked).length;
  $('.bar i').style.width = n / boxes.length * 100 + '%';
  $('.bar').setAttribute('aria-valuenow', n);
  $('#ck-count').textContent = `${n} of ${boxes.length} done`;
  try { localStorage.setItem(KEY, JSON.stringify(boxes.filter(b => b.checked).map(b => b.id))); } catch {}
};
draw();
$('#ck').addEventListener('change', draw);
$('#ck-reset').addEventListener('click', () => { boxes.forEach(b => { b.checked = false; }); draw(); $('#ck-status').textContent = ''; });
$('#ck-copy').addEventListener('click', async () => {
  const text = 'After a bike crash\n' + boxes.map((b, i) => `${i + 1}. ${$('b', b.nextElementSibling).textContent}. ${$('span', b.nextElementSibling).textContent}`).join('\n') + '\n\nBikeAttorney.com 617-777-7777';
  try { await navigator.clipboard.writeText(text); $('#ck-status').textContent = 'Copied. Paste it into your notes or a text.'; }
  catch { $('#ck-status').textContent = 'Your browser blocked copying. Take a screenshot instead.'; }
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

/* Event filters */
let kind = '';
const iso = [today.getFullYear(), String(today.getMonth() + 1).padStart(2, '0'), String(today.getDate()).padStart(2, '0')].join('-');
$$('#evs li').forEach(li => li.dataset.end < iso && li.remove());   // drop events that are over
const state = $('#ev-state'), events = $$('#evs li');
const filter = () => {
  let n = 0;
  events.forEach(li => { li.hidden = !((!kind || li.dataset.kind === kind) && (!state.value || li.dataset.state.split(' ').includes(state.value))); n += !li.hidden; });
  $('#ev-count').textContent = n ? `${n} event${n === 1 ? '' : 's'}` : 'No events match. Try another type or state.';
};
$$('.chips button').forEach(b => b.addEventListener('click', () => {
  kind = b.dataset.kind;
  $$('.chips button').forEach(x => x.setAttribute('aria-pressed', x === b));
  filter();
}));
state.addEventListener('change', filter);
filter();
}
