// Shared behaviour for every BHS page. Plain script, no dependencies. Nothing here sends data anywhere:
// this is a preview, so every form stops before submission and says so. Patient data stays in this browser.
document.documentElement.classList.add('js');

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const LANG = document.documentElement.lang.startsWith('es') ? 'es' : 'en';
const PORTAL = (location.pathname.match(/\/(us|py)\//) || [])[1] || 'site';
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const MSG = {
  en: { fill: 'Fill in this field to continue.', tick: 'Tick this box to continue.', email: 'Enter an email address like name@hospital.org.',
    range: 'Enter a number in the allowed range.', file: 'Attach the file to continue.', attention: 'Some fields need attention.',
    added: 'Dose time saved on this device.', removed: 'Dose time removed.', cleared: 'All dose times removed from this device.',
    icsFirst: 'Add a dose time first, then download the calendar file.', icsDone: 'Calendar file downloaded. Open it to add the daily reminder.',
    taken: 'marked taken', notTaken: 'not marked', remove: 'Remove', dose: 'Dose reminder', refill: 'Refill reminder', refillDone: 'Calendar file downloaded for the refill reminder.',
    noFile: 'No file', filterAll: n => `Showing all ${n} products.`, filterSome: (n, a) => `Showing ${n} in ${a}.`,
    noVideo: 'This slot has no video yet. Add the approved video file, its captions file and a transcript, then set data-video on the slot.' },
  es: { fill: 'Complete este campo para continuar.', tick: 'Marque esta casilla para continuar.', email: 'Escriba un correo como nombre@hospital.org.',
    range: 'Escriba un número dentro del rango permitido.', file: 'Adjunte el archivo para continuar.', attention: 'Algunos campos necesitan atención.',
    added: 'Horario guardado en este dispositivo.', removed: 'Horario eliminado.', cleared: 'Se borraron todos los horarios de este dispositivo.',
    icsFirst: 'Agregue un horario primero y luego descargue el archivo de calendario.', icsDone: 'Archivo descargado. Ábralo para agregar el recordatorio diario.',
    taken: 'marcada como tomada', notTaken: 'sin marcar', remove: 'Quitar', dose: 'Recordatorio de dosis', refill: 'Recordatorio de reposición', refillDone: 'Archivo de calendario descargado para la reposición.',
    noFile: 'Sin archivo', filterAll: n => `Mostrando ${n} productos.`, filterSome: (n, a) => `Mostrando ${n} en ${a}.`, noVideo: '' },
}[LANG];
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(`bhs.${PORTAL}.${k}`)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(`bhs.${PORTAL}.${k}`, JSON.stringify(v)); } catch { /* private mode: memory only */ } },
};

// ---------- validation: errors say what went wrong and how to fix it
function validate(scope) {
  let first = null;
  for (const el of $$('input,select,textarea', scope)) {
    if (el.disabled || el.type === 'hidden' || el.closest('[hidden]')) continue;
    const err = document.getElementById(`${el.id}-err`);
    let msg = '';
    if (el.type === 'checkbox') { if (el.required && !el.checked) msg = el.dataset.msg || MSG.tick; }
    else if (el.type === 'file') { if (el.required && !el.files.length) msg = el.dataset.msg || MSG.file; }
    else if (el.required && !el.value.trim()) msg = el.dataset.msg || MSG.fill;
    else if (el.type === 'email' && el.value && !el.validity.valid) msg = MSG.email;
    else if (el.type === 'number' && el.value && !el.validity.valid) msg = MSG.range;
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (msg) el.setAttribute('aria-describedby', [el.getAttribute('aria-describedby'), err?.id].filter(Boolean).join(' '));
    if (err) err.textContent = msg;
    if (msg && !first) first = el;
  }
  if (first) first.focus();
  return !first;
}

for (const form of $$('form[data-preview]')) {
  form.noValidate = true;
  form.addEventListener('submit', e => {
    e.preventDefault();
    const status = $('.status', form);
    if (!validate(form)) { if (status) { status.classList.remove('ok'); status.textContent = MSG.attention; } return; }
    if (status) { status.classList.add('ok'); status.textContent = form.dataset.preview; }
  });
}

// ---------- reveal (one style, once per element) and the route map
const io = 'IntersectionObserver' in window && !reduced ? new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return; e.target.classList.add('in', 'drawn'); io.unobserve(e.target);
}), { rootMargin: '0px 0px -8% 0px' }) : null;
for (const el of $$('.reveal,[data-map]')) io ? io.observe(el) : el.classList.add('in', 'drawn');

// ---------- quiet pointer tilt on pack shots (fine pointers only, no motion preference)
if (!reduced && matchMedia('(pointer: fine)').matches) for (const shot of $$('[data-tilt]')) {
  const img = $('img', shot); if (!img) continue;
  shot.addEventListener('pointermove', e => {
    const r = shot.getBoundingClientRect();
    img.style.setProperty('--ry', `${((e.clientX - r.left) / r.width - 0.5) * 10}deg`);
    img.style.setProperty('--rx', `${-((e.clientY - r.top) / r.height - 0.5) * 8}deg`);
  });
  shot.addEventListener('pointerleave', () => { img.style.setProperty('--ry', '0deg'); img.style.setProperty('--rx', '0deg'); });
}

// ---------- dialogs
for (const d of $$('dialog')) {
  d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-close]')) d.close(); });
  d.addEventListener('close', () => { $('video', d)?.pause(); d._opener?.focus(); });
}
const openDialog = (d, opener) => { d._opener = opener; d.showModal(); };

// ---------- product details
const pdata = $('#product-data') ? JSON.parse($('#product-data').textContent) : {};
const pdlg = $('#product-dialog');
document.addEventListener('click', e => {
  const b = e.target.closest('[data-product]'); if (!b || !pdlg) return;
  const p = pdata[b.dataset.product]; if (!p) return;
  $('#pd-title').textContent = `${p.brand}: ${p.inn} ${p.strength}`;
  const fig = $('#pd-figure'); fig.textContent = '';
  const pic = b.closest('.product')?.querySelector('picture'); if (pic) fig.append(pic.cloneNode(true));
  if (pic && p.img2) {
    const pic2 = pic.cloneNode(true);
    for (const el of pic2.querySelectorAll('source,img')) for (const at of ['srcset', 'src']) if (el.hasAttribute(at)) el.setAttribute(at, el.getAttribute(at).replace(`/${p.img}.`, `/${p.img2}.`));
    const im2 = pic2.querySelector('img'); if (im2) im2.alt = p.alt2 || ''; fig.append(pic2);
  }
  const facts = $('#pd-facts'); facts.textContent = '';
  for (const [k, v] of [['Brand', p.brand], ['INN', p.inn], ['Form', p.form], ['Strength', p.strength], ['Pack', p.pack], ['Therapy area', p.areaName], ['Status', p.rx]]) {
    const dt = document.createElement('dt'); dt.textContent = k; const dd = document.createElement('dd'); dd.textContent = v; facts.append(dt, dd);
  }
  const act = $('#pd-actions'); act.textContent = '';
  const a = document.createElement('a'); a.className = 'btn btn-primary';
  if (p.status === 'pipeline') { a.href = 'partners.html#enquiry'; a.textContent = 'Ask about development partnering'; }
  else { a.href = `partners.html?product=${b.dataset.product}#enquiry`; a.textContent = 'Ask about this product'; }
  act.append(a);
  openDialog(pdlg, b);
});
const prodSel = $('#prod'), qp = new URLSearchParams(location.search).get('product');
if (prodSel && qp) prodSel.value = qp;

// ---------- portfolio filter (also driven by #oncology style links)
const cat = $('#catalogue');
if (cat) {
  const btns = $$('[data-filter]'), status = $('#filter-status');
  const apply = f => {
    let n = 0;
    for (const c of $$('.product', cat)) {
      const show = f === 'all' || c.dataset.area.split(' ').includes(f);
      c.hidden = !show; if (show) { n++; c.classList.add('in'); }
    }
    btns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === f)));
    const name = btns.find(b => b.dataset.filter === f)?.textContent;
    status.textContent = f === 'all' ? MSG.filterAll(n) : MSG.filterSome(n, name);
  };
  btns.forEach(b => b.addEventListener('click', () => { apply(b.dataset.filter); history.replaceState(null, '', b.dataset.filter === 'all' ? location.pathname : `#${b.dataset.filter}`); }));
  const fromHash = () => { const h = location.hash.slice(1); if (btns.some(b => b.dataset.filter === h)) apply(h); };
  addEventListener('hashchange', fromHash); fromHash();
}

// ---------- video story slots
const vdlg = $('#video-dialog');
document.addEventListener('click', e => {
  const s = e.target.closest('.video-slot'); if (!s || !vdlg) return;
  const body = $('#vd-body'); body.textContent = '';
  $('#vd-title').textContent = s.dataset.title || 'Patient story';
  if (s.dataset.video) {
    const v = Object.assign(document.createElement('video'), { controls: true, src: s.dataset.video, preload: 'metadata' });
    v.style.width = '100%'; v.style.borderRadius = 'var(--r-card)';
    if (s.dataset.captions) v.append(Object.assign(document.createElement('track'), { kind: 'captions', src: s.dataset.captions, srclang: LANG, label: 'Captions' }));
    const n = document.createElement('p'); n.className = 'slot'; n.style.marginTop = 'var(--s3)'; n.textContent = s.dataset.title; body.append(v, n);
  } else {
    const p = document.createElement('p'); p.className = 'slot'; p.textContent = MSG.noVideo || MSG.fill; body.append(p);
  }
  openDialog(vdlg, $('button', s));
});

// ---------- calendar file (.ics): works offline, nothing leaves the device
function icsDownload(name, title, firstDate, time, rrule) {
  const pad = n => String(n).padStart(2, '0');
  const [h, m] = time.split(':');
  const stamp = new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z';
  const body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//BHS preview//EN', 'BEGIN:VEVENT',
    `UID:${crypto.randomUUID?.() ?? Date.now()}@bhs-preview`, `DTSTAMP:${stamp}`, `DTSTART:${firstDate.replaceAll('-', '')}T${pad(h)}${pad(m)}00`,
    `SUMMARY:${title}`, rrule && `RRULE:${rrule}`, 'BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${title}`, 'TRIGGER:PT0M', 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR'].filter(Boolean).join('\r\n');
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(new Blob([body], { type: 'text/calendar' })), download: name });
  document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
const isoDay = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const fmtDay = d => d.toLocaleDateString(LANG === 'es' ? 'es-PY' : 'en-US', { day: 'numeric', month: 'long', year: 'numeric' });

// ---------- named-patient request: one step at a time
const req = $('#npa-form');
if (req) {
  const steps = $$('.form-step', req), pills = $$('.stepper li', req);
  let i = 0;
  const show = (n, focus = true) => {
    i = Math.max(0, Math.min(steps.length - 1, n));
    steps.forEach((s, k) => s.classList.toggle('active', k === i));
    pills.forEach((p, k) => { p.classList.toggle('done', k < i); k === i ? p.setAttribute('aria-current', 'step') : p.removeAttribute('aria-current'); });
    if (focus) { const h = $('h2', steps[i]); h.tabIndex = -1; h.focus(); }
    if (i === steps.length - 1) fillReview();
  };
  req.addEventListener('click', e => {
    const b = e.target.closest('[data-go]'); if (!b) return;
    e.preventDefault();
    if (b.dataset.go === 'next' && !validate(steps[i])) return;
    show(i + (b.dataset.go === 'next' ? 1 : -1));
  });
  const role = $('#role'), note = $('#patient-note');
  role.addEventListener('change', () => {
    const patient = role.value === 'patient'; note.hidden = !patient;
    $$('[data-go="next"]', steps[0]).forEach(b => b.toggleAttribute('disabled', patient));
  });
  const ps = $('#product'); if (qp && ps) ps.value = qp;
  function fillReview() {
    const out = $('#review-list'); out.textContent = '';
    for (const el of $$('[data-review]', req)) {
      if (el.type !== 'file' && !el.value) continue;
      const dt = document.createElement('dt'); dt.textContent = el.dataset.review;
      const dd = document.createElement('dd');
      dd.textContent = el.type === 'file' ? ([...el.files].map(f => f.name).join(', ') || MSG.noFile) : (el.tagName === 'SELECT' ? el.options[el.selectedIndex].text : el.value);
      out.append(dt, dd);
    }
  }
  req.addEventListener('submit', e => {
    e.preventDefault();
    const status = $('.status', steps[steps.length - 1]);
    if (!validate(steps[steps.length - 1])) { status.textContent = MSG.attention; return; }
    status.classList.add('ok'); status.textContent = req.dataset.sent;
  });
  show(0, false);
}

// ---------- dose reminders with a neutral blister-grid week (no streaks, no points)
const rem = $('#reminders');
if (rem) {
  const days = JSON.parse(rem.dataset.days);
  let doses = store.get('doses', []);
  const list = $('#dose-list'), grid = $('#blister'), status = $('#rem-status');
  const render = () => {
    list.textContent = '';
    if (!doses.length) { const li = document.createElement('li'); li.className = 'muted'; li.textContent = rem.dataset.empty; list.append(li); }
    doses.forEach((d, k) => {
      const li = document.createElement('li'), span = document.createElement('span'), t = document.createElement('span');
      t.className = 'mono'; t.textContent = d.time; span.append(t, ' ', d.label); li.append(span);
      const del = Object.assign(document.createElement('button'), { className: 'linkish', type: 'button', textContent: MSG.remove });
      del.setAttribute('aria-label', `${MSG.remove} ${d.time} ${d.label}`);
      del.onclick = () => { doses.splice(k, 1); store.set('doses', doses); render(); status.textContent = MSG.removed; };
      li.append(del); list.append(li);
    });
    const taken = store.get('taken', {});
    grid.textContent = '';
    days.forEach(d => { const s = document.createElement('span'); s.className = 'day'; s.textContent = d; grid.append(s); });
    (doses.length ? doses : [{ time: '--:--' }]).forEach(d => days.forEach(day => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'cavity';
      const key = `${day}-${d.time}`; b.textContent = d.time;
      b.setAttribute('aria-pressed', String(!!taken[key])); b.setAttribute('aria-label', `${day} ${d.time}, ${taken[key] ? MSG.taken : MSG.notTaken}`);
      b.disabled = !doses.length;
      b.onclick = () => { taken[key] = !taken[key]; store.set('taken', taken); render(); };
      grid.append(b);
    }));
  };
  $('#dose-add').addEventListener('click', () => {
    if (!validate($('#dose-fields'))) return;
    doses.push({ time: $('#dose-time').value, label: $('#dose-label').value.trim() });
    doses.sort((a, b) => a.time.localeCompare(b.time)); store.set('doses', doses); render(); status.textContent = MSG.added;
  });
  $('#dose-ics').addEventListener('click', () => {
    if (!doses.length) { status.textContent = MSG.icsFirst; return; }
    doses.forEach((d, k) => icsDownload(`dose-${k + 1}.ics`, `${MSG.dose}: ${d.label}`, isoDay(new Date()), d.time, 'FREQ=DAILY'));
    status.textContent = MSG.icsDone;
  });
  $('#dose-clear').addEventListener('click', () => { doses = []; store.set('doses', []); store.set('taken', {}); render(); status.textContent = MSG.cleared; });
  render();
}

// ---------- refill planner: when does the pack run out, and when to be reminded
const rf = $('#refill-form');
if (rf) {
  const saved = store.get('refill', null);
  if (saved) { $('#rf-pack').value = saved.pack; $('#rf-day').value = saved.perDay; $('#rf-start').value = saved.start; $('#rf-lead').value = saved.lead; }
  else $('#rf-start').value = isoDay(new Date());
  let remindDay = null;
  rf.addEventListener('submit', e => {
    e.preventDefault();
    if (!validate(rf)) return;
    const pack = +$('#rf-pack').value, perDay = +$('#rf-day').value, lead = +$('#rf-lead').value;
    const start = new Date(`${$('#rf-start').value}T12:00:00`);
    const lastsDays = Math.floor(pack / perDay);               // whole days the pack covers
    const out = new Date(start); out.setDate(out.getDate() + lastsDays);
    remindDay = new Date(out); remindDay.setDate(remindDay.getDate() - lead);
    $('#rf-out').textContent = fmtDay(out); $('#rf-rem').textContent = fmtDay(remindDay);
    $('#refill-out').hidden = false; $('#rf-ics').hidden = false;
    store.set('refill', { pack, perDay, start: $('#rf-start').value, lead });
  });
  $('#rf-ics').addEventListener('click', () => {
    if (!remindDay) return;
    icsDownload('refill-reminder.ics', MSG.refill, isoDay(remindDay), '09:00');
    $('#rf-status').textContent = MSG.refillDone;
  });
}

// ---------- order tracking (demo: reference BHS-DEMO, code 123456)
const tf = $('#track-form');
if (tf) tf.addEventListener('submit', e => {
  e.preventDefault();
  const out = $('#track-out'); out.textContent = '';
  if (!validate(tf)) return;
  const ok = $('#tr-ref').value.trim().toUpperCase() === 'BHS-DEMO' && $('#tr-code').value.trim() === '123456';
  if (!ok) { const p = document.createElement('p'); p.className = 'error'; p.textContent = tf.dataset.nomatch; out.append(p); return; }
  const ol = document.createElement('ol'); ol.className = 'track';
  JSON.parse(tf.dataset.steps).forEach((s, k) => {
    const li = document.createElement('li'); li.className = k < 3 ? 'done' : k === 3 ? 'current' : '';
    const span = document.createElement('span'); span.textContent = s; li.append(span); ol.append(li);
  });
  const note = document.createElement('p'); note.className = 'small muted'; note.textContent = 'Demo order. [Courier and waybill link in the live service]';
  out.append(ol, note);
});

// ---------- verify a pack (demo code only; the live service checks the batch database)
const vf = $('#verify-form');
if (vf) vf.addEventListener('submit', e => {
  e.preventDefault();
  const out = $('#verify-out'); out.textContent = '';
  if (!validate(vf)) return;
  const code = $('#vcode').value.trim().toUpperCase();
  const box = document.createElement('div');
  if (code === 'BHS-DEMO-0001') {
    box.className = 'notice'; box.style.background = 'var(--green-soft)';
    box.innerHTML = '<p style="margin:0 0 var(--s2)"><span class="tag tag-ok">Demo result</span></p><dl class="facts"><dt>Product</dt><dd>Osimo 80 mg tablets</dd><dt>Batch</dt><dd class="mono">DEMO-0001</dd><dt>Expiry</dt><dd>[Demo: not a real batch]</dd><dt>Recall status</dt><dd>No recall on record (demo)</dd></dl>';
  } else {
    box.className = 'notice notice-urgent';
    box.innerHTML = '<p style="margin:0">This preview does not know that code. In the live service, an unknown code means: do not use the pack, and report it.</p>';
  }
  out.append(box);
});

// ---------- clinician calculators: show the result with its units; the formula sits under the button
const num = id => parseFloat(document.getElementById(id).value);
const bsa = $('#bsa');
if (bsa) bsa.addEventListener('submit', e => {
  e.preventDefault(); if (!validate(bsa)) return;
  const v = Math.sqrt(num('bsa-h') * num('bsa-w') / 3600);
  $('#bsa-out').textContent = `${v.toFixed(2)} m² (height ${num('bsa-h')} cm, weight ${num('bsa-w')} kg)`;
});
const crcl = $('#crcl');
if (crcl) crcl.addEventListener('submit', e => {
  e.preventDefault(); if (!validate(crcl)) return;
  const f = $('#cr-sex').value === 'f';
  const v = (140 - num('cr-age')) * num('cr-w') / (72 * num('cr-scr')) * (f ? 0.85 : 1);
  $('#crcl-out').textContent = `${v.toFixed(0)} mL/min (actual body weight${f ? ', female factor 0.85' : ''})`;
});
