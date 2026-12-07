// isaacfigueroa.com/start: pick a path → brief → Stripe checkout, or → 3 questions → booking calendar.
// Prices here are for display only; the server decides what Stripe charges (lib/offers.js).
(() => {
  const OFFERS = {
    basic: { name: 'Trial design', due: '$150', summary: 'One basic event, sermon, or social media graphic, ready to post. If you book a package within 30 days, the $150 comes off.', project: 'What’s the graphic for?' },
    essentials: { name: 'Essentials', due: '$1,100', summary: '2 key graphics, like a sermon series and an event. Each one sized for slides, title slide, lower third, social post, story, and YouTube thumbnail. 2 revision rounds, 5 business days.', project: 'What are the two graphics for?' },
    campaign: { name: 'Campaign', due: '$1,800', summary: '1 key graphic in every size, a 5-post social rollout plus stories, email header, web banner, print flyer, and a 30-second motion bumper. 3 revision rounds, 10 business days.', project: 'What are we launching?' },
    signature: { name: 'Signature Brand', due: '$1,500', dueNote: '50% deposit today · $1,500 on delivery · $3,000 total', summary: 'Logo suite, colors and fonts, brand guidelines PDF, social templates, and a launch graphic set, starting with a 1-on-1 kickoff call. 3–4 weeks.', project: 'Tell me about your church or business', cta: 'Pay deposit' },
  };
  const CALLS = {
    website: { eyebrow: 'Website · from $3,000', title: 'Let’s plan your site.', intro: 'Every site is different, so websites start with a short call. Answer three questions, pick a time, and I’ll send a clear scope and price after we talk.' },
    call: { eyebrow: 'Free call', title: 'Let’s talk.', intro: 'Three quick questions so I come to the call ready, then pick a time that works for you.' },
  };

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const steps = { pick: $('#step-pick'), buy: $('#step-buy'), call: $('#step-call') };
  const buyForm = $('#buy-form');
  const callForm = $('#call-form');

  function fill(scope, key, text) { $$(`[data-f="${key}"]`, scope).forEach((el) => { el.textContent = text || ''; }); }

  function show(id, offer, push = true) {
    Object.entries(steps).forEach(([k, el]) => { el.hidden = k !== id; });
    if (id === 'buy') {
      const o = OFFERS[offer];
      buyForm.offer.value = offer;
      fill(steps.buy, 'name', o.name);
      fill(steps.buy, 'due', o.due);
      fill(steps.buy, 'dueNote', o.dueNote || 'Paid in full today');
      fill(steps.buy, 'summary', o.summary);
      fill(steps.buy, 'projectLabel', o.project);
      fill(steps.buy, 'cta', o.cta || 'Continue to payment');
      $$('[data-only]', steps.buy).forEach((el) => { el.hidden = el.dataset.only !== offer; });
    }
    if (id === 'call') {
      const c = CALLS[offer];
      callForm.path.value = offer;
      fill(steps.call, 'callEyebrow', c.eyebrow);
      fill(steps.call, 'callTitle', c.title);
      fill(steps.call, 'callIntro', c.intro);
      $$('[data-only]', steps.call).forEach((el) => { el.hidden = el.dataset.only !== offer; });
    }
    if (push) history.pushState({ id, offer }, '', offer ? `/start/?p=${offer}` : '/start/');
    window.scrollTo(0, 0);
    const h = steps[id].querySelector('h1, h2');
    if (h && push) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }

  function route(push) {
    const p = new URLSearchParams(location.search).get('p');
    if (OFFERS[p]) show('buy', p, push);
    else if (CALLS[p]) show('call', p, push);
    else show('pick', null, push);
  }

  $$('.choice').forEach((btn) => btn.addEventListener('click', () => {
    const o = btn.dataset.offer;
    show(OFFERS[o] ? 'buy' : 'call', o);
  }));
  $$('[data-back]').forEach((b) => b.addEventListener('click', () => show('pick', null)));
  window.addEventListener('popstate', () => route(false));

  // Keep what people typed if they bounce between packages.
  const KEEP = ['name', 'email', 'org', 'phone'];
  function remember(form) { try { const d = {}; KEEP.forEach((k) => { d[k] = form[k]?.value || ''; }); sessionStorage.setItem('if-start', JSON.stringify(d)); } catch {} }
  function restore(form) { try { const d = JSON.parse(sessionStorage.getItem('if-start') || '{}'); KEEP.forEach((k) => { if (d[k] && form[k] && !form[k].value) form[k].value = d[k]; }); } catch {} }
  [buyForm, callForm].forEach((f) => { restore(f); f.addEventListener('input', () => remember(f)); });

  function fail(form, msg, field) {
    $('.status', form).textContent = msg;
    $$('[aria-invalid]', form).forEach((el) => el.removeAttribute('aria-invalid'));
    const el = field && form.querySelector(`[name="${field}"]`);
    if (el) { el.setAttribute('aria-invalid', 'true'); el.focus(); }
  }

  async function post(url, body) {
    const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) throw Object.assign(new Error(data.error || 'Something went wrong. Please try again.'), { field: data.field });
    return data;
  }

  buyForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const f = buyForm;
    const offer = f.offer.value;
    const body = {
      offer, name: f.name.value, email: f.email.value, org: f.org.value, phone: f.phone.value,
      project: f.project.value, deadline: f.deadline.value, agree: f.agree.checked, company: f.company.value,
      graphic: offer === 'basic' ? (f.querySelector('[name=graphic]:checked')?.value || '') : '',
    };
    if (offer === 'basic' && !body.graphic) return fail(f, 'Pick which graphic you want.', 'graphic');
    if (!body.name.trim()) return fail(f, 'Add your name.', 'name');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(body.email.trim())) return fail(f, 'Add a valid email.', 'email');
    if (!body.project.trim()) return fail(f, 'Tell me a little about the project.', 'project');
    if (!body.agree) return fail(f, 'Please agree to the terms to continue.', 'agree');
    const btn = $('button[type=submit]', f);
    btn.disabled = true;
    $('.status', f).textContent = 'Opening secure checkout…';
    try {
      const { url } = await post('/api/checkout', body);
      location.href = url;
    } catch (err) {
      btn.disabled = false;
      fail(f, err.message, err.field);
    }
  });

  callForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const f = callForm;
    const body = {
      path: f.path.value, name: f.name.value, email: f.email.value, org: f.org.value, phone: f.phone.value,
      kind: f.kind.value, need: f.need.value, budget: f.budget.value, timeline: f.timeline.value, company: f.company.value,
      addons: $$('[name=addons]:checked', f).map((c) => c.value),
    };
    if (!body.name.trim()) return fail(f, 'Add your name.', 'name');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(body.email.trim())) return fail(f, 'Add a valid email.', 'email');
    if (!body.need.trim()) return fail(f, 'Tell me what you need.', 'need');
    const btn = $('button[type=submit]', f);
    btn.disabled = true;
    $('.status', f).textContent = 'Opening my calendar…';
    try {
      const { bookingUrl } = await post('/api/lead', body);
      location.href = bookingUrl;
    } catch (err) {
      btn.disabled = false;
      fail(f, err.message, err.field);
    }
  });

  if (new URLSearchParams(location.search).get('canceled')) {
    setTimeout(() => { $('.status', buyForm).textContent = 'No charge was made. Your details are still here whenever you’re ready.'; }, 0);
  }
  route(false);
})();
