// Homepage only. The menu, forms and videos are in site.js.
{
const $ = (q, el = document) => el.querySelector(q);
const $$ = (q, el = document) => [...el.querySelectorAll(q)];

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
  child: ['Children injured', 'Child injured', 'bicycle-accidents-in-school-zone-involving-a-child.html', 'Children are smaller, harder to see and less able to judge traffic. We help families deal with care, insurance and the time limits that apply to a child\'s claim.',
    ['Medical records from the first visit onward', 'Photos of the street, crossing or driveway', 'The bike and helmet, kept as they were']],
  road: ['Roadway defects', 'Roadway defect', 'bike-lane-and-roadway-hazards.html', 'Potholes, grates, tracks, debris and utility covers can bring down any rider. There are limits and short notice deadlines on claims against a city, town or state, so call early. A contractor or utility may also be responsible.',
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
  $('#crash-more').href = url;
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

const today = new Date();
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
