// POST /api/checkout  { offer, name, email, phone, org, project, deadline, agree, company }
// Creates a Stripe Checkout Session for a package and returns its URL.
import { OFFERS, amountDueNow } from '../lib/offers.js';
import { readJson, send, siteUrl, clean, isEmail, rateLimited } from '../lib/http.js';
import { stripe, stripeReady } from '../lib/stripe.js';

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'Method not allowed' });
  if (rateLimited(req)) return send(res, 429, { error: 'Too many tries. Please wait a few minutes.' });

  const b = await readJson(req);
  if (!b) return send(res, 400, { error: 'Bad request' });
  if (b.company) return send(res, 200, { url: '/start/thanks/' }); // honeypot

  const offerId = clean(b.offer, 40);
  const offer = OFFERS[offerId];
  if (!offer) return send(res, 400, { error: 'Pick a package first.' });

  const f = {
    name: clean(b.name, 120),
    email: clean(b.email, 200).toLowerCase(),
    phone: clean(b.phone, 40),
    org: clean(b.org, 160),
    project: clean(b.project, 480),
    deadline: clean(b.deadline, 40),
  };
  if (!f.name) return send(res, 400, { error: 'Add your name.', field: 'name' });
  if (!isEmail(f.email)) return send(res, 400, { error: 'Add a valid email.', field: 'email' });
  if (!f.project) return send(res, 400, { error: 'Tell me a little about the project.', field: 'project' });
  if (b.agree !== true) return send(res, 400, { error: 'Please agree to the terms to continue.', field: 'agree' });

  const site = siteUrl(req);
  const due = amountDueNow(offer);

  if (!stripeReady()) {
    if (process.env.VERCEL_ENV === 'production') {
      // Live site before Stripe is connected: the page already emailed Isaac the brief.
      return send(res, 503, { error: 'Online checkout opens soon. I got your details and will email you an invoice within one business day.', notified: true });
    }
    // Local preview without Stripe keys: skip payment and show the welcome page.
    return send(res, 200, { url: `${site}/start/thanks/?demo=${offerId}&name=${encodeURIComponent(f.name.split(' ')[0])}`, demo: true });
  }

  try {
    const session = await stripe('POST', '/checkout/sessions', {
      mode: 'payment',
      customer_email: f.email,
      customer_creation: 'always',
      allow_promotion_codes: true,
      billing_address_collection: 'auto',
      invoice_creation: { enabled: true, invoice_data: { description: `${offer.name} · isaacfigueroa.com` } },
      line_items: {
        0: {
          quantity: 1,
          price_data: {
            currency: 'usd',
            unit_amount: due,
            product_data: {
              name: offer.deposit ? `${offer.name} (50% deposit)` : offer.name,
              description: offer.summary.slice(0, 300),
            },
          },
        },
      },
      // Stripe keeps a recovery link when someone leaves checkout; the webhook files it in Trello.
      expires_at: Math.floor(Date.now() / 1000) + 3 * 3600,
      after_expiration: { recovery: { enabled: true, allow_promotion_codes: true } },
      custom_text: {
        submit: { message: 'If the first draft isn’t right, I’ll redo it free. You own every file.' },
      },
      metadata: { offer: offerId, ...f },
      payment_intent_data: { description: `${offer.name} for ${f.org || f.name}`, metadata: { offer: offerId } },
      success_url: `${site}/start/thanks/?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${site}/start/?p=${offerId}&canceled=1`,
    });
    return send(res, 200, { url: session.url });
  } catch (e) {
    console.error('[checkout]', e.message);
    return send(res, 502, { error: 'Checkout is having a moment. Please try again, or email figgycrtv@gmail.com.' });
  }
}
