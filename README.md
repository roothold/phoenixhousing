# Phoenix Housing Group website

Static site for www.phoenixhousinggroup.com (The Phoenix Program), hosted on Vercel. HTML, CSS and JavaScript only; no runtime dependencies.

## Editing
Pages are generated from one shared layout so the header, footer, metadata and structured data stay consistent.

- Page content: `_build/pages_core.py` (home, program, housing, about), `_build/pages_org.py` (impact, governance, partnerships, community, FAQ, newsroom, press release), `_build/pages_forms.py` (intake, call request, contact, privacy, SMS terms)
- Header, footer, SEO head, form partials: `_build/layout.py`
- Impact figures: `data/impact.json` (published only when marked verified with source and date)
- Rebuild: `python3 _build/build.py` (Python 3.9+, no packages needed). This writes the `.html` files, `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt` and `site.webmanifest`. Commit the output.

## Structure
- Styles `assets/css/site.css` · scripts `assets/js/main.js` · self-hosted fonts `assets/fonts` (Newsreader, Inter; SIL OFL) · images `assets/img`
- Forms post to FormSubmit (admin@phoenixhousinggroup.com) in the background and land on `/thank-you`. Without JavaScript they post into a hidden frame. SMS consent wording is carrier-compliance text: change it only together with `/sms-terms`.
- `vercel.json`: clean URLs, caching, and security headers (CSP, HSTS, Permissions-Policy).
- `docs/`: internal launch checklist and concept notes, not deployed.
