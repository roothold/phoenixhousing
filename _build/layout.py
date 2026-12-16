"""Shared layout, head/SEO and form partials for the Phoenix Housing Group site."""
import json, html

SITE = "https://www.phoenixhousinggroup.com"
ORG = "Phoenix Housing Group"
STATEMENT = "Everyone deserves the opportunity to rise again."
PHONE_DISPLAY = "725-204-1811"
PHONE_TEL = "+17252041811"
ASSET_V = "20261216b"
ENDPOINT = "https://formsubmit.co/admin@phoenixhousinggroup.com"

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'
SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>'
INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 8h.01"/></svg>'

NAV = [("/program", "The Program"), ("/housing", "Housing"), ("/impact", "Impact"),
       ("/partnerships", "Partnerships"), ("/about", "About"), ("/faq", "FAQ")]

ORG_ID = SITE + "/#organization"
WEBSITE_ID = SITE + "/#website"

ORG_DESCRIPTION = ("Phoenix Housing Group operates The Phoenix Program in North Las Vegas, Nevada: "
                   "safe, structured housing and peer support for adults rebuilding their lives, "
                   "with help connecting to licensed care in the community.")

ORGANIZATION = {
    "@type": "Organization", "@id": ORG_ID, "name": ORG, "url": SITE + "/",
    "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/logo.png", "width": 600, "height": 215},
    "image": SITE + "/assets/img/og-share.jpg",
    "description": ORG_DESCRIPTION, "slogan": STATEMENT,
    "founder": {"@type": "Person", "name": "Michael Stokes", "jobTitle": "Founder & CEO"},
    "telephone": PHONE_TEL,
    "address": {"@type": "PostalAddress", "addressLocality": "North Las Vegas", "addressRegion": "NV", "addressCountry": "US"},
    "areaServed": [{"@type": "City", "name": "North Las Vegas"}, {"@type": "City", "name": "Las Vegas"},
                   {"@type": "City", "name": "Henderson"}, {"@type": "AdministrativeArea", "name": "Clark County, Nevada"}],
    "contactPoint": [{"@type": "ContactPoint", "contactType": "intake", "telephone": PHONE_TEL, "areaServed": "US-NV", "availableLanguage": "English"}],
    "knowsAbout": ["Supportive housing", "Recovery housing", "Peer recovery support", "Housing stability"],
}
WEBSITE = {"@type": "WebSite", "@id": WEBSITE_ID, "url": SITE + "/", "name": ORG, "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}


def esc(s):
    return html.escape(s, quote=True)


def url_for(path):
    return SITE + ("/" if path == "/" else path)


def jsonld(page):
    graph = [ORGANIZATION, WEBSITE]
    webpage = {"@type": page.get("schema_type", "WebPage"), "@id": url_for(page["path"]) + "#webpage",
               "url": url_for(page["path"]), "name": page["title"], "description": page["desc"],
               "isPartOf": {"@id": WEBSITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US",
               "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + page.get("image", "/assets/img/og-share.jpg")}}
    crumbs = [("Home", "/")] + page.get("crumbs", [])
    if page["path"] != "/":
        bl = {"@type": "BreadcrumbList", "@id": url_for(page["path"]) + "#breadcrumb",
              "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url_for(p)} for i, (n, p) in enumerate(crumbs)]}
        webpage["breadcrumb"] = {"@id": bl["@id"]}
        graph.append(bl)
    graph.append(webpage)
    graph.extend(page.get("jsonld", []))
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def head(page):
    title = page["title"]
    desc = page["desc"]
    canon = url_for(page["path"])
    img = SITE + page.get("image", "/assets/img/og-share.jpg")
    img_alt = page.get("image_alt", "Phoenix Housing Group: Everyone deserves the opportunity to rise again.")
    robots = page.get("robots", "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1")
    ogtype = page.get("og_type", "website")
    extra = page.get("head_extra", "")
    canonical = "" if page.get("no_canonical") else f'<link rel="canonical" href="{canon}">\n'
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
{canonical}<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="{ORG}">
<meta property="og:title" content="{esc(page.get('og_title', title))}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(img_alt)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(page.get('og_title', title))}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{esc(img_alt)}">
<meta name="author" content="{ORG}">
<meta name="theme-color" content="#231c15">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/assets/img/favicon.png" sizes="256x256" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/markdown" title="Site summary for AI assistants" href="/llms.txt">
<link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
{extra}<link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
<script type="application/ld+json">{jsonld(page)}</script>
</head>
'''


def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{p}"{cur if p == active else ""}>{n}</a>' for p, n in NAV)
    return f'''<body>
<a class="skip-link" href="#main">Skip to content</a>
<noscript><div class="nojs-note"><div class="wrap">For the best experience, please enable JavaScript. Our forms still work without it: after you submit, we receive your message and a member of our team will contact you within one business day. You will stay on the Phoenix Housing Group website.</div></div></noscript>
<div class="help-bar" role="region" aria-label="Immediate help">
  <div class="wrap">
    <span><strong>In crisis?</strong> Call or text <a href="tel:988">988</a> (Veterans, press 1)</span>
    <span>Treatment referrals, 24/7: <a href="tel:18006624357">1-800-662-4357</a></span>
  </div>
</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Phoenix Housing Group home"><img src="/assets/img/logo.png" alt="Phoenix Housing Group" width="600" height="215"></a>
    <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Primary">
      {links}
      <a class="btn btn-primary" href="/intake">Get started</a>
      <div class="nav-secondary"><a href="/schedule">Request a call</a><a href="/governance">Leadership &amp; governance</a><a href="/press">Newsroom</a><a href="/contact">Contact</a></div>
    </nav>
  </div>
</header>
<main id="main">
'''


def newsletter_form():
    return f'''<form class="newsletter" action="{ENDPOINT}" method="POST" data-phg-form target="phg_sink">
          <input type="hidden" name="_subject" value="Newsletter signup (phoenixhousinggroup.com)">
          <input type="hidden" name="_next" value="{SITE}/thank-you">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="form_type" value="Newsletter">
          <input type="text" name="_honey" class="honey" tabindex="-1" autocomplete="off" aria-hidden="true">
          <label class="sr-only" for="nl-email">Email address</label>
          <input id="nl-email" type="email" name="email" placeholder="Email address" autocomplete="email" required>
          <button class="btn btn-ochre" type="submit">Sign up</button>
        </form>'''


def footer():
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="/assets/img/logo-light.png" alt="Phoenix Housing Group" width="600" height="215" loading="lazy">
        <p class="statement-line">{STATEMENT}</p>
        <p>Safe, structured housing and peer support in North Las Vegas for adults rebuilding their lives.</p>
        <h4 id="newsletter" style="margin-top:28px">Stay informed</h4>
        <p>Occasional updates on the program, openings and ways to get involved.</p>
        {newsletter_form()}
      </div>
      <div class="footer-cols">
        <div>
          <h4>Get help</h4>
          <ul>
            <li><a href="/intake">Start an inquiry</a></li>
            <li><a href="/schedule">Request a confidential call</a></li>
            <li><a href="/housing">Housing</a></li>
            <li><a href="/faq">Questions &amp; answers</a></li>
            <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          </ul>
        </div>
        <div>
          <h4>Organization</h4>
          <ul>
            <li><a href="/about">About</a></li>
            <li><a href="/program">The Phoenix Program</a></li>
            <li><a href="/governance">Leadership &amp; governance</a></li>
            <li><a href="/impact">Impact</a></li>
            <li><a href="/community">Community</a></li>
            <li><a href="/press">Newsroom</a></li>
          </ul>
        </div>
        <div>
          <h4>Work with us</h4>
          <ul>
            <li><a href="/partnerships">Partnerships</a></li>
            <li><a href="/partnerships#referrals">Refer someone</a></li>
            <li><a href="/contact?topic=media">Media inquiries</a></li>
            <li><a href="/contact">Contact</a></li>
          </ul>
        </div>
        <div class="footer-help">
          <h4>Immediate help</h4>
          <ul>
            <li><a href="tel:988">988</a><br>Suicide &amp; Crisis Lifeline. Call or text. Veterans, press 1.</li>
            <li><a href="tel:18006624357">1-800-662-4357</a><br>SAMHSA treatment referral, 24/7.</li>
            <li><a href="tel:211">211</a><br>Nevada 211 community resources.</li>
            <li>In immediate danger, call <a href="tel:911">911</a>.</li>
          </ul>
        </div>
      </div>
    </div>
    <div class="footer-legal">
      <div class="eho">
        <svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M9 13.5h6"/><path d="M9 16.5h6"/></svg>
        <p><strong>Equal Housing Opportunity.</strong> Phoenix Housing Group welcomes everyone who is ready to rebuild, regardless of race, color, religion, sex, disability, familial status, national origin, age, sexual orientation or gender identity, in keeping with the Fair Housing Act and Nevada law.</p>
      </div>
      <p>Phoenix Housing Group provides housing and peer support. It is not an emergency service. Licensed clinical care is provided by licensed professionals. This website is not a secure channel for medical information, and submitting a form does not guarantee admission. We are not accepting public donations at this time.</p>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Phoenix Housing Group. The Phoenix Program is powered by Morton Property Group, LLC.</span>
      <nav aria-label="Legal"><a href="/privacy">Privacy</a><a href="/sms-terms">SMS Terms</a><a href="/privacy#accessibility">Accessibility</a><a href="/privacy#nondiscrimination">Nondiscrimination</a><a href="/governance#safeguarding">Safeguarding</a><a href="/privacy#credits">Photo credits</a></nav>
    </div>
  </div>
</footer>
<iframe name="phg_sink" class="phg-sink" title="Form submission target" aria-hidden="true" tabindex="-1"></iframe>
<script src="/assets/js/main.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


# ---------------- Form partials ----------------

def hidden(subject, form_type):
    return f'''  <input type="hidden" name="_subject" value="{esc(subject)}">
  <input type="hidden" name="_next" value="{SITE}/thank-you">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="form_type" value="{form_type}">
  <input type="text" name="_honey" class="honey" tabindex="-1" autocomplete="off" aria-hidden="true">
'''


REASSURE = f'''  <div class="form-reassure">{SHIELD}<span><strong>Your privacy matters.</strong> What you share is confidential and used only to help our team understand your needs. This form is not a secure channel for medical details, so share only what you are comfortable with.</span></div>
'''

SMS_CONSENT = '''    <div class="full sms-consent">
      <label class="checkbox"><input type="checkbox" name="sms_consent" value="Yes, opted in to text messages"> I agree to texts from The Phoenix Program (Phoenix Housing Group) about intake, appointments, rides, and replies to calls or texts. Texting is optional. Message frequency varies. Message and data rates may apply. Reply STOP to opt out or HELP for help.</label>
      <p class="sms-links"><a href="/privacy">Privacy Policy</a> <span class="sms-dot">&middot;</span> <a href="/sms-terms">SMS Terms &amp; Conditions</a></p>
    </div>
'''

ASKING_FOR = ["Myself", "A family member or friend", "A client or patient (case manager, provider or agency)", "Someone I am helping (veteran, neighbor or other)", "Other"]


def asking_for(id_, label="I am asking for"):
    opts = "".join(f"<option>{esc(o)}</option>" for o in ASKING_FOR)
    return f'''    <div><label for="{id_}">{label} <span class="req" aria-hidden="true">*</span></label><select id="{id_}" name="asking_for" required><option value="" disabled selected>Select one</option>{opts}</select></div>
'''


def submit(label, cls="btn-primary"):
    return f'  <button class="btn {cls}" type="submit">{label} {ARROW}</button>\n'


def form_open(subject, form_type, cls="form-card"):
    return f'<form class="{cls}" action="{ENDPOINT}" method="POST" data-phg-form target="phg_sink">\n' + hidden(subject, form_type)
