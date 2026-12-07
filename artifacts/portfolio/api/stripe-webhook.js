// POST /api/stripe-webhook  (Stripe → site)
// checkout.session.completed → "Paid, start" card (+ trial credit code for $150 trials)
// checkout.session.expired   → "Didn't finish checkout" card with Stripe's recovery link
import { OFFERS, usd, TRIAL_CREDIT_DAYS } from '../lib/offers.js';
import { readRawBody, send } from '../lib/http.js';
import { verifyWebhook, ensureTrialCode, stripeReady } from '../lib/stripe.js';
import { addCard, lines } from '../lib/trello.js';

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'Method not allowed' });
  if (!stripeReady() || !process.env.STRIPE_WEBHOOK_SECRET) return send(res, 503, { error: 'Not configured' });

  const raw = await readRawBody(req);
  if (!verifyWebhook(raw, req.headers['stripe-signature'], process.env.STRIPE_WEBHOOK_SECRET)) {
    return send(res, 400, { error: 'Bad signature' });
  }
  const event = JSON.parse(raw.toString('utf8'));
  const s = event.data?.object || {};
  const m = s.metadata || {};
  const offer = OFFERS[m.offer];
  if (!offer) return send(res, 200, { ignored: true }); // not one of ours

  try {
    if (event.type === 'checkout.session.completed' && s.payment_status === 'paid') {
      let trialCode = '';
      if (m.offer === 'basic') trialCode = (await ensureTrialCode(s)).code;
      const paid = usd(s.amount_total || 0);
      const deadline = m.deadline ? new Date(m.deadline + 'T17:00:00').toISOString() : undefined;
      await addCard('paid', {
        name: `💳 ${offer.name} · ${m.org || m.name} · ${paid}`,
        due: deadline,
        desc: lines([
          ['Package', `${offer.name}${offer.deposit ? ` (deposit paid, ${usd(offer.price - (s.amount_total || 0))} due on delivery)` : ''}`],
          ['Paid', `${paid}${s.total_details?.amount_discount ? ` (after ${usd(s.total_details.amount_discount)} credit)` : ''}`],
          ['Graphic', m.graphic],
          ['Name', m.name], ['Email', m.email], ['Phone', m.phone], ['Church / business', m.org],
          ['Needed by', m.deadline],
          ['Project', m.project],
          ['Includes', offer.summary], ['Turnaround', offer.turnaround],
          ['Trial credit code', trialCode && `${trialCode} ($150 off a package, ${TRIAL_CREDIT_DAYS} days)`],
          ['Stripe', `https://dashboard.stripe.com/${s.livemode ? '' : 'test/'}payments/${s.payment_intent}`],
        ]),
      });
    } else if (event.type === 'checkout.session.expired' && (s.customer_details?.email || s.customer_email)) {
      const url = s.after_expiration?.recovery?.url;
      await addCard('abandoned', {
        name: `⏳ Didn't finish: ${offer.name} · ${m.org || m.name}`,
        desc: lines([
          ['Name', m.name], ['Email', s.customer_details?.email || s.customer_email], ['Phone', m.phone],
          ['Church / business', m.org], ['Project', m.project],
          ['Finish-checkout link (send this)', url],
          ['Suggested message', `Hi ${String(m.name || '').split(' ')[0]}, your spot for the ${offer.name} is still open. Here's the link to finish whenever you're ready: ${url || ''}`],
        ]),
      });
    }
  } catch (e) {
    console.error('[stripe-webhook]', event.type, e.message);
    return send(res, 500, { error: 'Handler failed' }); // Stripe will retry
  }
  return send(res, 200, { received: true });
}
