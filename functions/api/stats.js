// Totals for the owner's page at /stats/: GET /api/stats?days=30&site=live with the header x-key.
// Only the SHA-256 of the key is kept here. The key itself is a random 256 bit value that only the owner has.
const KEY_HASH = '1ce0cd213980113b1c8c2dbd523e814969940e0d78cbe6e10d7bebe040414a94';
const json = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });

export async function onRequestGet({ request, env }) {
  const key = request.headers.get('x-key') || '';
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key));
  if ([...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('') !== KEY_HASH) return json({ ok: false, error: 'This link is not valid.' }, 403);
  const q = new URL(request.url).searchParams;
  const days = [1, 7, 30, 90].includes(Number(q.get('days'))) ? Number(q.get('days')) : 30;
  const site = q.get('site') === 'test' ? 'test' : 'live';
  const from = new Date(Date.now() + 5 * 3600_000 - (days - 1) * 86400_000).toISOString().slice(0, 10);
  try {
    const [a, b] = await env.DB.batch([
      env.DB.prepare('SELECT event, page, label, SUM(n) AS n FROM site_counts WHERE site = ? AND day >= ? GROUP BY event, page, label ORDER BY n DESC LIMIT 3000').bind(site, from),
      env.DB.prepare("SELECT day, event, SUM(n) AS n FROM site_counts WHERE site = ? AND day >= ? AND event IN ('visit','audit_sent','call_booked','book_sent') GROUP BY day, event ORDER BY day").bind(site, from),
    ]);
    return json({ ok: true, days, site, from, rows: a.results, daily: b.results });
  } catch (e) {
    if (/no such table/i.test(String(e && e.message))) return json({ ok: true, days, site, from, rows: [], daily: [] });
    console.error('stats failed', e && e.message);
    return json({ ok: false, error: 'The numbers could not be loaded. Please try again.' }, 500);
  }
}
