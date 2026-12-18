# fazalbinmahmood.com

`public/` is a full copy of the live site (ChatGPT Sites version 29), taken on 18 Dec 2026.
It has 103 pages, a 404 page and every asset, and it is served as plain static files.

- Preview locally: `python3 -m http.server 8788 --directory public`
- Hosting target: Cloudflare Pages (free plan), with `public/` as the output folder and no build step.
- Still to do before go-live: rebuild the audit form endpoint (`POST /api/leads`) as a Pages Function.

`legacy/` is the older build system from 14 Nov 2026. It is kept for reference and no longer matches the live site.
