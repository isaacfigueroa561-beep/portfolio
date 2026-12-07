// Minimal Stripe REST client (no SDK): form-encoded requests and webhook signature checks.
import crypto from 'node:crypto';

const API = 'https://api.stripe.com/v1';

export const stripeReady = () => Boolean(process.env.STRIPE_SECRET_KEY);

// Test keys on the live site would send real clients to a checkout that can't take real money.
// Until live keys are in, production treats a test key as "checkout not open yet".
// Set STRIPE_ALLOW_TEST_CHECKOUT=true in Vercel to try test checkout on the live site on purpose.
export const checkoutOpen = () => {
  const key = process.env.STRIPE_SECRET_KEY || '';
  if (!key) return false;
  const testKey = /^(sk|rk)_test_/.test(key);
  if (testKey && process.env.VERCEL_ENV === 'production' && process.env.STRIPE_ALLOW_TEST_CHECKOUT !== 'true') return false;
  return true;
};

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

