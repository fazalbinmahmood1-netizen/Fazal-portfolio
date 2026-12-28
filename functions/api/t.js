// Private visitor counter: POST /api/t
// Adds one to a daily total in the D1 table "site_counts" (binding: DB). No cookies, no IP address, no visitor id is stored.
// Read by functions/api/stats.js for the owner's page at /stats/.

const EVENTS = new Set(['view', 'click', 'audit_start', 'audit_sent', 'calendar_shown', 'call_booked', 'book_open', 'book_sent']);
const SCHEMA = `CREATE TABLE IF NOT EXISTS site_counts (
  day TEXT NOT NULL, site TEXT NOT NULL, event TEXT NOT NULL, page TEXT NOT NULL, label TEXT NOT NULL DEFAULT '',
  n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (day, site, event, page, label)
)`;
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit|curl|python|wget/i;
const none = () => new Response(null, { status: 204, headers: { 'cache-control': 'no-store' } });

export async function onRequestPost({ request, env }) {
  const here = new URL(request.url);
  const origin = request.headers.get('origin');
  if (!origin || origin !== here.origin) return new Response(null, { status: 403 });
  if (BOT.test(request.headers.get('user-agent') || '') || !env.DB) return none();
  let b;
  try {
    const raw = await request.text();
    if (raw.length > 600) return none();
    b = JSON.parse(raw);
  } catch { return none(); }
  if (!b || !EVENTS.has(b.e)) return none();
  const page = typeof b.p === 'string' && /^\/[a-z0-9\-/]{0,120}$/.test(b.p) ? b.p : '/other';
  const label = b.e === 'click' && typeof b.l === 'string' ? b.l.replace(/[^\w &'+.,/:-]/g, '').trim().slice(0, 60) : '';
  const day = new Date(Date.now() + 5 * 3600_000).toISOString().slice(0, 10); // Pakistan time
  const site = here.hostname === 'fazalbinmahmood.com' ? 'live' : 'test';
  const rows = [[b.e, page, label]];
  // A visit is a page opened from outside the site.
  if (b.e === 'view' && b.v === 1) {
    const from = typeof b.r === 'string' && /^[a-z0-9.-]{3,60}$/.test(b.r) ? b.r.replace(/^www\./, '') : 'direct';
    rows.push(['visit', page, ''], ['source', '/', from], ['country', '/', (request.cf && request.cf.country) || 'unknown']);
  }
  const run = () => env.DB.batch(rows.map(([e, p, l]) => env.DB
    .prepare('INSERT INTO site_counts (day, site, event, page, label, n) VALUES (?,?,?,?,?,1) ON CONFLICT (day, site, event, page, label) DO UPDATE SET n = n + 1')
    .bind(day, site, e, p, l)));
  try { await run(); } catch {
    try { await env.DB.prepare(SCHEMA).run(); await run(); } catch (e) { console.error('count failed', e && e.message); }
  }
  return none();
}
export const onRequest = () => new Response(null, { status: 405 });
