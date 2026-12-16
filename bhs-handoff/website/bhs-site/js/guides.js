// Health guides: monthly self-check reminder (calendar file + local log) and a back-pain diary.
// Plain script, no dependencies. Nothing is sent anywhere; everything stays in this browser's localStorage.
(() => {
const $ = (s, el = document) => el.querySelector(s);
const read = k => { try { return JSON.parse(localStorage.getItem(k)) || []; } catch { return []; } };
const write = (k, v) => localStorage.setItem(k, JSON.stringify(v));
const say = (root, msg, ok = true) => { const s = $('[data-status]', root); if (s) { s.textContent = msg; s.classList.toggle('ok', ok); } };
const showErr = (form, msg) => { const e = $('[data-err]', form); if (!e) return; e.textContent = msg; e.hidden = !msg; };
const iso = d => d.toISOString().slice(0, 10);

// ---- breast health: monthly reminder
const bh = $('[data-guide="breast"]');
if (bh) {
  const KEY = 'bhs-breast-checks';
  const form = $('[data-reminder]', bh), list = $('[data-checks]', bh);
  const draw = () => {
    const rows = read(KEY).slice(-6).reverse();
    list.innerHTML = rows.length ? rows.map(d => `<li>${d}</li>`).join('') : '<li class="muted">No checks logged yet.</li>';
  };
  form.addEventListener('submit', e => {
    e.preventDefault();
    const day = Number(form.day.value), time = form.time.value;
    if (!Number.isInteger(day) || day < 1 || day > 28) { showErr(form, 'Enter a day from 1 to 28.'); form.day.focus(); return; }
    if (!time) { showErr(form, 'Choose a time.'); form.time.focus(); return; }
    showErr(form, '');
    const now = new Date(), start = new Date(now.getFullYear(), now.getMonth() + (now.getDate() > day ? 1 : 0), day);
    const stamp = d => d.toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z';
    const [h, m] = time.split(':');
    const dt = `${start.getFullYear()}${String(start.getMonth() + 1).padStart(2, '0')}${String(day).padStart(2, '0')}T${h}${m}00`;
    const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Bio Health Sciences//Health guides//EN', 'BEGIN:VEVENT',
      `UID:breast-check-${dt}@bhsplc.com`, `DTSTAMP:${stamp(now)}`, `DTSTART:${dt}`, 'RRULE:FREQ=MONTHLY',
      'SUMMARY:Monthly breast check', 'DESCRIPTION:Look at and feel your breasts. If you notice a change, book a visit with a doctor.',
      'BEGIN:VALARM', 'TRIGGER:PT0S', 'ACTION:DISPLAY', 'DESCRIPTION:Monthly breast check', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })), download: 'monthly-breast-check.ics' });
    document.body.append(a); a.click(); a.remove();
    say(bh, 'Calendar file downloaded. Open it to add the monthly reminder.');
  });
  $('[data-logcheck]', bh).addEventListener('click', () => {
    const rows = read(KEY), today = iso(new Date());
    if (!rows.includes(today)) rows.push(today);
    write(KEY, rows); draw(); say(bh, 'Saved on this device.');
  });
  draw();
}

// ---- back pain: diary
const dd = $('[data-guide="diary"]');
if (dd) {
  const KEY = 'bhs-back-diary';
  const form = $('[data-diary]', dd), body = $('[data-rows]', dd);
  const cell = v => (v === '' || v == null) ? '' : String(v).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const draw = () => {
    const rows = read(KEY).slice(-14).reverse();
    body.innerHTML = rows.length ? rows.map(r => `<tr><td>${cell(r.date)}</td><td>${cell(r.back)}</td><td>${cell(r.leg)}</td><td>${cell(r.walk)}</td><td>${cell(r.sleep)}</td><td>${cell(r.meds)}</td></tr>`).join('')
      : '<tr><td colspan="6" class="muted">No days saved yet.</td></tr>';
  };
  form.addEventListener('submit', e => {
    e.preventDefault();
    for (const f of [form.back, form.leg]) {
      const n = Number(f.value);
      if (f.value === '' || !Number.isInteger(n) || n < 0 || n > 10) { showErr(form, 'Enter a whole number from 0 to 10 for back pain and leg pain.'); f.focus(); return; }
    }
    showErr(form, '');
    const rows = read(KEY).filter(r => r.date !== iso(new Date()));
    rows.push({ date: iso(new Date()), back: form.back.value, leg: form.leg.value, walk: form.walk.value, sleep: form.sleep.value, meds: form.meds.value.trim() });
    write(KEY, rows); form.reset(); draw(); say(dd, 'Saved on this device.');
  });
  $('[data-print]', dd).addEventListener('click', () => print());
  $('[data-clear]', dd).addEventListener('click', () => { localStorage.removeItem(KEY); draw(); say(dd, 'Diary cleared from this device.'); });
  draw();
}
})();
