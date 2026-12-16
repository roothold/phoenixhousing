"""Home page (experience v2): one idea per section, short copy, same verified facts."""
from pages_core import impact_tiles, any_verified, stages_html


def _words(text, start):
    parts = text.split()
    html = " ".join(f'<span class="w" style="--i:{start + i}"><span>{w}</span></span>' for i, w in enumerate(parts))
    return html, start + len(parts)


def hero():
    headline, _ = _words("Your new beginning starts here.", 0)
    return f'''
<section class="hero hero-rise">
  <div class="hero-media"><img src="/assets/img/sunrise-valley.jpg" alt="" width="1800" height="1286" fetchpriority="high"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  <canvas class="hero-embers" aria-hidden="true"></canvas>
  <img class="hero-mark" src="/assets/img/phoenix-mark-light.svg" alt="" width="760" height="1020" aria-hidden="true">
  <div class="wrap">
    <p class="hero-place"><span>North Las Vegas, Nevada</span></p>
    <h1 aria-label="Your new beginning starts here."><span aria-hidden="true">{headline}</span></h1>
    <p class="hero-services">Safe, Supportive Housing. Access to Medical &amp; Behavioral Health Services. Transportation. Meaningful Support.</p>
    <span class="hero-rule" aria-hidden="true"></span>
    <p class="hero-more">More than housing.</p>
    <p class="hero-hope">A path to <strong>HOPE</strong> and a <strong>FUTURE</strong>.</p>
    <div class="actions">
      <a class="btn btn-ochre" href="/intake">Find Housing &amp; Support <span aria-hidden="true">&rarr;</span></a>
      <a class="btn btn-light" href="/intake?topic=referral">Refer an Individual <span aria-hidden="true">&rarr;</span></a>
    </div>
  </div>
</section>
'''


def home(metrics):
    if any_verified(metrics):
        verified = [m for m in metrics if m.get("status") == "verified"]
        impact_block = f'<div class="tiles">{impact_tiles(verified, 3)}</div>'
    else:
        impact_block = ('<p class="pending-note reveal">We are currently verifying our first set of measured results. '
                        'Stay tuned for our astonishing results!</p>')
    return hero() + f'''
<section class="section">
  <div class="wrap">
    <h2 class="section-title pathways-title reveal">I'm here because&hellip;</h2>
    <div class="grid pathways">
      <a class="card reveal" href="/intake"><h3>I need a safe place to live</h3><p>Reaching out is free and confidential.</p><span class="card-link">Apply Now</span></a>
      <a class="card reveal" href="/schedule"><h3>I'm referring someone I love</h3><p>Call to find out how we can help your loved one.</p><span class="card-link">Schedule a Call</span></a>
      <a class="card reveal" href="/intake?topic=referral"><h3>I want to refer a client</h3><p>For providers, case managers and agencies.</p><span class="card-link">Send a Referral</span></a>
      <a class="card reveal" href="/partnerships"><h3>I want to help</h3><p>Volunteer, Partner with Us<br>Foundations, Businesses, Artists, Advocates</p><span class="card-link">Explore Partnerships</span></a>
    </div>
    <h2 class="section-title jobs-title reveal">Job Opportunities</h2>
    <a class="card jobs-card reveal" href="/contact?topic=jobs"><h3>I want to be a part of The Phoenix Group</h3><span class="card-link">Apply for a Position</span></a>
  </div>
</section>

<section class="section paper-2">
  <div class="wrap split">
    <figure class="media reveal"><img src="/assets/img/welcome-greeting.jpg" alt="An older man and two women greet each other warmly at a table in a bright, plant-filled room" width="1200" height="1800" loading="lazy" style="object-position:50% 30%"></figure>
    <div class="reveal">
      <h2>Are you ready for a new beginning?</h2>
      <p class="lead">We are committed to every adult who is ready to rebuild their life!</p>
      <p class="welcome-intro">You are a likely candidate if:</p>
      <ul class="welcome-list">
        <li>You are in, or ready for, recovery</li>
        <li>You live with mental or physical health conditions, or both</li>
        <li>You have lost your home, or are about to</li>
        <li>You are a veteran</li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2 class="section-title reveal">Services offered</h2>
    <div class="grid services">
      <article class="card reveal"><h3>Housing</h3><p>We offer furnished respite housing in North Las Vegas that is substance-free, with structured living.</p><p class="provider">Provided by Phoenix Housing Group</p></article>
      <article class="card reveal"><h3>Meals</h3><p>Each individual receives three meals a day.</p><p class="provider">Provided by The Phoenix Program</p></article>
      <article class="card reveal"><h3>Transportation</h3><p>We provide transportation to each individual&rsquo;s clinical care appointments.</p><p class="provider">Provided by The Phoenix Program</p></article>
      <article class="card clinical reveal"><h3>Clinical care</h3><p>We connect individuals with medical, mental health and recovery treatment.</p><p class="provider">Provided by licensed medical professionals</p></article>
      <article class="card reveal"><h3>Peer support</h3><p>Mentors with lived experience help our residents reach their goals, establish and maintain routines, access benefits and schedule appointments.</p><p class="provider">Provided by The Phoenix Program</p></article>
    </div>
  </div>
</section>

<section class="section slate">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>As <span class="h-gold">you</span> grow <span class="h-gold">stronger</span>, our level of support lightens by 1/5.</h2>
      <p class="lead">Below are the five stages of our structured support system.</p>
    </div>
    <div class="stages">{stages_html(compact=True)}</div>
    <p class="section-more section-more-lg reveal"><a href="/program">How the program works</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap split top">
    <div class="reveal">
      <h2>Track our impact</h2>
      <p class="lead">Our measured results will be published in the link below only as our records are verified.</p>
      <p><a href="/impact">What we measure</a></p>
    </div>
    <div class="reveal">{impact_block}</div>
  </div>
</section>

<section class="section statement center">
  <img class="bg" src="/assets/img/sunrise-ridge.jpg" alt="" width="1800" height="1012" loading="lazy">
  <div class="wrap">
    <h2>Reach out when you're ready.</h2>
    <div class="actions actions-center"><a class="btn btn-ochre" href="/intake">Start an inquiry</a><a class="btn btn-light" href="/schedule">Request a call</a></div>
  </div>
</section>
'''
