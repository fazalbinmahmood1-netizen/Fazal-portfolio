// Book PDF endpoint: POST /api/book
// A reader gives an email address and gets the link to the PDF of "Websites That Sell".
// Saves each address once in the D1 database "fazal-leads" (binding: DB), table book_readers.
// Contract with public/assets/lead.js: success returns { ok: true, url }.
// A form post without JavaScript is answered with a redirect to /book/pdf/.
// A new reader is also sent to the Worker "fazal-lead-mailer" (binding: MAILER) as an alert.
// A failed save or alert never keeps the book from the reader.

const PDF = '/downloads/websites-that-sell.pdf';
const MAX_BODY = 4_000;
const MAX_PER_HOUR = 10;

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

const SCHEMA = `CREATE TABLE IF NOT EXISTS book_readers (
  id TEXT PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL,
  last_at TEXT NOT NULL,
  downloads INTEGER NOT NULL DEFAULT 1,
  source TEXT,
  country TEXT,
  ip_hash TEXT,
  user_agent TEXT
)`;

export async function onRequestPost({ request, env, waitUntil }) {
  const here = new URL(request.url);
  const origin = request.headers.get('origin');
  if (origin && new URL(origin).host !== here.host) return json({ ok: false, error: 'Not allowed.' }, 403);

  const type = request.headers.get('content-type') || '';
  const isForm = type.includes('application/x-www-form-urlencoded') || type.includes('multipart/form-data');
  // saved tells a test whether the address reached the database. The reader gets the book either way.
  let saved = false;
  const done = () => (isForm ? Response.redirect(new URL('/book/pdf/', here).href, 303) : json({ ok: true, url: PDF, saved }));
  const fail = (message, status = 400) =>
    isForm ? Response.redirect(new URL('/book/?pdf=retry#pdf', here).href, 303) : json({ ok: false, error: message }, status);

  let body = {};
  try {
    if (isForm) body = Object.fromEntries(await request.formData());
    else if (type.includes('application/json')) {
      const raw = await request.text();
      if (raw.length > MAX_BODY) return fail('Request too large.', 413);
      body = JSON.parse(raw);
    } else return fail('Unsupported request.', 415);
  } catch { return fail('Unsupported request.'); }

  const s = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
  const email = s(body.email, 254).toLowerCase();
  const source = s(body.source, 200).replace(/[^\w\-/.]/g, '') || null;

  // Bots: hidden field filled, or sent impossibly fast. Pretend success, save nothing.
  const tooFast = Number(body.startedAt) && Date.now() - Number(body.startedAt) < 1500;
  if (s(body.company, 200) || tooFast) return done();
  if (!/^[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+$/.test(email)) return fail('Enter an email like name@example.com.');

  const db = env.DB;
  if (!db) { console.error('book: no database binding'); return done(); }

  let fresh = false;
  const id = 'BK-' + crypto.randomUUID().slice(0, 8).toUpperCase();
  const now = new Date().toISOString();
  const country = request.cf?.country || null;
  try {
    await db.prepare(SCHEMA).run();
    const ip = request.headers.get('cf-connecting-ip') || '';
    const ipHash = ip ? (await sha256(ip + '|fazal-book')).slice(0, 32) : null;
    if (ipHash) {
      const hourAgo = new Date(Date.now() - 3600_000).toISOString();
      const { n } = await db.prepare('SELECT COUNT(*) AS n FROM book_readers WHERE ip_hash = ? AND created_at > ?').bind(ipHash, hourAgo).first();
      if (n >= MAX_PER_HOUR) return fail('Too many requests from this connection. Please try again later.', 429);
    }
    const prev = await db.prepare('SELECT id FROM book_readers WHERE email = ?').bind(email).first();
    if (prev) {
      await db.prepare('UPDATE book_readers SET last_at = ?, downloads = downloads + 1 WHERE email = ?').bind(now, email).run();
    } else {
      await db
        .prepare('INSERT INTO book_readers (id, email, created_at, last_at, source, country, ip_hash, user_agent) VALUES (?,?,?,?,?,?,?,?)')
        .bind(id, email, now, now, source, country, ipHash, s(request.headers.get('user-agent'), 300) || null)
        .run();
      fresh = true;
    }
    saved = true;
  } catch (e) { console.error('book: save failed', e && e.message); return done(); }

  // Addresses at example.com are test addresses: saved, but no alert.
  if (fresh && env.MAILER && !/@example\.(com|org|net)$/.test(email)) {
    const lead = { id, createdAt: now, name: 'Book reader', email, phone: '', website: '', service: 'Free book PDF', budget: 'Not asked', country };
    waitUntil(
      env.MAILER.fetch('https://mailer/notify', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(lead) })
        .then(async (r) => { if (!r.ok) console.error('book alert failed', r.status, await r.text()); })
        .catch((e) => console.error('book alert failed', e && e.message)),
    );
  }
  return done();
}

export const onRequest = () => json({ ok: false, error: 'Method not allowed.' }, 405);
