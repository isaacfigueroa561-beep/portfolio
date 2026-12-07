// GET /api/session?id=cs_...  → what the welcome page needs to show after payment.
import { OFFERS, usd, TRIAL_CREDIT_DAYS } from '../lib/offers.js';
import { send } from '../lib/http.js';
import { stripe, stripeReady, ensureTrialCode } from '../lib/stripe.js';

export default async function handler(req, res) {
  const id = new URL(req.url, 'http://x').searchParams.get('id') || '';
  if (!/^cs_(test|live)_[A-Za-z0-9]+$/.test(id) || !stripeReady()) return send(res, 400, { error: 'Unknown session' });
  try {
    const s = await stripe('GET', `/checkout/sessions/${id}`);
    if (s.payment_status !== 'paid') return send(res, 402, { error: 'Not paid yet' });
    const offer = OFFERS[s.metadata?.offer];
    if (!offer) return send(res, 404, { error: 'Unknown package' });
    const out = {
      offer: s.metadata.offer,
      offerName: offer.name,
      firstName: String(s.metadata.name || '').split(' ')[0],
      paid: usd(s.amount_total || 0),
      balance: offer.deposit ? usd(offer.price - (s.amount_total || 0)) : '',
      turnaround: offer.turnaround,
      email: s.customer_details?.email || s.customer_email,
    };
    if (s.metadata.offer === 'basic') {
      out.trialCode = (await ensureTrialCode(s)).code;
      out.trialDays = TRIAL_CREDIT_DAYS;
    }
    return send(res, 200, out);
  } catch (e) {
    console.error('[session]', e.message);
    return send(res, 502, { error: 'Could not load your order' });
  }
}
