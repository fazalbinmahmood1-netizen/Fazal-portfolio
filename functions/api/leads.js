// Audit form endpoint: POST /api/leads
// Saves each request in the D1 database "fazal-leads" (binding: DB).
// Contract with public/assets/audit.js: success returns { ok: true, requestId }.
// After saving, it asks the Worker "fazal-lead-mailer" (binding: MAILER) to email an alert.
// A failed alert never fails the request: the lead is already saved.

// The page the form was sent from. Shown to the owner as "Help with".
const SERVICES = {
  'free-audit': 'Free audit page', contact: 'Contact page', 'web-development': 'Web development', 'web-design': 'Website design',
  'shopify-development': 'Shopify development', 'shopify-redesign': 'Shopify redesign', 'ui-ux-design': 'UI/UX design',
  'custom-development': 'Custom website development', 'custom-functionality': 'Custom Shopify features', 'shopify-migration': 'Shopify migration',
  'conversion-rate-optimisation': 'Conversion rate optimization', 'meta-ads': 'Meta ads', 'ecommerce-marketing': 'Ecommerce marketing',
  seo: 'SEO', 'shopify-seo': 'Shopify SEO', 'agency-partnerships': 'Agency partnerships',
  website: 'Website design', uiux: 'UI/UX design', meta: 'Meta ads', combined: 'Website + Meta ads',
};
const BUDGETS = new Set(['under500', '500-1500', '1500-3000', '3000plus', 'unsure']);
const MAX_BODY = 10_000;
const MAX_PER_HOUR = 5;

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });

const fail = (message, status = 400) => json({ ok: false, error: message }, status);

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

const SCHEMA = `CREATE TABLE IF NOT EXISTS leads (
  id TEXT PRIMARY KEY,
  submission_id TEXT UNIQUE,
  created_at TEXT NOT NULL,
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  phone TEXT,
  website TEXT,
  service TEXT NOT NULL,
  budget TEXT NOT NULL,
  country TEXT,
  ip_hash TEXT,
  user_agent TEXT,
  status TEXT NOT NULL DEFAULT 'new'
)`;

export async function onRequestPost({ request, env, waitUntil }) {
  // Same-origin browsers only.
  const origin = request.headers.get('origin');
  if (origin && new URL(origin).host !== new URL(request.url).host) return fail('Not allowed.', 403);
  if (!(request.headers.get('content-type') || '').includes('application/json')) return fail('Unsupported request.', 415);

  const raw = await request.text();
  if (raw.length > MAX_BODY) return fail('Request too large.', 413);
  let body;
  try { body = JSON.parse(raw); } catch { return fail('Unsupported request.'); }

  const s = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
  const name = s(body.name, 100);
  const email = s(body.email, 254).toLowerCase();
  const phone = s(body.phone, 40);
  let website = s(body.website, 2048);
  const service = s(body.service, 40);
  const budget = s(body.budget, 20);
  const submissionId = s(body.submissionId, 64);

  // Bots: hidden honeypot field filled, or form sent impossibly fast. Pretend success.
  const tooFast = Number(body.startedAt) && Date.now() - Number(body.startedAt) < 3000;
  if (s(body.website_confirm, 200) || tooFast) return json({ ok: true, requestId: 'AR-' + crypto.randomUUID().slice(0, 8).toUpperCase() });

  if (name.length < 2 || /[\x00-\x1f]/.test(name)) return fail('Please enter at least two characters for your name.');
  if (!/^[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+$/.test(email)) return fail('Enter an email like name@example.com.');
  if (phone && !/^[+\d\s().-]{6,40}$/.test(phone)) return fail('Enter a phone number with country code, or leave it blank.');
  if (!Object.hasOwn(SERVICES, service)) return fail('Please reload the page and try again.');
  if (!BUDGETS.has(budget)) return fail('Choose a budget range, or select “Not sure yet”.');
  if (body.consent !== true) return fail('Please allow me to contact you about this audit.');
  if (website) {
    try {
      const u = new URL(/^[a-z][a-z\d+.-]*:/i.test(website) ? website : 'https://' + website);
      if (!['https:', 'http:'].includes(u.protocol) || !u.hostname.includes('.') || u.username || u.password) throw 0;
      website = u.href;
    } catch { return fail('Enter a website like example.com, or leave it blank.'); }
  }

  const db = env.DB;
  if (!db) return fail('Your request could not be saved right now. Please email info@xylosolutions.com.', 503);
  await db.prepare(SCHEMA).run();

  const ip = request.headers.get('cf-connecting-ip') || '';
  const ipHash = ip ? (await sha256(ip + '|fazal-leads')).slice(0, 32) : null;

  // Same submission sent twice (retry or double click): return the original reference.
  if (submissionId) {
    const prev = await db.prepare('SELECT id FROM leads WHERE submission_id = ?').bind(submissionId).first();
    if (prev) return json({ ok: true, requestId: prev.id });
  }

  if (ipHash) {
    const hourAgo = new Date(Date.now() - 3600_000).toISOString();
    const { n } = await db.prepare('SELECT COUNT(*) AS n FROM leads WHERE ip_hash = ? AND created_at > ?').bind(ipHash, hourAgo).first();
    if (n >= MAX_PER_HOUR) return fail('Too many requests from this connection. Please try again later or email info@xylosolutions.com.', 429);
  }

  const id = 'AR-' + crypto.randomUUID().slice(0, 8).toUpperCase();
  const createdAt = new Date().toISOString();
  const country = request.cf?.country || null;
  await db
    .prepare('INSERT INTO leads (id, submission_id, created_at, name, email, phone, website, service, budget, country, ip_hash, user_agent) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)')
    .bind(id, submissionId || null, createdAt, name, email, phone || null, website || null, service, budget,
      country, ipHash, s(request.headers.get('user-agent'), 300) || null)
    .run();

  if (env.MAILER) {
    const lead = { id, createdAt, name, email, phone, website, service: SERVICES[service], budget, country };
    waitUntil(
      env.MAILER.fetch('https://mailer/notify', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(lead),
      })
        .then(async (r) => { if (!r.ok) console.error('lead alert failed', r.status, await r.text()); })
        .catch((e) => console.error('lead alert failed', e && e.message)),
    );
  }

  return json({ ok: true, requestId: id });
}

export const onRequest = () => fail('Method not allowed.', 405);
