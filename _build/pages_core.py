"""Home, Program, Housing, About."""
from layout import ARROW, SHIELD, INFO, STATEMENT, form_open, asking_for, submit, REASSURE, esc


def impact_tiles(metrics, limit=None):
    out = []
    for m in metrics[:limit] if limit else metrics:
        ok = m.get("status") == "verified" and all(m.get(k) not in (None, "") for k in ("value", "period", "source", "verified_by", "verified_on"))
        if ok:
            val = f'<p class="value">{esc(str(m["value"]))}{esc(m.get("unit", ""))}</p>'
            meta = f'<p class="meta"><span>{esc(m["period"])}</span><span>Source: {esc(m["source"])}</span><span>Verified {esc(m["verified_on"])}</span></p>'
        else:
            val = '<p class="value pending">Awaiting verification</p>'
            meta = '<p class="meta"><span>Will be published once confirmed against our records.</span></p>'
        out.append(f'<div class="tile reveal"><p class="label">{esc(m["label"])}</p>{val}<p class="def">{esc(m["definition"])}</p>{meta}</div>')
    return "\n".join(out)


def any_verified(metrics):
    return any(m.get("status") == "verified" and m.get("value") not in (None, "") for m in metrics)


STAGES = [
    ("Stabilize", "A safe place to land, daily structure and support from day one.", 100, "Full support"),
    ("Rebuild", "Personal goals, routines and connections to care and benefits take shape.", 80, "80% support"),
    ("Grow", "More ownership of daily life, with guidance close at hand.", 60, "60% support"),
    ("Transition", "Preparing for independent housing, income and community life.", 40, "40% support"),
    ("Thrive", "Living independently, with a light touch of ongoing connection.", 20, "20% support"),
]


def stages_html():
    return "\n".join(
        f'<div class="stage reveal"><span class="n">0{i+1}</span><h3>{n}</h3><p>{d}</p><div><div class="meter" role="img" aria-label="{lab}"><i style="width:{w}%"></i></div><p class="meter-label">{lab}</p></div></div>'
        for i, (n, d, w, lab) in enumerate(STAGES))


SERVICES = f'''<div class="grid services">
  <article class="card reveal">
    <span class="tag tag-ochre">Provided by Phoenix</span>
    <h3>Housing</h3>
    <p>A furnished, substance-free residence in North Las Vegas with daily structure, meals and a stable base to rebuild from.</p>
    <dl><dt>Who provides it</dt><dd>Phoenix Housing Group.</dd><dt>What it is not</dt><dd>Emergency shelter, a hospital or a treatment facility.</dd></dl>
  </article>
  <article class="card reveal">
    <span class="tag tag-sage">Provided by Phoenix</span>
    <h3>Peer support</h3>
    <p>Encouragement, mentoring and practical help from staff who have lived experience of recovery and rebuilding: goal-setting, routines, benefits, appointments and transportation planning.</p>
    <dl><dt>Who provides it</dt><dd>Phoenix Program peer support staff.</dd><dt>What it is not</dt><dd>Therapy, counseling, diagnosis or medical treatment.</dd></dl>
  </article>
  <article class="card reveal">
    <span class="tag tag-slate">Provided by licensed professionals</span>
    <h3>Licensed clinical care</h3>
    <p>Medical care, mental health care, counseling, medication and substance use treatment. We help residents find providers, keep appointments and get there.</p>
    <dl><dt>Who provides it</dt><dd>Licensed clinicians and providers, who are responsible for the care they deliver.</dd><dt>Our role</dt><dd>Connection, coordination with the resident's consent, and day-to-day encouragement.</dd></dl>
  </article>
</div>'''


def home(metrics):
    if any_verified(metrics):
        impact_block = f'<div class="tiles">{impact_tiles([m for m in metrics if m.get("status") == "verified"], 3)}</div>'
    else:
        impact_block = f'''<div class="notice reveal">{INFO}<p><strong>Our first verified impact report is in preparation.</strong> We publish a number only after it has been checked against our own records, with its time period and source shown beside it. Until then, we would rather show you nothing than show you a guess.</p></div>'''
    return f'''
<section class="hero hero-rise">
  <div class="hero-media"><img src="/assets/img/sunrise-valley.jpg" alt="" width="1800" height="1286" fetchpriority="high"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  <canvas class="hero-embers" aria-hidden="true"></canvas>
  <div class="wrap">
    <span class="eyebrow">North Las Vegas, Nevada</span>
    <h1 aria-label="Everyone deserves the opportunity to rise again."><span aria-hidden="true"><span class="w" style="--i:0"><span>Everyone</span></span> <span class="w" style="--i:1"><span>deserves</span></span> <span class="w" style="--i:2"><span>the</span></span> <span class="w" style="--i:3"><span>opportunity</span></span> <span class="w" style="--i:4"><span>to</span></span> <em><span class="w" style="--i:6"><span>rise</span></span> <span class="w" style="--i:7"><span>again.</span></span></em></span></h1>
    <p class="lead">Safe, structured housing and peer support for adults rebuilding their lives, whatever brought them here.</p>
    <div class="actions">
      <a class="btn btn-ochre" href="/intake">Start an inquiry {ARROW}</a>
      <a class="btn btn-light" href="/schedule">Request a confidential call</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">How can we help?</span>
      <h2>Start where you are.</h2>
    </div>
    <div class="grid pathways">
      <a class="card reveal" href="/intake"><span class="card-num">For you</span><h3>I'm looking for a safe place to live</h3><p>Tell us a little about your situation. Reaching out is free and confidential.</p><span class="link-arrow">Start an inquiry {ARROW}</span></a>
      <a class="card reveal" href="/schedule"><span class="card-num">For families</span><h3>I'm helping someone I love</h3><p>Families and friends can reach out on someone's behalf and talk it through with us first.</p><span class="link-arrow">Request a call {ARROW}</span></a>
      <a class="card reveal" href="/partnerships#referrals"><span class="card-num">For professionals</span><h3>I'm a provider or agency</h3><p>Case managers, clinicians and agencies can refer someone and coordinate with consent.</p><span class="link-arrow">Make a referral {ARROW}</span></a>
      <a class="card reveal" href="/partnerships"><span class="card-num">For partners</span><h3>I want to partner</h3><p>Foundations, companies, artists, advocates and community groups who want to help people rise again.</p><span class="link-arrow">Explore partnerships {ARROW}</span></a>
    </div>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap split">
    <figure class="media reveal"><img src="/assets/img/welcome-greeting.jpg" alt="An older man and two women greet each other warmly at a table in a bright, plant-filled room" width="1200" height="1800" loading="lazy" style="object-position:50% 30%"></figure>
    <div class="reveal">
      <span class="eyebrow">Who we welcome</span>
      <h2>Our door is open to anyone ready to rebuild.</h2>
      <p class="lead">Our work began with a focus on veterans, and veterans remain at the heart of who we serve. Today we welcome any adult who needs a steady place to start again.</p>
      <ul class="welcome-list">
        <li>People in, or ready for, recovery from substance use</li>
        <li>People living with mental health conditions</li>
        <li>People who have lost housing, or are about to</li>
        <li>Veterans and their families</li>
        <li>Anyone who feels stuck and is ready for a fresh start</li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">What we provide</span>
      <h2>Clear about what we do, and what we don't.</h2>
      <p class="lead">Housing and peer support are ours. Clinical care belongs with licensed professionals, and we help residents reach it.</p>
    </div>
    {SERVICES}
  </div>
</section>

<section class="section slate">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">The Phoenix Program</span>
      <h2>Support that grows lighter as you grow stronger.</h2>
      <p class="lead">Five stages, each matched to where a person is. As residents build stability and skills, structured support steps down, so independence arrives gradually and with confidence.</p>
    </div>
    <div class="stages">{stages_html()}</div>
    <div class="actions"><a class="btn btn-light" href="/program">How the program works {ARROW}</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Impact</span>
      <h2>Measured honestly.</h2>
      <p class="lead">We will report on what matters most: housing stability, progress through the program, connection to care, and moves to independent living.</p>
      <a class="link-arrow" href="/impact">See our impact framework {ARROW}</a>
    </div>
    <div class="reveal">{impact_block}</div>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap split reverse">
    <div class="media wide reveal"><img src="/assets/img/hands-together.jpg" alt="A circle of people placing their hands together" width="1800" height="1200" loading="lazy"></div>
    <div class="reveal">
      <span class="eyebrow">Partnerships</span>
      <h2>Built to grow with the right partners.</h2>
      <p class="lead">Healthcare providers, public agencies, foundations, companies, artists, advocates and community organizations each have a role in helping people rise again.</p>
      <p>We work transparently, put agreements in writing, and name partners only with their permission.</p>
      <div class="actions"><a class="btn btn-primary" href="/partnerships">Explore partnerships {ARROW}</a><a class="btn btn-ghost" href="/governance">Leadership &amp; governance</a></div>
    </div>
  </div>
</section>

<section class="section statement center">
  <img class="bg" src="/assets/img/sunrise-ridge.jpg" alt="" width="1800" height="1012" loading="lazy">
  <div class="wrap">
    <h2>Everyone deserves the opportunity to <em>rise again.</em></h2>
    <p class="lead">If you're ready for a fresh start, or you know someone who is, we're here to talk.</p>
    <div class="actions" style="justify-content:center"><a class="btn btn-ochre" href="/intake">Start an inquiry {ARROW}</a><a class="btn btn-light" href="/schedule">Request a confidential call</a></div>
  </div>
</section>
'''


def program():
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">The Phoenix Program</span>
    <h1>A steady path from crisis to <em>independence.</em></h1>
    <p class="lead">Safe housing, peers who understand, help reaching care, and five stages that step down as you step up.</p>
    <div class="page-hero-image reveal"><img src="/assets/img/sunrise-redrock.jpg" alt="Morning sun rising over the red rock mountains outside Las Vegas" width="1800" height="1200" fetchpriority="high"></div>
  </div>
</section>

<section class="section paper-2" id="services">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">Three kinds of support</span>
      <h2>Housing, peer support and clinical care are different things.</h2>
      <p class="lead">We think you deserve to know exactly who is providing what. Here is how the pieces fit together.</p>
    </div>
    {SERVICES}
    <div class="notice reveal" style="margin-top:24px">{INFO}<p>Housing and peer support are not a substitute for medical or mental health treatment. If you need urgent care, call or text <a href="tel:988">988</a>, or call <a href="tel:911">911</a> in an emergency.</p></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">Why stages matter</span>
      <h2>Change lasts when it happens gradually.</h2>
      <p class="lead">Moving straight from crisis to full independence rarely works. The program has five stages, each matched to a person's level of need. As residents progress, structured support is reduced by about 20% per stage.</p>
      <ul class="check">
        <li>An individual conversation determines where each person starts</li>
        <li>Support steps down as confidence and capability grow</li>
        <li>Support can step back up when life gets hard, without starting over</li>
        <li>Clear milestones, so residents can see their own progress</li>
      </ul>
    </div>
    <div class="media reveal"><img src="/assets/img/holding-hands.jpg" alt="Two people holding hands across a table" width="1200" height="1800" loading="lazy"></div>
  </div>
</section>

<section class="section slate">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">The five stages</span><h2>What each stage looks like.</h2></div>
    <ol class="timeline" style="color:inherit">
      <li class="reveal"><span class="n">01</span><div><h3>Stabilize · full support</h3><p>Rest, safety and a predictable daily rhythm in a secure home. The focus is on settling in and connecting with care, benefits and services.</p></div></li>
      <li class="reveal"><span class="n">02</span><div><h3>Rebuild · 80% support</h3><p>With stability in place, residents set personal goals and build routines around health, recovery, finances, relationships and purpose, with a peer beside them.</p></div></li>
      <li class="reveal"><span class="n">03</span><div><h3>Grow · 60% support</h3><p>Residents take on more of daily life: their own schedule, household responsibilities and commitments in the community. Guidance shifts from directing to coaching.</p></div></li>
      <li class="reveal"><span class="n">04</span><div><h3>Transition · 40% support</h3><p>Preparing for independent living becomes the priority: income, budgeting, a housing plan and the support network that carries forward.</p></div></li>
      <li class="reveal"><span class="n">05</span><div><h3>Thrive · 20% support</h3><p>Residents live independently with a light touch of ongoing connection, so no one takes the last step alone.</p></div></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap split reverse">
    <figure class="media reveal"><img src="/assets/img/peer-conversation.jpg" alt="A man and a woman in relaxed, friendly conversation in armchairs" width="1200" height="1800" loading="lazy" style="object-position:50% 40%"></figure>
    <div class="reveal">
      <span class="eyebrow">Peer support</span>
      <h2>Walking alongside, not ahead.</h2>
      <p class="lead">Peer support staff bring lived experience of recovery and rebuilding. They are mentors and guides, not clinicians, and that is the point.</p>
      <ul class="check">
        <li>Steady encouragement and someone who understands</li>
        <li>Help setting goals and building daily routines</li>
        <li>Practical help with benefits, appointments and paperwork</li>
        <li>Transportation planning across the Las Vegas valley</li>
      </ul>
    </div>
  </div>
</section>

<section class="section paper-2 tight">
  <div class="wrap split">
    <div class="reveal"><h2>Questions about the program?</h2><p class="lead">Who it's for, what it costs, what to expect at the start. We've answered the common ones.</p></div>
    <div class="reveal actions" style="margin-top:0"><a class="btn btn-primary" href="/faq">Read the FAQ {ARROW}</a><a class="btn btn-ghost" href="/intake">Start an inquiry</a></div>
  </div>
</section>
'''


def housing():
    housing_form = form_open("Housing inquiry (phoenixhousinggroup.com)", "housing") + REASSURE + f'''  <div class="form-grid">
    <div><label for="housing-first">First name <span class="req" aria-hidden="true">*</span></label><input id="housing-first" type="text" name="first_name" required autocomplete="given-name"></div>
    <div><label for="housing-last">Last name <span class="req" aria-hidden="true">*</span></label><input id="housing-last" type="text" name="last_name" required autocomplete="family-name"></div>
    <div><label for="housing-email">Email <span class="req" aria-hidden="true">*</span></label><input id="housing-email" type="email" name="email" required autocomplete="email"></div>
    <div><label for="housing-phone">Phone</label><input id="housing-phone" type="tel" name="phone" autocomplete="tel"></div>
{asking_for("housing-role")}    <div><label for="housing-veteran">Veteran status <em>(optional)</em></label>
      <select id="housing-veteran" name="veteran_status"><option value="" selected>Select (optional)</option><option>Veteran</option><option>Not a veteran</option><option>Prefer not to say</option></select></div>
    <div><label for="housing-city">City or area</label><input id="housing-city" type="text" name="city_or_area" placeholder="e.g. North Las Vegas, Las Vegas, Henderson"></div>
    <div><label for="housing-timeline">When is housing needed?</label>
      <select id="housing-timeline" name="timeline"><option value="" selected>Select (optional)</option><option>Immediately</option><option>Within 30 days</option><option>Within 90 days</option><option>Exploring options</option></select></div>
    <div class="full"><label for="housing-message">Message <span class="req" aria-hidden="true">*</span></label><textarea id="housing-message" name="message" required></textarea></div>
    <div class="full"><label class="checkbox"><input type="checkbox" name="newsletter" value="Yes"> Keep me informed about Phoenix Housing Group updates and openings.</label></div>
  </div>
  <p class="form-note">We aim to respond to every message within one business day. Your information is kept private and is never sold.</p>
''' + submit("Submit inquiry") + "</form>"
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Housing</span>
    <h1>A home to steady <em>yourself.</em></h1>
    <p class="lead">A clean, secure, furnished residence in North Las Vegas, paired with the structure and support of The Phoenix Program.</p>
    <div class="page-hero-image reveal"><img src="/assets/img/apartment-furnished.jpg" alt="A bright, furnished living area with a sofa and open kitchen" width="1800" height="1200" fetchpriority="high"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">The residence</span><h2>Calm, cared for and never clinical.</h2><p class="lead">We hold our residence to a high standard because the quality of a home shapes the quality of a fresh start.</p></div>
    <div class="grid three">
      <figure class="card reveal" style="padding:0;overflow:hidden;margin:0"><img src="/assets/img/living-room-1.jpg" alt="A bright living room with a soft sofa" width="1800" height="1013" loading="lazy" style="aspect-ratio:4/3;object-fit:cover"><figcaption style="padding:24px 26px 28px"><h3>Shared living spaces</h3><p>Room to connect with others, or simply to sit somewhere peaceful.</p></figcaption></figure>
      <figure class="card reveal" style="padding:0;overflow:hidden;margin:0"><img src="/assets/img/living-room-2.jpg" alt="An apartment living area beside a kitchen" width="1800" height="1200" loading="lazy" style="aspect-ratio:4/3;object-fit:cover"><figcaption style="padding:24px 26px 28px"><h3>Daily meals</h3><p>Meals are provided each day, so residents can focus on what comes next.</p></figcaption></figure>
      <figure class="card reveal" style="padding:0;overflow:hidden;margin:0"><img src="/assets/img/living-room-3.jpg" alt="A calm, modern living room" width="1800" height="1350" loading="lazy" style="aspect-ratio:4/3;object-fit:cover"><figcaption style="padding:24px 26px 28px"><h3>Quiet space</h3><p>Space to rest, reflect and focus on the next step.</p></figcaption></figure>
    </div>
    <p class="small" style="margin-top:16px">Photos are representative of the living environment.</p>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">What's included</span>
      <h2>A home, and everything around it.</h2>
      <ul class="check">
        <li>Secure, furnished housing maintained to a high standard</li>
        <li>Meals provided daily</li>
        <li>A place in the program stage that fits your needs</li>
        <li>Peer support as part of daily life</li>
        <li>Help connecting with licensed medical, mental health and recovery care</li>
        <li>Transportation planning across North Las Vegas, Las Vegas and Henderson</li>
        <li>A clear plan toward independent living</li>
      </ul>
    </div>
    <div class="reveal">
      <span class="eyebrow">Living together</span>
      <h2 style="font-size:clamp(1.7rem,3.6vw,2.4rem)">A shared home works when everyone feels safe.</h2>
      <p>The residence is substance-free. Shared expectations around respect, safety and taking part in your own plan keep the house calm for everyone, and are talked through openly before move-in.</p>
      <div class="info-box" id="facility">
        <h3 style="font-size:1.25rem">Facility information</h3>
        <p style="margin-bottom:8px"><strong>Location:</strong> North Las Vegas, Nevada, serving the Las Vegas valley.</p>
        <p style="margin-bottom:8px"><strong>Address:</strong> shared directly with residents, families and referral partners during intake, to protect resident privacy.</p>
        <p style="margin-bottom:8px"><strong>Accessibility:</strong> tell us about any accessibility needs when you reach out, and we'll talk through what's possible.</p>
        <p style="margin:0"><strong>Licensing and inspections:</strong> documentation will be listed on our <a href="/governance">governance page</a> as it is published.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="apply">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">Housing inquiry</span>
      <h2>Let's find out if we're a fit.</h2>
      <p class="lead">Whether you're asking for yourself, someone you love or a client, this is a good place to start. Tell us a little about the situation and our intake team will follow up.</p>
      <p>There's no obligation and no judgment. If you'd rather talk first, <a href="/schedule">request a confidential call</a>.</p>
    </div>
    <div class="reveal">{housing_form}</div>
  </div>
</section>
'''


def about():
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">About Phoenix Housing Group</span>
    <h1>Built on a simple belief.</h1>
    <p class="lead">{STATEMENT} We exist to give people a stable place to live and the support to rebuild a life of their own.</p>
    <div class="page-hero-image reveal"><img src="/assets/img/sunrise-ridge.jpg" alt="Sunrise breaking over a mountain ridge near Las Vegas" width="1800" height="1012" fetchpriority="high"></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="media reveal"><img src="/assets/img/group-session.jpg" alt="People sitting together in conversation in a sunlit room" width="1200" height="1796" loading="lazy"></div>
    <div class="reveal">
      <span class="eyebrow">Why the phoenix</span>
      <h2>Rising, again and again.</h2>
      <p class="lead">The phoenix rises from what came before. That's how we see every person who comes through our door, whatever brought them here.</p>
      <p>Phoenix Housing Group runs The Phoenix Program in North Las Vegas. Our work began with a focus on veterans, and veterans remain at the heart of who we serve. The need we saw was wider: people in recovery, people living with mental health conditions, people who had lost their housing, and families with nowhere steady to turn.</p>
      <p>So we opened our door to any adult ready to rebuild. We offer a safe place to live, a daily structure, peers who understand, and help reaching the care and resources each person needs.</p>
    </div>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">What we stand for</span><h2>Our values.</h2></div>
    <div class="grid three">
      <div class="card reveal"><h3>Dignity</h3><p>Every person is treated as capable, worthy and more than their hardest season.</p></div>
      <div class="card reveal"><h3>Safety</h3><p>A calm, secure home comes first, because healing needs somewhere steady to happen.</p></div>
      <div class="card reveal"><h3>Honesty</h3><p>We say clearly what we do and don't do, and we only report results we can stand behind.</p></div>
      <div class="card reveal"><h3>Lived experience</h3><p>People who have walked this road help others find their way along it.</p></div>
      <div class="card reveal"><h3>Partnership</h3><p>No single organization can do this alone. We work openly with providers, agencies and communities.</p></div>
      <div class="card reveal"><h3>Independence</h3><p>Success means a person no longer needs us, and leaves with the skills and support to thrive.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">How we talk about people</span>
      <h2>Words shape how people are treated.</h2>
      <p class="lead">We use person-first, respectful language. We say "a person in recovery," not labels that define someone by a diagnosis or a hard chapter.</p>
      <p>We don't use fear or shame to tell our story, and we don't share anyone's story without their informed consent.</p>
    </div>
    <div class="reveal">
      <div class="grid">
        <a class="card" href="/governance"><h3>Leadership &amp; governance</h3><p>Who leads Phoenix, how we're structured and how residents are safeguarded.</p><span class="link-arrow">Read more {ARROW}</span></a>
        <a class="card" href="/community"><h3>Community</h3><p>Being a good neighbor and ways to get involved.</p><span class="link-arrow">Read more {ARROW}</span></a>
        <a class="card" href="/press"><h3>Newsroom</h3><p>Announcements, media resources and brand assets.</p><span class="link-arrow">Read more {ARROW}</span></a>
      </div>
    </div>
  </div>
</section>
'''
