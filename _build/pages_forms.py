"""Intake, Schedule, Contact, Privacy, SMS terms, Thank you, 404."""
from layout import ARROW, INFO, PHONE_DISPLAY, PHONE_TEL, form_open, asking_for, submit, REASSURE, SMS_CONSENT, esc

SUBSTANCES = ["Alcohol", "Fentanyl", "Heroin", "Methamphetamine (Crystal Meth)", "Cocaine", "Crack Cocaine",
              "Prescription Opioids (Percocet, Oxycodone, Hydrocodone)", "Benzodiazepines (Xanax, Valium, Klonopin)",
              "Prescription Stimulants (Adderall, Ritalin)", "Marijuana / Cannabis", "Synthetic Marijuana (K2 / Spice)",
              "PCP (Angel Dust)", "Ecstasy / MDMA (Molly)", "Inhalants", "Kratom", "Other Prescription Medications",
              "Multiple Substances (Polysubstance Use)", "Gambling", "Other Behavioral Addiction"]
INSURANCE = ["Molina Medicaid", "CareSource Medicaid", "Centerville Medicare", "HealthSpring HMO", "Prominence PPO", "Aetna PPO", "Cigna PPO", "SelectHealth PPO"]
RECOVERY = ["Yes, I am ready to begin my recovery journey.", "I am currently in recovery and need supportive housing.",
            "I am currently receiving treatment.", "I am exploring my options.", "I am seeking assistance for someone else.",
            "Recovery support isn't part of what I'm looking for."]


def intake():
    subs = "\n".join(f'        <label class="checkbox"><input type="checkbox" name="substance_use" value="{esc(s)}"> {esc(s)}</label>' for s in SUBSTANCES)
    ins_opts = "".join(f"<option>{esc(i)}</option>" for i in INSURANCE)
    rec = "\n".join(f'        <label class="checkbox"><input type="radio" name="recovery_status" value="{esc(r)}"> {esc(r)}</label>' for r in RECOVERY)
    form = form_open("New intake: Take Your First Step (phoenixhousinggroup.com)", "intake") + REASSURE + f'''  <div class="form-grid">
    <div><label for="in-first">First name <span class="req" aria-hidden="true">*</span></label><input id="in-first" type="text" name="first_name" required autocomplete="given-name"></div>
    <div><label for="in-last">Last name <span class="req" aria-hidden="true">*</span></label><input id="in-last" type="text" name="last_name" required autocomplete="family-name"></div>
    <div><label for="in-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="in-phone" type="tel" name="phone" required autocomplete="tel"></div>
    <div><label for="in-email">Email</label><input id="in-email" type="email" name="email" autocomplete="email"></div>
{SMS_CONSENT}{asking_for("in-for")}    <div><label for="in-contact">Best way to reach you <span class="req" aria-hidden="true">*</span></label>
      <select id="in-contact" name="best_contact" required><option value="" disabled selected>Select one</option><option>Call</option><option>Text</option><option>Either is fine</option><option>Email only</option></select></div>
    <div class="full"><label for="in-safe">Is it safe for us to leave a voicemail or send a text to this number? <em>(optional)</em></label>
      <select id="in-safe" name="safe_to_contact"><option value="" selected>Select (optional)</option><option>Yes, voicemail and texts are fine</option><option>Calls only, please don't leave a message</option><option>Texts only</option><option>Please contact me by email only</option></select></div>
    <div><label for="in-pronouns">Pronouns <em>(optional)</em></label><input id="in-pronouns" type="text" name="pronouns" placeholder="e.g. she/her, he/him, they/them"></div>
    <div><label for="in-language">Preferred language <em>(optional)</em></label><input id="in-language" type="text" name="preferred_language" placeholder="e.g. English, Spanish"></div>
    <div class="full"><span class="label-text" id="needs-label">What would help most right now? <em>Choose any.</em></span>
      <div class="choice-grid" role="group" aria-labelledby="needs-label">
        <label class="checkbox"><input type="checkbox" name="needs" value="Safe housing"> Safe housing</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Recovery / substance use support"> Recovery or substance use support</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Mental health support"> Mental health support</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Peer support"> Peer support</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Veteran services"> Veteran services</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Employment / income"> Employment or income</label>
        <label class="checkbox"><input type="checkbox" name="needs" value="Not sure yet"> Not sure yet</label>
      </div>
    </div>
    <div><label for="in-city">City or area</label><input id="in-city" type="text" name="city_or_area" placeholder="e.g. North Las Vegas"></div>
    <div><label for="in-when">When do you need a place?</label>
      <select id="in-when" name="timeline"><option value="" selected>Select (optional)</option><option>Tonight or as soon as possible</option><option>Within a week</option><option>Within a month</option><option>Just exploring</option></select></div>
    <div><label for="in-veteran">Veteran status <em>(optional)</em></label>
      <select id="in-veteran" name="veteran_status"><option value="" selected>Select (optional)</option><option>Veteran</option><option>Family member of a veteran</option><option>Not a veteran</option><option>Prefer not to say</option></select></div>
    <div><label for="in-insurance">Insurance <em>(if any)</em></label>
      <select id="in-insurance" name="insurance"><option value="" selected>Select (optional)</option>{ins_opts}<option>Other insurance</option><option>No insurance</option><option>Not sure</option></select>
      <input type="text" name="insurance_other" class="other-field" placeholder="Name of your insurance plan" aria-label="Name of your insurance plan" hidden>
    </div>
    <div class="full form-section">
      <h3>Substance use or addiction</h3>
      <span class="label-text" id="sub-label">Is there a type of substance use or addiction you're seeking support for? <em>Optional. Select all that apply.</em></span>
      <div class="choice-grid" role="group" aria-labelledby="sub-label">
{subs}
        <label class="checkbox"><input type="checkbox" name="substance_use" value="Other" data-toggle="in-sub-other"> Other (please specify)</label>
        <label class="checkbox"><input type="checkbox" name="substance_use" value="Not Sure"> Not sure</label>
        <label class="checkbox"><input type="checkbox" name="substance_use" value="Prefer Not to Disclose"> Prefer not to say</label>
        <label class="checkbox"><input type="checkbox" name="substance_use" value="Not applicable"> Doesn't apply to me</label>
      </div>
      <input id="in-sub-other" type="text" name="substance_use_other" class="other-field" placeholder="Please specify" aria-label="Other substance or addiction, please specify" hidden>
    </div>
    <div class="full form-section">
      <h3>Recovery</h3>
      <span class="label-text" id="rec-label">Are you looking for help with recovery? <em>Optional.</em></span>
      <div class="radio-list" role="radiogroup" aria-labelledby="rec-label">
{rec}
      </div>
    </div>
    <div class="full"><label for="in-msg">Anything you want us to know?</label><textarea id="in-msg" name="message" style="min-height:110px" placeholder="Optional. Share as little or as much as you like."></textarea></div>
  </div>
  <p class="form-note">Reaching out is free and confidential. Your information is used only to help Phoenix Housing Group understand your needs and decide on next steps, and is accessible only to authorized Phoenix Housing Group personnel. Submitting this form does not guarantee admission.</p>
''' + submit("Send my inquiry", "btn-ochre") + "</form>"
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Start an inquiry</span>
    <h1>Take the first step.</h1>
    <p class="lead">A short, confidential form. Reaching out is free, and a real person from our intake team will follow up.</p>
  </div>
</section>
<section class="section paper-2" style="padding-top:clamp(48px,7vw,80px)">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">What happens next</span>
      <h2>Simple, human, no pressure.</h2>
      <ol class="timeline">
        <li><span class="n">01</span><div><h3>Share a little</h3><p>Fill in what you're comfortable with. Only a few fields are required.</p></div></li>
        <li><span class="n">02</span><div><h3>We reach out</h3><p>Our intake team aims to contact you within one business day, using the method you choose.</p></div></li>
        <li><span class="n">03</span><div><h3>Talk it through</h3><p>A confidential conversation about your situation, the program and what it costs. Prefer to pick a time? <a href="/schedule">Request a call.</a></p></div></li>
        <li><span class="n">04</span><div><h3>Plan next steps</h3><p>If it's a good fit, we agree a move-in plan together. If it isn't, we'll try to point you somewhere that is.</p></div></li>
      </ol>
      <div class="info-box">
        <h3 style="font-size:1.2rem">Insurance</h3>
        <p>You don't need insurance to reach out. If you have coverage, sharing it helps us coordinate with licensed providers for any clinical care. Plans we work with include:</p>
        <ul>{"".join(f"<li>{esc(i)}</li>" for i in INSURANCE)}</ul>
        <p style="margin:14px 0 0">Not sure about your plan, or uninsured? Reach out anyway and we'll talk it through.</p>
      </div>
      <div class="notice" style="margin-top:20px">{INFO}<p>Need help right now? Call or text <a href="tel:988">988</a>. In an emergency, call <a href="tel:911">911</a>. For local resources, call <a href="tel:211">211</a>.</p></div>
    </div>
    <div class="reveal">{form}</div>
  </div>
</section>
'''


def schedule():
    days = "".join(f'<label class="checkbox"><input type="checkbox" name="preferred_days" value="{d}"> {d}</label>' for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    form = form_open("Confidential call request (phoenixhousinggroup.com)", "schedule") + REASSURE + f'''  <div class="form-grid">
    <div><label for="sc-first">First name <span class="req" aria-hidden="true">*</span></label><input id="sc-first" type="text" name="first_name" required autocomplete="given-name"></div>
    <div><label for="sc-last">Last name</label><input id="sc-last" type="text" name="last_name" autocomplete="family-name"></div>
    <div><label for="sc-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="sc-phone" type="tel" name="phone" required autocomplete="tel"></div>
    <div><label for="sc-email">Email</label><input id="sc-email" type="email" name="email" autocomplete="email"></div>
{SMS_CONSENT}{asking_for("sc-for", "This call is about")}    <div><label for="sc-method">Call or text? <span class="req" aria-hidden="true">*</span></label>
      <select id="sc-method" name="best_contact" required><option value="" disabled selected>Select one</option><option>Phone call</option><option>Text first, then call</option></select></div>
    <div class="full"><span class="label-text" id="days-label">Best days <span class="req" aria-hidden="true">*</span></span>
      <div class="choice-grid days" role="group" aria-labelledby="days-label" data-require-one>{days}</div>
    </div>
    <div><label for="sc-time">Best time <span class="req" aria-hidden="true">*</span></label>
      <select id="sc-time" name="preferred_time" required><option value="" disabled selected>Select one</option><option>Morning (8am to 12pm)</option><option>Afternoon (12pm to 5pm)</option><option>Evening (5pm to 8pm)</option><option>Any time</option></select></div>
    <div><label for="sc-urgent">How urgent is this?</label>
      <select id="sc-urgent" name="urgency"><option value="" selected>Select (optional)</option><option>Urgent: today if possible</option><option>Soon: this week</option><option>Not urgent</option></select></div>
    <div class="full"><label for="sc-safe">Is it safe to leave a voicemail or text? <em>(optional)</em></label>
      <select id="sc-safe" name="safe_to_contact"><option value="" selected>Select (optional)</option><option>Yes, voicemail and texts are fine</option><option>Calls only, please don't leave a message</option><option>Texts only</option></select></div>
    <div class="full"><label for="sc-msg">Anything we should know before we call?</label><textarea id="sc-msg" name="message" style="min-height:100px" placeholder="Optional"></textarea></div>
  </div>
  <p class="form-note">Calls are confidential. We'll confirm your time by text or email before we call.</p>
''' + submit("Request my call") + "</form>"
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Request a confidential call</span>
    <h1>Talk to a real person, when it suits you.</h1>
    <p class="lead">People looking for housing, families and partner agencies can request a call. Tell us when you're free and we'll confirm the time with you.</p>
  </div>
</section>
<section class="section paper-2" style="padding-top:clamp(48px,7vw,80px)">
  <div class="wrap split top">
    <div class="reveal">
      <span class="eyebrow">What to expect</span>
      <h2>Confidential. Judgment-free. Practical.</h2>
      <p class="lead">You'll speak with a member of our intake or peer support team, not an automated line. We'll listen, answer your questions and talk through next steps.</p>
      <ul class="check">
        <li>About 20 minutes, by phone, or text first if you prefer</li>
        <li>No paperwork needed before the call</li>
        <li>Families and agencies are welcome to call on someone's behalf</li>
        <li>We'll confirm the time before we reach out</li>
      </ul>
      <p style="margin-top:24px">Prefer to write it down? <a href="/intake">Start an inquiry</a> instead. You can also call us at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
    </div>
    <div class="reveal">{form}</div>
  </div>
</section>
'''


TOPICS = [("self", "Housing or the program for myself"), ("family", "Housing or the program for a family member"),
          ("referral", "Making a referral (agency, case manager, provider)"), ("partnership", "Partnership or property opportunity"),
          ("philanthropy", "Philanthropy or grants (we are not accepting public donations at this time)"),
          ("volunteer", "Volunteering or offering skills"), ("neighbor", "Neighbor or community question"),
          ("concern", "Resident concern or safeguarding"), ("media", "Media or press"), ("general", "General inquiry")]


def contact():
    opts = "".join(f'<option data-key="{k}">{esc(v)}</option>' for k, v in TOPICS)
    form = form_open("Contact form (phoenixhousinggroup.com)", "contact") + REASSURE + f'''  <div class="form-grid">
    <div><label for="contact-first">First name <span class="req" aria-hidden="true">*</span></label><input id="contact-first" type="text" name="first_name" required autocomplete="given-name"></div>
    <div><label for="contact-last">Last name <span class="req" aria-hidden="true">*</span></label><input id="contact-last" type="text" name="last_name" required autocomplete="family-name"></div>
    <div><label for="contact-email">Email <span class="req" aria-hidden="true">*</span></label><input id="contact-email" type="email" name="email" required autocomplete="email"></div>
    <div><label for="contact-phone">Phone</label><input id="contact-phone" type="tel" name="phone" autocomplete="tel"></div>
    <div class="full"><label for="contact-topic">How can we help? <span class="req" aria-hidden="true">*</span></label>
      <select id="contact-topic" name="topic" required data-topic-select><option value="" disabled selected>Select a topic</option>{opts}</select></div>
    <div class="full"><label for="contact-message">Message <span class="req" aria-hidden="true">*</span></label><textarea id="contact-message" name="message" required></textarea></div>
    <div class="full"><label class="checkbox"><input type="checkbox" name="newsletter" value="Yes"> Keep me informed about Phoenix Housing Group updates and openings.</label></div>
  </div>
  <p class="form-note">We aim to respond to every message within one business day. Your information is kept private and is never sold.</p>
''' + submit("Send message") + "</form>"
    return f'''
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Contact</span>
    <h1>We read every message.</h1>
    <p class="lead">Questions about the program, referrals, partnerships, media or a concern? Reach out and a member of our team will follow up.</p>
  </div>
</section>
<section class="section paper-2" id="partners" style="padding-top:clamp(48px,7vw,80px)">
  <div class="wrap split top">
    <div class="reveal">
      <h3>Looking for housing or support?</h3>
      <p>The quickest route is the <a href="/intake">intake form</a>, or <a href="/schedule">request a confidential call</a>.</p>
      <h3 style="margin-top:32px">Call us</h3>
      <p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
      <h3 style="margin-top:32px">Partners, agencies and referrals</h3>
      <p>Providers, agencies, funders, companies and community organizations can learn more on our <a href="/partnerships">partnerships page</a>, or choose the matching topic here.</p>
      <h3 style="margin-top:32px">Media</h3>
      <p>Visit the <a href="/press">newsroom</a> for background and brand assets, or choose "Media or press" below.</p>
      <div class="notice" style="margin-top:28px">{INFO}<p>This form isn't monitored around the clock. If you need help right now, call or text <a href="tel:988">988</a>, or call <a href="tel:911">911</a> in an emergency.</p></div>
    </div>
    <div class="reveal">{form}</div>
  </div>
</section>
'''


def privacy():
    return '''
<section class="section">
  <div class="wrap prose">
    <span class="eyebrow">Legal</span>
    <h1 style="font-size:clamp(2.4rem,6vw,3.8rem)">Privacy Policy</h1>
    <p class="lead">Phoenix Housing Group respects your privacy. This policy explains what information we collect through this website and how we use it. It also covers our nondiscrimination, accessibility and photo credit notices.</p>
    <h2>Information we collect</h2>
    <p>When you submit a form on this site (an intake form, a call request, a housing inquiry, a partnership inquiry, a contact message or a newsletter signup), we collect the information you choose to provide, such as your name, phone number, email address and the details of your message.</p>
    <h2>How we use it</h2>
    <p>We use the information you provide solely to respond to your inquiry, connect you with our intake team, evaluate housing and program requests, communicate with you about the program and, if you opt in, send occasional updates. We do not sell or rent your personal information to anyone.</p>
    <h2>Sensitive information</h2>
    <p>You may choose to share information about your health, recovery or personal circumstances. We treat everything you share as confidential and use it only to help you. Please share only what you are comfortable sharing; nothing is required to start a conversation. This website is not a secure channel for medical information.</p>
    <h2>Form processing</h2>
    <p>Form submissions are delivered to our team by a third-party form delivery service, FormSubmit, which processes your submission only to forward it to us.</p>
    <h2 id="sms">Text messaging (SMS)</h2>
    <p>We record your texting preference and use your mobile number to send the program messages you agree to receive. You can opt out at any time by replying STOP.</p>
    <p>We do not sell or share mobile numbers or texting consent with third parties for their own marketing. We may share this information with providers that deliver our texts and process opt-outs. See our <a href="/sms-terms">SMS Terms &amp; Conditions</a>.</p>
    <h2>Cookies, fonts and analytics</h2>
    <p>This site does not use advertising or tracking cookies, and it does not run third-party analytics. Our fonts and images are served from our own website, so loading a page does not send your information to font or advertising providers.</p>
    <h2>Children</h2>
    <p>This website and our program are intended for adults. We do not knowingly collect information from children under 13.</p>
    <h2>Your choices</h2>
    <p>You may ask us at any time to update or delete the information you have shared with us, or to stop receiving updates, by contacting us through the <a href="/contact">contact form</a>.</p>
    <h2 id="nondiscrimination">Nondiscrimination and Fair Housing</h2>
    <p>Phoenix Housing Group is an Equal Housing Opportunity provider. We welcome everyone who is ready to rebuild, and we do not discriminate on the basis of race, color, religion, sex, disability, familial status, national origin, age, sexual orientation or gender identity, in keeping with the Fair Housing Act and applicable Nevada law. We use respectful, person-first language in everything we write.</p>
    <h2 id="accessibility">Accessibility</h2>
    <p>We are committed to making this website usable by everyone, and we aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 Level AA. If you have trouble using any part of this site, or need information in another format, please reach out through the <a href="/contact">contact form</a> and we will help.</p>
    <h2 id="credits">Photo credits</h2>
    <p>Some photographs on this website are stock images used under license and show models, not Phoenix Housing Group residents or staff. Images on the home page ("Who we welcome"), The Phoenix Program page ("Peer support") and the Community page are by <a href="https://www.magnific.com/author/magnific" rel="nofollow noopener">magnific</a> on <a href="https://www.magnific.com" rel="nofollow noopener">Magnific</a>. Other photographs are from <a href="https://unsplash.com" rel="nofollow noopener">Unsplash</a>, used under the Unsplash License.</p>
    <h2>Changes to this policy</h2>
    <p>We may update this policy from time to time. The most current version will always be posted on this page.</p>
    <p><em>Last updated: December 2026</em></p>
  </div>
</section>
'''


def sms_terms():
    return f'''
<section class="section">
  <div class="wrap prose">
    <span class="eyebrow">Text messaging</span>
    <h1 style="font-size:clamp(2.4rem,6vw,3.8rem)">SMS Terms and Conditions</h1>
    <p class="lead">The Phoenix Program sends intake, appointment, and transportation updates, plus replies to calls or texts, to people who opt in. Texting is optional. Message frequency varies. Message and data rates may apply. Reply STOP to opt out or HELP for help, or call <a href="tel:17252041811">725-204-1811</a>. See our <a href="/privacy">Privacy Policy</a>.</p>
    <h2>Programs and message types</h2>
    <p>If you opt in, The Phoenix Program (Phoenix Housing Group) may text you about intake, appointments, transportation and rides, and replies to your calls or texts. We only send texts to people who have agreed to receive them.</p>
    <h2>Opting in</h2>
    <p>Texting is optional. You can opt in by checking the text-messaging consent box on our intake or callback forms. You are never required to agree to texts in order to apply for housing or to receive help from us.</p>
    <h2>Opting out</h2>
    <p>You can opt out at any time by replying STOP to any message. After you reply STOP, we will stop sending program texts to that number. You may receive a single confirmation message letting you know you have been unsubscribed.</p>
    <h2>Getting help</h2>
    <p>Reply HELP to any message for help, or call us at <a href="tel:17252041811">725-204-1811</a>.</p>
    <h2>Message frequency and cost</h2>
    <p>Message frequency varies based on your needs and your interactions with our team. Message and data rates may apply, depending on your mobile plan and carrier.</p>
    <h2>Carriers</h2>
    <p>Mobile carriers are not liable for delayed or undelivered messages.</p>
    <h2>Privacy</h2>
    <p>We record your texting preference and use your mobile number to send the program messages you agree to receive. We do not sell or share mobile numbers or texting consent with third parties for their own marketing. See our <a href="/privacy">Privacy Policy</a> for more.</p>
    <p><em>Last updated: December 2026</em></p>
  </div>
</section>
'''


def thank_you():
    return f'''
<section class="thanks">
  <div class="wrap narrow">
    <div class="tick"><svg viewBox="0 0 24 24" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg></div>
    <span class="eyebrow">Received</span>
    <h1 style="font-size:clamp(2.4rem,6vw,4rem)">Thank you. Your first step is taken.</h1>
    <p class="lead">Your message has reached the Phoenix Housing Group team. We aim to follow up within one business day, using the contact method you chose.</p>
    <p class="small">If you need help right now, call or text <a href="tel:988">988</a>. In an emergency, call <a href="tel:911">911</a>.</p>
    <div class="actions"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="/faq">Read the FAQ</a></div>
  </div>
</section>
'''


def not_found():
    return f'''
<section class="thanks">
  <div class="wrap narrow">
    <img src="/assets/img/logo-mark.png" alt="" width="95" height="128" style="width:72px;margin:0 auto 24px">
    <span class="eyebrow">Page not found</span>
    <h1 style="font-size:clamp(2.4rem,6vw,4rem)">That page has moved on.</h1>
    <p class="lead">The page you're looking for doesn't exist or may have moved.</p>
    <div class="actions"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="/intake">Start an inquiry</a></div>
  </div>
</section>
'''
