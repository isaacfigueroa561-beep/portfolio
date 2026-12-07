// Isaac's private back office. Clients never see Trello: the site only writes cards here.
// Env: TRELLO_KEY, TRELLO_TOKEN (Figgy account), and one list id per stage.

const API = 'https://api.trello.com/1';

export const LISTS = {
  lead: 'TRELLO_LIST_LEADS',        // 📥 New leads (call requests)
  paid: 'TRELLO_LIST_PAID',         // 💳 Paid, start
  abandoned: 'TRELLO_LIST_FOLLOW_UP', // ⏳ Didn't finish checkout
};

export const trelloReady = () => Boolean(process.env.TRELLO_KEY && process.env.TRELLO_TOKEN);

export async function addCard(stage, { name, desc, due }) {
  const listId = process.env[LISTS[stage]];
  if (!trelloReady() || !listId) {
    console.warn(`[trello] not configured for "${stage}", card skipped: ${name}`);
    return null;
  }
  const params = new URLSearchParams({
    key: process.env.TRELLO_KEY,
    token: process.env.TRELLO_TOKEN,
    idList: listId,
    name: name.slice(0, 250),
    desc: desc.slice(0, 15000),
    pos: 'top',
  });
  if (due) params.set('due', due);
  const r = await fetch(`${API}/cards?${params}`, { method: 'POST' });
  if (!r.ok) throw new Error(`Trello ${r.status}: ${await r.text()}`);
  return r.json();
}

export const lines = (pairs) =>
  pairs.filter(([, v]) => v).map(([k, v]) => `**${k}:** ${v}`).join('\n');
