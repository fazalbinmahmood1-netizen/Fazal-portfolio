// Lead alert mailer. Receives one lead as JSON from the Pages function
// (service binding MAILER) and emails it to info@xylosolutions.com.
import { EmailMessage } from 'cloudflare:email';

const FROM = 'leads@fazalbinmahmood.com';
const TO = 'info@xylosolutions.com';

const SERVICE_LABELS = { website: 'Website design', uiux: 'UI/UX design', meta: 'Meta ads', combined: 'Website + Meta ads' };
const BUDGET_LABELS = { under500: 'Under $500', '500-1500': '$500 to $1,500', '1500-3000': '$1,500 to $3,000', '3000plus': '$3,000+', unsure: 'Not sure yet' };

// Header values must never contain line breaks (header injection).
const oneLine = (v, max = 200) => String(v ?? '').replace(/[\r\n\t]+/g, ' ').trim().slice(0, max);
const b64 = (text) => btoa(String.fromCharCode(...new TextEncoder().encode(text)));
const encodeHeader = (text) => (/^[\x20-\x7e]*$/.test(text) ? text : `=?UTF-8?B?${b64(text)}?=`);

function buildMessage(lead) {
  const name = oneLine(lead.name, 100);
  const email = oneLine(lead.email, 254);
  const service = SERVICE_LABELS[lead.service] || oneLine(lead.service, 40);
  const budget = BUDGET_LABELS[lead.budget] || oneLine(lead.budget, 40);
  const subject = `New audit request ${oneLine(lead.id, 20)}: ${name} (${service})`;
  const body = [
    'New audit request from fazalbinmahmood.com',
    '',
    `Reference: ${oneLine(lead.id, 20)}`,
    `Name:      ${name}`,
    `Email:     ${email}`,
    `Phone:     ${oneLine(lead.phone, 40) || '(not given)'}`,
    `Website:   ${oneLine(lead.website, 2048) || '(not given)'}`,
    `Help with: ${service}`,
    `Budget:    ${budget}`,
    `Country:   ${oneLine(lead.country, 8) || '(unknown)'}`,
    `Received:  ${oneLine(lead.createdAt, 40)}`,
    '',
    'Reply to this email to answer the lead directly.',
    'All leads: Cloudflare dashboard > D1 > fazal-leads.',
  ].join('\r\n');
  const replyTo = /^[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+$/.test(email) ? `Reply-To: ${email}\r\n` : '';
  return (
    `From: ${encodeHeader('Fazal site')} <${FROM}>\r\n` +
    `To: <${TO}>\r\n` +
    replyTo +
    `Subject: ${encodeHeader(subject)}\r\n` +
    `Message-ID: <${crypto.randomUUID()}@fazalbinmahmood.com>\r\n` +
    `Date: ${new Date().toUTCString()}\r\n` +
    'MIME-Version: 1.0\r\n' +
    'Content-Type: text/plain; charset=utf-8\r\n' +
    `Content-Transfer-Encoding: base64\r\n\r\n` +
    b64(body).replace(/.{76}/g, '$&\r\n')
  );
}

export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return new Response('Method not allowed', { status: 405 });
    let lead;
    try { lead = await request.json(); } catch { return new Response('Bad request', { status: 400 }); }
    if (!lead || !lead.id || !lead.email) return new Response('Bad request', { status: 400 });
    try {
      await env.ALERTS.send(new EmailMessage(FROM, TO, buildMessage(lead)));
      return Response.json({ ok: true });
    } catch (err) {
      console.error('alert email failed', err && err.message);
      return Response.json({ ok: false, error: String(err && err.message) }, { status: 502 });
    }
  },
};
