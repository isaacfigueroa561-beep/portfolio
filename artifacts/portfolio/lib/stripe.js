// Minimal Stripe REST client (no SDK): form-encoded requests and webhook signature checks.
import crypto from 'node:crypto';

const API = 'https://api.stripe.com/v1';

export const stripeReady = () => Boolean(process.env.STRIPE_SECRET_KEY);

function encode(obj, prefix = '', out = []) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null) continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (typeof v === 'object') encode(v, key, out);
    else out.push(`${encodeURIComponent(key)}=${encodeURIComponent(String(v))}`);
  }
  return out.join('&');
}

export async function stripe(method, path, params, { idempotencyKey } = {}) {
  const headers = {
    Authorization: `Bearer ${process.env.STRIPE_SECRET_KEY}`,
    'Content-Type': 'application/x-www-form-urlencoded',
    // Pinned so request shapes (e.g. promotion_codes[coupon]) don't change under us.
    'Stripe-Version': '2024-06-20',
  };
  if (idempotencyKey) headers['Idempotency-Key'] = idempotencyKey;
  let url = API + path;
  let body;
  if (params && method === 'GET') url += '?' + encode(params);
  else if (params) body = encode(params);
  const r = await fetch(url, { method, headers, body });
  const data = await r.json();
  if (!r.ok) {
    const err = new Error(data?.error?.message || `Stripe ${r.status}`);
    err.status = r.status;
    err.code = data?.error?.code;
    throw err;
  }
  return data;
}

// Verifies the Stripe-Signature header (v1 scheme, 5-minute tolerance).
export function verifyWebhook(rawBody, header, secret, toleranceSec = 300) {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(
    header.split(',').map((p) => p.split('=')).filter((p) => p.length === 2).map(([k, v]) => [k.trim(), v])
  );
  const sigs = header.split(',').filter((p) => p.startsWith('v1=')).map((p) => p.slice(3));
  const t = Number(parts.t);
  if (!t || !sigs.length) return false;
  if (Math.abs(Date.now() / 1000 - t) > toleranceSec) return false;
  const expected = crypto.createHmac('sha256', secret).update(`${t}.${rawBody.toString('utf8')}`).digest('hex');
  return sigs.some((s) => s.length === expected.length && crypto.timingSafeEqual(Buffer.from(s), Buffer.from(expected)));
}

// $150 trial credit: one coupon, one single-use promotion code per trial purchase.
import { TRIAL_CREDIT_CENTS, TRIAL_CREDIT_DAYS, OFFERS } from './offers.js';
const COUPON_ID = 'trial-credit-150';

export function trialCodeFor(sessionId) {
  return 'TRIAL-' + crypto.createHash('sha256').update(sessionId).digest('hex').slice(0, 6).toUpperCase();
}

export async function ensureTrialCode(session) {
  const code = trialCodeFor(session.id);
  const found = await stripe('GET', '/promotion_codes', { code, limit: 1 });
  if (found.data?.length) return found.data[0];
  try {
    await stripe('GET', `/coupons/${COUPON_ID}`);
  } catch (e) {
    if (e.status !== 404) throw e;
    await stripe('POST', '/coupons', {
      id: COUPON_ID, name: '$150 trial credit', amount_off: TRIAL_CREDIT_CENTS, currency: 'usd', duration: 'once',
    }, { idempotencyKey: 'coupon-' + COUPON_ID });
  }
  return stripe('POST', '/promotion_codes', {
    coupon: COUPON_ID,
    code,
    max_redemptions: 1,
    expires_at: Math.floor(Date.now() / 1000) + TRIAL_CREDIT_DAYS * 86400,
    restrictions: { minimum_amount: OFFERS.essentials.price, minimum_amount_currency: 'usd' },
    metadata: { from_session: session.id },
  }, { idempotencyKey: 'promo-' + session.id });
}
