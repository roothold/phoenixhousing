"""Impact, Governance, Partnerships, Community, FAQ, Newsroom, press release."""
from layout import ARROW, INFO, SHIELD, STATEMENT, PHONE_DISPLAY, PHONE_TEL, form_open, submit, REASSURE, esc
from pages_core import impact_tiles

RELEASE_DATE_ISO = "2026-12-16"
RELEASE_DATE_TEXT = "December 16, 2026"
RELEASE_SLUG = "/press/phoenix-housing-group-opens-its-doors"
RELEASE_TITLE = "Phoenix Housing Group Opens Its Doors to Anyone Ready to Rebuild"
RELEASE_SUB = ("North Las Vegas housing and peer-support organization broadens its focus beyond veterans and launches a new "
               "website with clearer service information, a verified-only impact framework and new pathways for partners.")

BOILERPLATE = ("Phoenix Housing Group operates The Phoenix Program in North Las Vegas, Nevada. The program provides safe, "
               "structured, substance-free housing and peer support for adults rebuilding their lives, and helps residents "
               "connect with licensed medical, mental health and recovery care in the community. Its five-stage model steps "
               "support down gradually as residents build stability, with the goal of lasting independence. The Phoenix "
               "Program is powered by Morton Property Group, LLC. Learn more at phoenixhousinggroup.com.")


def impact(metrics):
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Impact</span>
    <h1>Impact, measured <em>honestly.</em></h1>
    <p class="lead">This dashboard shows only figures verified against Phoenix Housing Group's own operational records. Where a number isn't verified yet, we say so.</p>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Dashboard</span><h2>What we measure.</h2></div>
    <div class="tiles">
{impact_tiles(metrics)}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Our standard</span>
      <h2>Every number has to earn its place.</h2>
      <p class="lead">Trust is built on accuracy. These rules apply to every figure on this page.</p>
    </div>
    <div class="reveal">
      <ul class="check">
        <li><strong>Our own records only.</strong> We never estimate, project, or borrow figures from other organizations.</li>
        <li><strong>Reviewed before publishing.</strong> Each figure is checked by a named reviewer before it appears here.</li>
        <li><strong>Dated and sourced.</strong> Every figure shows its reporting period, its source and when it was verified.</li>
        <li><strong>Privacy first.</strong> We report only totals, never individual stories, and we don't publish counts small enough to identify anyone.</li>
        <li><strong>Corrected openly.</strong> If we find an error, we fix it and note the correction.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section paper-2 tight">
  <div class="wrap split">
    <div class="reveal"><h2>Researchers, funders and agencies</h2><p class="lead">If you need data for a grant review, a partnership or an evaluation, we're glad to talk about what we can share and how.</p></div>
    <div class="reveal actions" style="margin-top:0"><a class="btn btn-primary" href="/contact?topic=partnership">Contact our team {ARROW}</a></div>
  </div>
</section>
'''


REGISTER = [
    ("Leadership team and professional credentials", "preparing", "Biographies and professional credentials for our leadership team."),
    ("Legal entity, registration and tax status", "preparing", "Our legal structure, state registration and tax classification."),
    ("Governance and advisory structure", "preparing", "How decisions are made and overseen, including any board or advisory roles."),
    ("Facility licensing, permits and inspections", "preparing", "Current licenses, permits and inspection records that apply to our residence."),
    ("Resident safeguarding and grievance policy", "preparing", "How we prevent harm, respond to concerns and protect residents' rights."),
    ("Impact reporting methodology", "published", '<a href="/impact">Our verification standard for every published figure.</a>'),
    ("Privacy policy", "published", '<a href="/privacy">How we handle the information you share.</a>'),
    ("Text messaging terms", "published", '<a href="/sms-terms">SMS consent, opt-out and help.</a>'),
    ("Nondiscrimination and Fair Housing", "published", '<a href="/privacy#nondiscrimination">Our Equal Housing Opportunity commitment.</a>'),
    ("Accessibility statement", "published", '<a href="/privacy#accessibility">Our accessibility commitment.</a>'),
    ("Charitable fundraising", "na", "We are not accepting public donations at this time. We will publish our approach once the appropriate legal, financial and governance structure is confirmed."),
]


def governance():
    labels = {"published": "Published", "preparing": "In preparation", "na": "Not active"}
    rows = "\n".join(f'<tr><th scope="row">{n}</th><td><span class="status {s}">{labels[s]}</span></td><td>{d}</td></tr>' for n, s, d in REGISTER)
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Leadership &amp; governance</span>
    <h1>Transparent by design.</h1>
    <p class="lead">Residents, families, providers, agencies and partners deserve to know who we are, how we're run and how residents are protected. This page is where we publish it.</p>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Leadership</span>
      <h2>Who leads Phoenix.</h2>
      <div class="card" style="margin-top:28px">
        <div class="person"><h3 style="margin:0">Michael Stokes</h3><span class="role">Founder &amp; Chief Executive Officer</span></div>
        <p style="margin-top:14px">A full biography will be published here.</p>
      </div>
      <!-- Add leadership profiles here once each person has approved their biography and credentials.
      <div class="card"><div class="person"><h3>Name</h3><span class="role">Title</span></div><p>Biography. Professional credentials as verified.</p></div> -->
      <p class="small" style="margin-top:18px">Profiles for other members of our leadership team, and their professional credentials, will be added as they are confirmed.</p>
    </div>
    <div class="reveal">
      <span class="eyebrow">Operating structure</span>
      <h2>How we're organized.</h2>
      <p>Phoenix Housing Group operates The Phoenix Program from its residence in North Las Vegas, Nevada. The Phoenix Program is powered by Morton Property Group, LLC.</p>
      <p>Our services fall into three distinct categories. Phoenix provides <strong>housing</strong> and <strong>peer support</strong>. <strong>Licensed clinical care</strong> is provided by licensed professionals, who are responsible for the care they deliver. <a href="/program#services">See how the pieces fit together.</a></p>
      <p>We are not accepting public donations at this time.</p>
    </div>
  </div>
</section>

<section class="section" id="safeguarding">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Resident safeguarding</span>
      <h2>Safety and dignity, protected.</h2>
      <p class="lead">Every resident has the right to be safe, to be treated with respect and to be heard.</p>
      <p>Our full safeguarding and grievance policy is in preparation and will be published below. In the meantime, anyone can raise a concern.</p>
    </div>
    <div class="reveal">
      <div class="card">
        <h3>Raise a concern</h3>
        <p>Residents, family members, staff, neighbors and partners can raise a concern about safety, conduct or care at any time. Choose "Resident concern or safeguarding" on the contact form.</p>
        <div class="actions" style="margin-top:22px"><a class="btn btn-primary" href="/contact?topic=concern">Raise a concern {ARROW}</a></div>
        <p class="small" style="margin-top:18px">If someone is in immediate danger, call <a href="tel:911">911</a>. For a mental health crisis, call or text <a href="tel:988">988</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="section paper-2" id="disclosures">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Disclosures</span><h2>What we publish, and when.</h2><p class="lead">A plain record of what's available now and what's still being prepared. We'll update it as each item is published.</p></div>
    <div class="table-scroll reveal">
      <table class="register">
        <thead><tr><th scope="col">Item</th><th scope="col">Status</th><th scope="col">Details</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
    </div>
  </div>
</section>
'''


AUDIENCES = [
    ("referrals", "Healthcare providers and referral partners", "Hospitals, clinics, behavioral health and recovery programs, case managers and caseworkers.",
     ["Refer someone through our intake form or a confidential call", "Coordinate care with the resident's written consent", "A clear handoff between housing, peer support and your clinical care"],
     "/intake", "Make a referral"),
    ("government", "Government and public agencies", "City, county and state programs working on housing stability, recovery and public health.",
     ["Program and placement partnerships", "Data-sharing under appropriate agreements", "Contracted services, subject to procurement and due diligence"],
     "/contact?topic=partnership", "Start a conversation"),
    ("corporate", "Companies and employers", "Businesses that want to invest in their community and in people ready to work.",
     ["Employment and training pathways for residents", "In-kind support such as furnishings and essentials", "Employee volunteering and skills-based support"],
     "/contact?topic=partnership", "Explore corporate partnership"),
    ("foundations", "Foundations and philanthropy", "Funders focused on housing, recovery, health equity and economic mobility.",
     ["Early conversations about program and capacity funding", "Shared outcome measures built on verified data", "Full transparency on structure and governance"],
     "/contact?topic=philanthropy", "Talk with us"),
    ("artists", "Artists, creators and advocates", "Voices who can help change how people think about recovery, housing and second chances.",
     ["Awareness campaigns and storytelling, with consent", "Events and community moments", "Collaboration agreed in writing before anything is announced"],
     "/contact?topic=partnership", "Start a conversation"),
    ("community", "Community and faith organizations", "Congregations, recovery communities, colleges, mutual-aid groups and neighborhood organizations.",
     ["Mentoring, welcome and belonging for residents", "Shared resources and referrals", "Volunteer opportunities as we build them"],
     "/community", "Get involved"),
]


def partnerships():
    cards = "\n".join(f'''<article class="card reveal" id="{i}">
      <h3>{t}</h3><p>{d}</p>
      <ul class="check" style="font-size:.95rem">{"".join(f"<li>{x}</li>" for x in b)}</ul>
      <a class="link-arrow" href="{h}">{c} {ARROW}</a>
    </article>''' for i, t, d, b, h, c in AUDIENCES)
    pform = form_open("Partnership inquiry (phoenixhousinggroup.com)", "partnership") + f'''  <div class="form-grid">
    <div><label for="pt-first">First name <span class="req" aria-hidden="true">*</span></label><input id="pt-first" type="text" name="first_name" required autocomplete="given-name"></div>
    <div><label for="pt-last">Last name <span class="req" aria-hidden="true">*</span></label><input id="pt-last" type="text" name="last_name" required autocomplete="family-name"></div>
    <div><label for="pt-org">Organization <span class="req" aria-hidden="true">*</span></label><input id="pt-org" type="text" name="organization" required autocomplete="organization"></div>
    <div><label for="pt-title">Your role</label><input id="pt-title" type="text" name="role" autocomplete="organization-title"></div>
    <div><label for="pt-email">Email <span class="req" aria-hidden="true">*</span></label><input id="pt-email" type="email" name="email" required autocomplete="email"></div>
    <div><label for="pt-phone">Phone</label><input id="pt-phone" type="tel" name="phone" autocomplete="tel"></div>
    <div class="full"><label for="pt-type">Type of partnership <span class="req" aria-hidden="true">*</span></label>
      <select id="pt-type" name="partner_type" required><option value="" disabled selected>Select one</option><option>Healthcare provider or referral partner</option><option>Government or public agency</option><option>Company or employer</option><option>Foundation or philanthropy</option><option>Artist, creator or advocate</option><option>Community or faith organization</option><option>Other</option></select></div>
    <div class="full"><label for="pt-msg">What would you like to explore? <span class="req" aria-hidden="true">*</span></label><textarea id="pt-msg" name="message" required></textarea></div>
  </div>
  <p class="form-note">We aim to reply within one business day. Sharing an inquiry doesn't create any commitment on either side.</p>
''' + submit("Send inquiry") + "</form>"
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Partnerships</span>
    <h1>Help people <em>rise again.</em></h1>
    <p class="lead">Lasting change takes many hands. We partner with organizations and individuals who share our belief that everyone deserves a fresh start, and who value doing it with integrity.</p>
    <div class="page-hero-image reveal"><img src="/assets/img/nevada-mountains.jpg" alt="A road leading toward Nevada mountains under a pink evening sky" width="1800" height="1200" fetchpriority="high"></div>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Ways to partner</span><h2>Find your place in the work.</h2></div>
    <div class="grid two" style="gap:18px">
{cards}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">How partnership works</span><h2>Clear, careful and in writing.</h2></div>
    <ol class="timeline">
      <li class="reveal"><span class="n">01</span><div><h3>A conversation</h3><p>We learn what you hope to achieve and share how The Phoenix Program works today.</p></div></li>
      <li class="reveal"><span class="n">02</span><div><h3>Due diligence, both ways</h3><p>You see our structure, governance and verified data. We make sure the fit protects residents' safety and dignity.</p></div></li>
      <li class="reveal"><span class="n">03</span><div><h3>A written agreement</h3><p>Roles, responsibilities, brand use and resident consent are documented before anything begins or is announced.</p></div></li>
      <li class="reveal"><span class="n">04</span><div><h3>Shared reporting</h3><p>We report progress against agreed measures, using verified figures only.</p></div></li>
    </ol>
    <div class="notice warm reveal" style="margin-top:28px">{INFO}<p><strong>Our commitments to partners.</strong> We name partners and supporters publicly only with their written permission, and we never suggest an affiliation or endorsement that hasn't been agreed in writing. We are not accepting public donations until the appropriate legal, financial and governance structure is confirmed.</p></div>
  </div>
</section>

<section class="section paper-2" id="inquiry">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Partnership inquiry</span>
      <h2>Let's talk.</h2>
      <p class="lead">Tell us about your organization and what you'd like to explore. A member of our leadership team will follow up.</p>
      <p>Want to refer someone for housing? Use the <a href="/intake">intake form</a> instead. It reaches our intake team directly.</p>
    </div>
    <div class="reveal">{pform}</div>
  </div>
</section>
'''


def community():
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Community</span>
    <h1>Good neighbors, <em>by design.</em></h1>
    <p class="lead">A fresh start happens in a community, not apart from one. We want our residence to be a good neighbor, and our residents to feel they belong.</p>
    <figure class="page-hero-image reveal"><img src="/assets/img/coffee-conversation.jpg" alt="A woman and a man share a laugh over coffee on a sofa at home" width="1800" height="1218" fetchpriority="high" style="object-position:50% 30%"><p class="photo-credit">Image by <a href="https://www.magnific.com/author/magnific" rel="nofollow noopener" target="_blank">magnific</a> on Magnific</p></figure>
  </div>
</section>

<section class="section">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">For our neighbors</span>
      <h2>Questions are welcome.</h2>
      <p class="lead">If you live or work near our residence and have a question, an idea or a concern, we want to hear it directly.</p>
      <div class="actions"><a class="btn btn-primary" href="/contact?topic=neighbor">Contact us as a neighbor {ARROW}</a></div>
    </div>
    <div class="reveal">
      <ul class="check">
        <li>A direct line to our team, not a voicemail box that goes nowhere</li>
        <li>A calm, well-kept, substance-free residence</li>
        <li>Respect for residents' privacy, and for yours</li>
      </ul>
    </div>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Get involved</span><h2>Ways to help.</h2></div>
    <div class="grid two">
      <a class="card reveal" href="/partnerships#referrals"><h3>Refer someone</h3><p>Know someone who needs a steady place to rebuild? Point them our way, or reach out on their behalf.</p><span class="link-arrow">How referrals work {ARROW}</span></a>
      <a class="card reveal" href="/partnerships#community"><h3>Partner as an organization</h3><p>Congregations, recovery groups, colleges and neighborhood groups can offer mentoring, welcome and resources.</p><span class="link-arrow">Community partnerships {ARROW}</span></a>
      <a class="card reveal" href="/contact?topic=volunteer"><h3>Offer your time or skills</h3><p>We're building volunteer opportunities. Tell us how you'd like to help and we'll keep you in mind.</p><span class="link-arrow">Share your interest {ARROW}</span></a>
      <a class="card reveal" href="#newsletter"><h3>Stay informed</h3><p>Sign up for occasional updates on the program, openings and ways to get involved.</p><span class="link-arrow">Sign up below {ARROW}</span></a>
    </div>
  </div>
</section>
'''


FAQ = [
    ("For people looking for housing", [
        ("Who is The Phoenix Program for?", "Adults who need a safe, steady place to rebuild: people in or ready for recovery from substance use, people living with mental health conditions, people who have lost their housing or are about to, veterans and their families, and anyone who feels stuck and is ready for a fresh start. You don't need to have everything figured out."),
        ("Do I have to be a veteran?", "No. Our work began with a focus on veterans, and veterans remain at the heart of who we serve, but our door is open to any adult ready to rebuild."),
        ("How do I get started?", 'Fill in the short <a href="/intake">intake form</a> or <a href="/schedule">request a confidential call</a> at a time that suits you. Reaching out is free and doesn\'t commit you to anything. Our intake team aims to follow up within one business day.'),
        ("Is there a waitlist?", "Availability changes over time. When you reach out, we'll tell you honestly what's open and how long it may take. If we're not the right fit, we'll try to point you toward someone who is."),
        ("What does it cost?", "Costs depend on individual circumstances and the funding available to you. We'll talk it through openly during your first conversation, before you make any decision. Reaching out is always free."),
        ("Do I need insurance?", "No. You don't need insurance to reach out. If you do have coverage, sharing it helps us coordinate with licensed providers for any clinical care you need."),
        ("Does everyone start at the first stage?", "No. Each person's starting point is based on their own situation. Some residents begin further along the path."),
        ("What if I need more support again later?", "Support can step back up as well as down. A difficult season doesn't mean starting over."),
        ("Is the residence substance-free?", "Yes. A substance-free home helps keep everyone safe and focused on their goals. We'll talk through all house expectations openly before move-in."),
    ]),
    ("About our services", [
        ("Do you provide medical or addiction treatment?", 'Phoenix Housing Group provides housing and peer support. Licensed clinical care, including medical care, mental health care, counseling, medication and substance use treatment, is provided by licensed professionals. We help residents find providers, keep appointments and get there. <a href="/program#services">See how the pieces fit together.</a>'),
        ("What is peer support?", "Peer support staff bring lived experience of recovery and rebuilding. They offer encouragement, mentoring and practical help with goals, routines, benefits and appointments. Peer support isn't therapy or medical treatment. It works alongside them."),
        ("Where is the residence?", "Our residence is in North Las Vegas and serves people from across Las Vegas, Henderson and the wider valley. To protect resident privacy, we share the address directly during intake."),
        ("Is this an emergency shelter?", 'No. We are not an emergency service. If you need somewhere safe tonight, call <a href="tel:211">211</a> for local resources. In a crisis, call or text <a href="tel:988">988</a>. In an emergency, call <a href="tel:911">911</a>.'),
    ]),
    ("For families, providers and agencies", [
        ("Can I reach out on someone else's behalf?", 'Yes. Families, friends, case managers, clinicians and agencies are welcome to reach out through the <a href="/intake">intake form</a> or a <a href="/schedule">confidential call</a>. We will always involve the person directly and respect their choices.'),
        ("Will you share information with me about someone I referred?", "Only with that person's written consent. Privacy and dignity come first."),
        ("How do providers coordinate care with you?", 'With the resident\'s consent, we coordinate with their licensed providers on practical matters like appointments and transportation. Visit <a href="/partnerships#referrals">referral partnerships</a> to learn more.'),
    ]),
    ("About Phoenix Housing Group", [
        ("Who runs Phoenix Housing Group?", 'Phoenix Housing Group was founded by Michael Stokes, its Founder and CEO. The Phoenix Program is powered by Morton Property Group, LLC. Visit <a href="/governance">leadership &amp; governance</a> for more.'),
        ("Can I donate?", 'Not yet. We are not accepting public donations until the appropriate legal, financial and governance structure is confirmed. If you want to support the work, <a href="/partnerships">explore partnerships</a> or <a href="/community">get involved</a>.'),
        ("How do you measure results?", 'We publish only figures verified against our own operational records, each with its time period and source. See our <a href="/impact">impact page</a>.'),
        ("Do you discriminate based on who I am?", 'No. Phoenix Housing Group is an Equal Housing Opportunity provider. We welcome everyone ready to rebuild, regardless of race, color, religion, sex, disability, familial status, national origin, age, sexual orientation or gender identity. <a href="/privacy#nondiscrimination">Read our commitment.</a>'),
        ("How do I raise a concern?", 'Use the <a href="/contact?topic=concern">contact form</a> and choose "Resident concern or safeguarding." If someone is in immediate danger, call <a href="tel:911">911</a>.'),
        ("I'm a journalist. Who do I contact?", 'Visit our <a href="/press">newsroom</a>, or use the <a href="/contact?topic=media">contact form</a> and choose "Media or press."'),
    ]),
]


def _strip(s):
    import re
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")


def faq_jsonld():
    return [{"@type": "FAQPage", "@id": "https://www.phoenixhousinggroup.com/faq#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for _, qs in FAQ for q, a in qs]}]


def faq():
    groups = "\n".join(f'''<div class="faq-group reveal"><h2>{g}</h2>
{"".join(f'<details><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>' for q, a in qs)}
</div>''' for g, qs in FAQ)
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Questions &amp; answers</span>
    <h1>Frequently asked questions.</h1>
    <p class="lead">Straight answers about the program, our housing, how to get started and how we work. Don't see your question? <a href="/contact">Ask us.</a></p>
  </div>
</section>
<section class="section paper-2 faq" style="padding-top:clamp(48px,7vw,80px)">
  <div class="wrap narrow">
{groups}
  </div>
</section>
<section class="section tight">
  <div class="wrap split">
    <div class="reveal"><h2>Ready to talk?</h2><p class="lead">Reaching out is free, confidential and doesn't commit you to anything.</p></div>
    <div class="reveal actions" style="margin-top:0"><a class="btn btn-primary" href="/intake">Start an inquiry {ARROW}</a><a class="btn btn-ghost" href="/schedule">Request a call</a></div>
  </div>
</section>
'''


def press():
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Newsroom</span>
    <h1>News and media resources.</h1>
    <p class="lead">Announcements from Phoenix Housing Group, background for journalists, and approved brand assets.</p>
  </div>
</section>

<section class="section paper-2" style="padding-top:clamp(48px,7vw,80px)">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Press releases</span>
      <ul class="release-list">
        <li><time datetime="{RELEASE_DATE_ISO}">{RELEASE_DATE_TEXT}</time><h3><a href="{RELEASE_SLUG}">{RELEASE_TITLE}</a></h3><p class="muted">{RELEASE_SUB}</p><a class="link-arrow" href="{RELEASE_SLUG}">Read the release {ARROW}</a></li>
      </ul>
    </div>
    <div class="reveal">
      <div class="card">
        <span class="eyebrow">Media contact</span>
        <h3>Working on a story?</h3>
        <p>Use the contact form and choose "Media or press." We aim to respond within one business day.</p>
        <div class="actions" style="margin-top:22px"><a class="btn btn-primary" href="/contact?topic=media">Contact our team {ARROW}</a></div>
      </div>
      <div class="notice" style="margin-top:16px">{SHIELD}<p><strong>Resident privacy comes first.</strong> We'll only help arrange interviews, photography or filming with a resident's informed, written consent, and never at the residence without prior agreement.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">About Phoenix Housing Group</span>
      <h2>Boilerplate</h2>
      <p>{BOILERPLATE}</p>
    </div>
    <div class="reveal">
      <span class="eyebrow">Style notes</span>
      <h2>Writing about our work</h2>
      <ul class="check">
        <li>Please use person-first language: "people in recovery," "people experiencing homelessness."</li>
        <li>Phoenix Housing Group provides housing and peer support. Clinical care is provided by licensed professionals.</li>
        <li>Please cite only figures published on our <a href="/impact">impact page</a>.</li>
        <li>Our brand statement is "{STATEMENT}"</li>
      </ul>
    </div>
  </div>
</section>

<section class="section paper-2" id="brand-assets">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Brand assets</span><h2>Logos</h2><p class="lead">Please don't alter, recolor or crop the logo, and leave clear space around it.</p></div>
    <div class="asset-grid">
      <div class="asset reveal"><div class="swatch"><img src="/assets/img/logo.png" alt="Phoenix Housing Group logo, full color" width="600" height="215" loading="lazy"></div><a class="link-arrow" href="/assets/img/logo.png" download>Full color, for light backgrounds (PNG) {ARROW}</a></div>
      <div class="asset reveal"><div class="swatch dark"><img src="/assets/img/logo-light.png" alt="Phoenix Housing Group logo, light version" width="600" height="215" loading="lazy"></div><a class="link-arrow" href="/assets/img/logo-light.png" download>Light, for dark backgrounds (PNG) {ARROW}</a></div>
      <div class="asset reveal"><div class="swatch"><img src="/assets/img/logo-mark.png" alt="Phoenix Housing Group phoenix mark" width="190" height="255" loading="lazy"></div><a class="link-arrow" href="/assets/img/logo-mark.png" download>Phoenix mark (PNG) {ARROW}</a></div>
    </div>
  </div>
</section>
'''


def release():
    return f'''
<section class="page-hero" style="padding-bottom:0">
  <div class="wrap">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/press">Newsroom</a></li><li aria-current="page">Press release</li></ol></nav>
    <span class="eyebrow">Press release · For immediate release</span>
    <h1 style="font-size:clamp(2.2rem,6vw,4rem)">{RELEASE_TITLE}</h1>
    <p class="lead">{RELEASE_SUB}</p>
  </div>
</section>
<section class="section" style="padding-top:clamp(36px,5vw,56px)">
  <div class="wrap">
    <article class="article">
      <p><span class="dateline">NORTH LAS VEGAS, Nev., <time datetime="{RELEASE_DATE_ISO}">{RELEASE_DATE_TEXT}</time></span>: Phoenix Housing Group, which operates The Phoenix Program in North Las Vegas, today announced that it has broadened its focus from veterans to any adult who needs a safe, steady place to rebuild their life. The organization also launched a redesigned website at phoenixhousinggroup.com.</p>
      <p>The Phoenix Program provides safe, structured, substance-free housing and peer support, and helps residents connect with licensed medical, mental health and recovery care in the community. Its work began with a focus on veterans, and veterans remain central to who it serves. The program now welcomes people in or ready for recovery from substance use, people living with mental health conditions, people who have lost their housing or are at risk of losing it, and others ready for a fresh start.</p>
      <p>The organization's guiding statement is: "{STATEMENT}"</p>
      <h2>A five-stage path to independence</h2>
      <p>The Phoenix Program is organized into five stages: Stabilize, Rebuild, Grow, Transition and Thrive. Each resident starts at the stage that fits their situation. As residents build stability and skills, structured support is reduced by about 20% per stage, so the move to independent living happens gradually. Support can also step back up when a resident needs it.</p>
      <h2>Clear about who provides what</h2>
      <p>The new website explains how the program's services fit together. Phoenix Housing Group provides housing and peer support from staff with lived experience of recovery and rebuilding. Licensed clinical care, including medical care, mental health care, counseling, medication and substance use treatment, is provided by licensed professionals, and Phoenix helps residents find providers, keep appointments and get there.</p>
      <h2>What's new on the website</h2>
      <ul>
        <li><strong>Clear pathways</strong> for people seeking housing, families, healthcare providers and agencies, and prospective partners.</li>
        <li><strong>An impact dashboard</strong> that publishes figures only after they are verified against the organization's own operational records, with the time period and source shown for each.</li>
        <li><strong>A leadership and governance page</strong> with a public record of which disclosures are published and which are in preparation, plus a way for anyone to raise a safeguarding concern.</li>
        <li><strong>A partnerships page</strong> for healthcare providers, public agencies, companies, foundations, artists, advocates and community organizations.</li>
        <li><strong>A new FAQ and newsroom</strong>, along with improved accessibility, privacy and performance.</li>
      </ul>
      <p>People seeking housing, and those helping them, can start a confidential inquiry at phoenixhousinggroup.com/intake or request a call at phoenixhousinggroup.com/schedule. Phoenix Housing Group is not an emergency service. Anyone in crisis can call or text 988.</p>
      <h2>About Phoenix Housing Group</h2>
      <p>{BOILERPLATE}</p>
      <h2>Media contact</h2>
      <p>Phoenix Housing Group<br><a href="/contact?topic=media">phoenixhousinggroup.com/contact</a> (choose "Media or press")</p>
      <p class="end">###</p>
      <p><a class="link-arrow" href="/press">Back to the newsroom {ARROW}</a></p>
    </article>
  </div>
</section>
'''


def release_jsonld():
    return [{"@type": "NewsArticle", "@id": "https://www.phoenixhousinggroup.com" + RELEASE_SLUG + "#article",
             "headline": RELEASE_TITLE, "description": RELEASE_SUB, "datePublished": RELEASE_DATE_ISO + "T09:00:00-08:00",
             "dateModified": RELEASE_DATE_ISO + "T09:00:00-08:00",
             "image": ["https://www.phoenixhousinggroup.com/assets/img/og-share.jpg"],
             "author": {"@id": "https://www.phoenixhousinggroup.com/#organization"},
             "publisher": {"@id": "https://www.phoenixhousinggroup.com/#organization"},
             "mainEntityOfPage": "https://www.phoenixhousinggroup.com" + RELEASE_SLUG,
             "dateline": "North Las Vegas, Nev.", "inLanguage": "en-US"}]
