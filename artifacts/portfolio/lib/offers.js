// The single source of truth for what isaacfigueroa.com/start sells.
// Prices are in cents and only ever read on the server: the browser sends an offer id, never a price.

export const OFFERS = {
  basic: {
    name: 'Trial design',
    price: 15000,
    summary: 'One basic event, sermon, or social media graphic.',
    turnaround: '3 business days',
  },
  essentials: {
    name: 'Essentials',
    price: 110000,
    summary: '2 key graphics, each sized for slides, title slide, lower third, social post, story, and YouTube thumbnail. 2 revision rounds.',
    turnaround: '5 business days',
  },
  campaign: {
    name: 'Campaign',
    price: 180000,
    summary: '1 key graphic in every size, 5-post social rollout plus stories, email header, web banner, print flyer, 30-second motion bumper. 3 revision rounds.',
    turnaround: '10 business days',
  },
  signature: {
    name: 'Signature Brand',
    price: 300000,
    deposit: 0.5,
    summary: 'Logo suite, colors and fonts, brand guidelines PDF, social templates, launch graphic set, 1-on-1 kickoff call.',
    turnaround: '3–4 weeks',
  },
};

// Website builds are scoped on a call first, so they are not sold at checkout.
export const CALL_OFFERS = ['website', 'call'];

export const TRIAL_GRAPHICS = ['Event graphic', 'Sermon graphic', 'Social media graphic'];

export const TRIAL_CREDIT_CENTS = 15000;
export const TRIAL_CREDIT_DAYS = 30;

export const BOOKING_URL = 'https://calendar.app.google/yTHxRTbA7ZZ2jBc76';

export function amountDueNow(offer) {
  return offer.deposit ? Math.round(offer.price * offer.deposit) : offer.price;
}

export const usd = (cents) =>
  '$' + (cents / 100).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 2 });
