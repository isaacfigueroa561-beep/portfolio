// POST /api/lead  { path: 'website' | 'systems' | 'call', name, email, phone, org, kind, need, budget, timeline, addons[] }
// Files a call request in Trello, then the page sends the visitor to the booking calendar.
import { BOOKING_URL } from '../lib/offers.js';
import { readJson, send, clean, isEmail, rateLimited } from '../lib/http.js';
import { addCard, lines } from '../lib/trello.js';

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'Method not allowed' });
  if (rateLimited(req)) return send(res, 429, { error: 'Too many tries. Please wait a few minutes.' });

  const b = await readJson(req);
  if (!b) return send(res, 400, { error: 'Bad request' });
  if (b.company) return send(res, 200, { bookingUrl: BOOKING_URL }); // honeypot

  const path = ['website', 'systems'].includes(b.path) ? b.path : 'call';
  const f = {
    name: clean(b.name, 120),
    email: clean(b.email, 200).toLowerCase(),
    phone: clean(b.phone, 40),
    org: clean(b.org, 160),
    kind: clean(b.kind, 60),
    need: clean(b.need, 2000),
    budget: clean(b.budget, 60),
    timeline: clean(b.timeline, 60),
    addons: Array.isArray(b.addons) ? b.addons.map((a) => clean(a, 40)).filter(Boolean).slice(0, 4) : [],
  };
  if (!f.name) return send(res, 400, { error: 'Add your name.', field: 'name' });
  if (!isEmail(f.email)) return send(res, 400, { error: 'Add a valid email.', field: 'email' });
  if (!f.need) return send(res, 400, { error: 'Tell me what you need.', field: 'need' });

  try {
    await addCard('lead', {
      name: `${{ website: '🌐 Website', systems: '⚙️ System', call: '📞 Call' }[path]} · ${f.org || f.name}`,
      desc: lines([
        ['Name', f.name], ['Email', f.email], ['Phone', f.phone], ['Business / organization', f.org],
        ['Type', f.kind], ['Budget', f.budget], ['Timeline', f.timeline],
        ['Interested add-ons', f.addons.join(', ')],
        ['What they need', f.need],
        ['Next step', 'They were sent to the booking calendar. If no call shows up within a day, reach out.'],
      ]),
    });
  } catch (e) {
    console.error('[lead]', e.message); // never block the visitor from booking
  }
  return send(res, 200, { bookingUrl: BOOKING_URL });
}
