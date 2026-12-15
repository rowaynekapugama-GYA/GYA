# Service pages added by the autopilot plan (October 2026).
# One page per service so each one can own its own searches. The approved copy
# in pages.py is untouched; these pages link back to it as their hub.
# Facts used here must exist in autopilot/facts.md.
ORG = {"@id": ORG_ID}
CALL = f'<a class="btn" href="tel:{PHONE}"><span class="dot"></span>Call 1300 889 840</a>'

def steps(items):
    out = '<ul class="list">'
    for title, line, more in items:
        extra = "".join(f"<p>{m}</p>" for m in more)
        out += f'<li class="reveal"><strong>{title}</strong><div><p>{line}</p>{extra}</div></li>'
    return out + "</ul>"

# ================= DENTAL SEO =================
SEO_FAQ, SEO_FAQ_S = faq([
 ("How long until dental SEO works?", "Map movement usually shows in 6 to 10 weeks. Competitive treatment terms like \"dental implants\" take 4 to 9 months. Google Ads covers the gap from week one."),
 ("Do I need SEO if I'm already running Google Ads?", "Usually yes. Ads stop the day you stop paying. The map listing and treatment pages keep working, and they get cheaper over time."),
 ("Will you work with my competitor?", "Not if they're a dental practice within 7km of you."),
 ("Can I use my Google reviews on my website?", "Not as testimonials about clinical care. Patients can leave them and you can reply to them, and they help your map ranking, but they can't be reused as promotional content."),
 ("Do you work outside Sydney?", "Yes. We're based in Sydney and work with clinics Australia-wide."),
])

def dental_seo_body(R):
    crumbs = [("Home", "index.html"), ("Dental marketing", "dental-marketing.html"), ("Dental SEO", "dental-seo.html")]
    return f"""
<section class="page-hero"><div class="wrap">
  {crumbs_html(R, crumbs)}
  <p class="eyebrow">Dental SEO</p>
  <h1 style="margin-top:22px">Dental SEO that starts with the map, because that's where your <span class="u">patients click</span>.</h1>
  <p class="lead">Someone searches "dentist near me" and gets three practices on a map. Most of them never scroll past it. We get your practice into that map, then build the site and content underneath it so it stays there.</p>
  <p class="muted" style="margin-top:14px">We do this for more than 100 dental clinics across Australia.</p>
  <div class="hero-actions">{CALL}<a class="btn ghost" href="#how">How we do it</a></div>
</div></section>

<section class="section tight" id="how"><div class="wrap">
  <div class="grid g3" style="margin-bottom:clamp(40px,6vw,80px)">
    <div class="stat reveal"><strong>100+</strong><span>dental clinics we manage</span></div>
    <div class="stat reveal"><strong>6 to 10 weeks</strong><span>for map movement, usually</span></div>
    <div class="stat reveal"><strong>7km</strong><span>minimum gap between our dental clients</span></div>
  </div>
  <p class="eyebrow reveal" style="margin-bottom:18px">The order we do it in</p>
  {steps([
   ("1. Your map listing first", "Your Google Business Profile is the most valuable thing you own online, and most practices treat it as a form they filled in once.",
    ["We set the right primary category, list every treatment as a service, add real photos of your team and rooms, and make your hours accurate. Google leans towards practices that are open when someone searches, so hours matter more than they used to.",
     "Then we make your name, address and phone number match everywhere they appear online. Mismatched details are the most common reason a good practice sits fourth in its own suburb."]),
   ("2. Reviews, steadily", "Reviews are one of the biggest things Google weighs on the map, and a steady flow beats a burst.",
    ["We set up a simple way for patients to leave one and help you reply, without crossing AHPRA's line: patients can review you, but reviews can't be reused as testimonials in your ads."]),
   ("3. A page for every treatment", "\"Dental implants\" and \"check-up and clean\" are different searches from different people.",
    ["Each treatment gets its own page that answers what patients actually ask: what it involves, roughly how long it takes, and how to book. A single services page rarely ranks first for anything."]),
   ("4. The technical work underneath", "Fast on a phone, clean structure, and the right schema so Google and AI assistants know exactly what you do and where.",
    ["It's the unglamorous part, and it's what holds everything else up."]),
   ("5. AI search", "Patients now ask ChatGPT and Google's AI whether they need a crown or a filling, or who can see them today.",
    [f"We write your pages so the answer is clear in the first lines, which is what those assistants quote. <a class=\"link\" href=\"{R}ai-marketing.html\">More on AI search</a>."]),
  ])}
</div></section>

<section class="section dark"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">How long it takes</p><h2 style="margin-top:18px">Straight answer: weeks for the map, months for the big terms.</h2></div>
    <div class="reveal">
      <p class="lead">Map movement usually shows in 6 to 10 weeks. Competitive treatment terms like "dental implants" take 4 to 9 months.</p>
      <p style="margin-top:18px">That gap is why most of our clients run Google Ads at the start. Ads bring enquiries in days while SEO builds, and they tell us which treatments actually convert before we spend months ranking for them. <a class="link" href="{R}dental-marketing.html">See everything we do for dentists</a>.</p>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">What happens to the enquiries</p><h2 style="margin-top:18px">Ranking is half the job.</h2></div>
    <div class="reveal">
      <p class="lead">An enquiry answered in a minute behaves completely differently to one answered the next morning.</p>
      <p style="margin-top:18px">Every enquiry from search goes through SmileOX, our own lead platform. It replies instantly, asks the questions your team would ask, scores the lead, and texts back the calls you miss. Your team only speaks to people ready to book. <a class="link" href="{R}smileox.html">See how SmileOX works</a>.</p>
    </div>
  </div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="grid g2">
    <div class="card reveal"><h3>What you get</h3><ul>
      <li>Your map listing set up properly and kept alive</li>
      <li>A page for each treatment you want more of</li>
      <li>Reporting on enquiries and bookings, not impressions</li>
      <li>A call every fortnight to look at the numbers together</li>
    </ul></div>
    <div class="card reveal"><h3>What we won't do</h3><ul>
      <li>Take on another dental clinic within 7km of you</li>
      <li>Promise you page one by Friday</li>
      <li>Write content that breaks AHPRA's advertising rules</li>
    </ul></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="sticky reveal"><p class="eyebrow">Straight answers</p><h2 style="margin-top:18px">Questions dentists ask about SEO.</h2></div>
    <div class="reveal">{SEO_FAQ}</div>
  </div>
</div></section>
{author_section(R)}
{cta("Empty books give us anxiety. Genuinely.", "If your map listing isn't bringing in the patients it should, call us. Twenty minutes, no pitch, just a look at what's going on and what we'd do about it.", R=R)}
"""

add(slug="dental-seo.html",
    title="Dental SEO Australia | SEO for Dentists, Map Listing First | GYA",
    desc="Dental SEO built around the map listing, where the clicks are. Local SEO, treatment pages and AI search for 100+ clinics across Australia.",
    crumbs=[("Home", "index.html"), ("Dental marketing", "dental-marketing.html"), ("Dental SEO", "dental-seo.html")],
    nav="dental-marketing.html",
    schema=[{"@type": "Service", "name": "Dental SEO", "provider": ORG, "serviceType": "Dental SEO, local SEO for dentists, Google Business Profile optimisation", "areaServed": "AU"}, SEO_FAQ_S],
    body=dental_seo_body)

# ================= DENTAL GOOGLE ADS =================
ADS_FAQ, ADS_FAQ_S = faq([
 ("How quickly do Google Ads bring in enquiries?", "Usually within days of going live. In our first week with a new clinic, ads are running by day four."),
 ("How much should I spend on Google Ads?", "Most clinics we manage put between 3% and 8% of revenue into marketing, mostly Google Ads and SEO. We set the ads budget by treatment goal and how competitive your suburb is, then track it to booked appointments."),
 ("Should implant and check-up ads share a budget?", "No. An implant patient and a check-up patient are worth very different amounts, so each treatment gets its own campaign and its own budget."),
 ("Do I still need Google Ads if my SEO is good?", "Usually yes, at least at the start. SEO takes months and only covers the searches you rank for. Ads cover the gap and show us which treatments actually convert."),
 ("Can my ads include special offers?", "Only with clear terms. AHPRA's advertising rules don't allow offers without them, and we write every ad and landing page to those rules before it goes live."),
 ("Will you run ads for my competitor?", "Not if they're a dental practice within 7km of you."),
])

def dental_google_ads_body(R):
    crumbs = [("Home", "index.html"), ("Dental marketing", "dental-marketing.html"), ("Dental Google Ads", "dental-google-ads.html")]
    return f"""
<section class="page-hero"><div class="wrap">
  {crumbs_html(R, crumbs)}
  <p class="eyebrow">Google Ads for dentists</p>
  <h1 style="margin-top:22px">Google Ads for dentists, built per treatment and per suburb, and judged on <span class="u">booked patients</span>.</h1>
  <p class="lead">Google Ads is the quickest way to get new patients ringing, usually within days. But only if implants, Invisalign, emergency and check-ups each get their own campaign, every click lands on a page about the thing they searched for, and you can see which ads actually filled a chair. That's how we run them.</p>
  <p class="muted" style="margin-top:14px">We manage marketing for more than 100 dental clinics across Australia.</p>
  <div class="hero-actions">{CALL}<a class="btn ghost" href="#how">How we set it up</a></div>
</div></section>

<section class="section tight" id="how"><div class="wrap">
  <div class="grid g3" style="margin-bottom:clamp(40px,6vw,80px)">
    <div class="stat reveal"><strong>100+</strong><span>dental clinics we manage</span></div>
    <div class="stat reveal"><strong>Day 4</strong><span>your ads go live in week one</span></div>
    <div class="stat reveal"><strong>7km</strong><span>minimum gap between our dental clients</span></div>
  </div>
  <p class="eyebrow reveal" style="margin-bottom:18px">How we build a dental account</p>
  {steps([
   ("1. One campaign per treatment", "An implant patient and a check-up patient are worth completely different amounts, so they don't belong in the same campaign sharing a budget.",
    ["Implants, Invisalign, emergency, cosmetic and general each get their own campaign. That way the budget goes where you want the patients, and a cheap check-up search can't quietly eat the money meant for implants."]),
   ("2. Built around your suburbs", "Patients book close to home. Ads shown to people who'll never make the drive are money gone.",
    ["We target the suburbs you actually draw patients from, and shift spend toward the treatment and suburb combinations bringing in enquiries this month, not the plan someone set in January."]),
   ("3. Negative keywords from day one", "This is the quiet work that saves the most money.",
    ["Dental accounts leak budget on job seekers, students, DIY searches and treatments you don't offer. We build those negative keyword lists before the first ad runs, then keep adding to them every week the account is live."]),
   ("4. Every click lands on the right page", "Sending ad traffic to your homepage is the most expensive habit in dental advertising.",
    [f"Someone who searched for Invisalign lands on a page about Invisalign, with a clear way to book. If those pages don't exist yet, we build them. <a class=\"link\" href=\"{R}dental-websites.html\">More on dental websites</a>."]),
   ("5. Tracked to the booking, not the click", "Clicks are easy to buy. Patients are what you're paying for.",
    ["We track calls and forms from every campaign, and SmileOX picks up each enquiry the moment it comes in. So we optimise toward booked appointments, and you can see which treatments and suburbs are worth more budget."]),
   ("6. Written to AHPRA's rules", "Every ad and landing page is checked against the AHPRA advertising guidelines before it goes live.",
    ["No testimonials about clinical care, nothing that sets up unreasonable expectations, and no offers without clear terms. Getting a practice in trouble isn't a growth strategy."]),
  ])}
</div></section>

<section class="section dark"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">Ads or SEO?</p><h2 style="margin-top:18px">Straight answer: usually both, ads first.</h2></div>
    <div class="reveal">
      <p class="lead">Google Ads can produce enquiries in days. Map movement from SEO usually takes 6 to 10 weeks, and competitive terms like "dental implants" take 4 to 9 months.</p>
      <p style="margin-top:18px">So ads cover the gap while SEO builds, and they tell us which treatments actually convert before we spend months ranking for them. Ads stop the day you stop paying. The map listing keeps working. <a class="link" href="{R}dental-seo.html">How we do dental SEO</a>.</p>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">What happens to the enquiries</p><h2 style="margin-top:18px">A click you paid for deserves a fast reply.</h2></div>
    <div class="reveal">
      <p class="lead">You pay for the click whether or not anyone answers. An enquiry answered in a minute behaves completely differently to one answered the next morning.</p>
      <p style="margin-top:18px">Every enquiry from your ads goes through SmileOX, our own lead platform. It replies to new enquiries in under 60 seconds, asks the questions your team would ask, scores the lead, and texts back the calls you miss. Your team only speaks to people ready to book. <a class="link" href="{R}smileox.html">See how SmileOX works</a>.</p>
    </div>
  </div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="grid g2">
    <div class="card reveal"><h3>What you get</h3><ul>
      <li>A campaign for each treatment you want more of</li>
      <li>Negative keyword lists built on day one and kept up</li>
      <li>Call and form tracking, so you know which ads booked patients</li>
      <li>A call every fortnight to look at the numbers together</li>
    </ul></div>
    <div class="card reveal"><h3>What we won't do</h3><ul>
      <li>Run ads for another dental clinic within 7km of you</li>
      <li>Report on clicks and impressions and call it a result</li>
      <li>Spend your budget marketing ourselves</li>
      <li>Write ads that break AHPRA's advertising rules</li>
    </ul></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="sticky reveal"><p class="eyebrow">Straight answers</p><h2 style="margin-top:18px">Questions dentists ask about Google Ads.</h2></div>
    <div class="reveal">{ADS_FAQ}</div>
  </div>
</div></section>
{author_section(R)}
{cta("Empty books give us anxiety. Genuinely.", "If you're paying for Google Ads and can't say which patients came from it, call us. Twenty minutes, no pitch, just a look at your account and what we'd change.", R=R)}
"""

add(slug="dental-google-ads.html",
    title="Google Ads for Dentists | Dental PPC Agency Australia | GYA",
    desc="Google Ads for dentists, built per treatment and per suburb, with negative keywords from day one and tracking to booked patients. 100+ clinics Australia-wide.",
    crumbs=[("Home", "index.html"), ("Dental marketing", "dental-marketing.html"), ("Dental Google Ads", "dental-google-ads.html")],
    nav="dental-marketing.html",
    schema=[{"@type": "Service", "name": "Dental Google Ads", "provider": ORG, "serviceType": "Google Ads for dentists, dental PPC, dental Google Ads management", "areaServed": "AU"}, ADS_FAQ_S],
    body=dental_google_ads_body)

# ================= SMILEOX VS CRM =================
SVC_FAQ, SVC_FAQ_S = faq([
 ("What is SmileOX?", "SmileOX is a lead platform for dental practices, built and run by Generate Your Audience (GYA) in Sydney. It answers new enquiries in under 60 seconds, asks the qualifying questions, scores each lead hot, warm or cool, follows up for 14 days and texts back missed calls."),
 ("Is SmileOX a CRM?", "Not in the usual sense. A CRM stores contacts and waits for someone to work through them. SmileOX keeps track of leads too, but its main job is replying, qualifying and following up without waiting for your team."),
 ("Does SmileOX replace our practice management software?", "No. Your appointment book and patient records stay where they are. SmileOX looks after the stretch before that, from someone's first enquiry to the point where your team books them in."),
 ("We already have a CRM. Should we get rid of it?", "Not because of us. If your team uses it and enquiries get answered quickly, keep it. If it's full of leads nobody called back, the missing part is the reply, and that's the bit SmileOX does."),
 ("Can we use SmileOX without hiring GYA for marketing?", "Yes. It comes with every GYA marketing engagement, and it also runs on its own, on top of campaigns somebody else is managing."),
 ("Does a person ever get involved?", "Yes. SmileOX handles the first reply and the obvious questions, then hands over to your team when a human is needed."),
])

def smileox_vs_crm_body(R):
    crumbs = [("Home", "index.html"), ("SmileOX", "smileox.html"), ("SmileOX vs CRM", "smileox-vs-crm.html")]
    return f"""
<section class="page-hero"><div class="wrap">
  {crumbs_html(R, crumbs)}
  <p class="eyebrow">SmileOX vs CRM</p>
  <h1 style="margin-top:22px">A CRM remembers your leads. SmileOX <span class="u">answers them</span>.</h1>
  <p class="lead">SmileOX is the lead platform we built for dental practices. When someone enquires, it replies in under 60 seconds, asks the questions your front desk would ask, scores the lead and keeps following up for 14 days. A CRM gives you a tidy record of that person and leaves the replying to your team.</p>
  <p class="muted" style="margin-top:14px">Built and run by Generate Your Audience in Sydney. Our own platform, not a reseller product.</p>
  <div class="hero-actions">{CALL}<a class="btn ghost" href="#how">See the differences</a></div>
</div></section>

<section class="section tight" id="how"><div class="wrap">
  <div class="grid g3" style="margin-bottom:clamp(40px,6vw,80px)">
    <div class="stat reveal"><strong>&lt;60s</strong><span>first response to a new lead</span></div>
    <div class="stat reveal"><strong>24/7</strong><span>weekends and after hours included</span></div>
    <div class="stat reveal"><strong>14 days</strong><span>of follow-up for people not ready yet</span></div>
  </div>
  <p class="eyebrow reveal" style="margin-bottom:18px">One enquiry, two systems</p>
  <p class="lead reveal" style="margin-bottom:34px">Say someone fills in your implants form at 8pm on a Friday. Here's what each one does with it.</p>
  {steps([
   ("1. The first reply", "A typical CRM creates a contact and maybe sends your team a notification. Then it waits for Monday.",
    ["SmileOX replies to the patient while they've still got their phone in their hand."]),
   ("2. The questions", "In a CRM, what you know about a lead is whatever somebody types in.",
    ["SmileOX asks what they're after and when they'd like to come in, so your team has the answers before they pick up the phone."]),
   ("3. Who to ring first", "Most CRMs list leads by date or by a stage somebody has to drag them into.",
    ["SmileOX scores every lead hot, warm or cool. On Monday morning the implant enquiry who wants a consult this week is at the top, not buried under twelve others."]),
   ("4. The ones who aren't ready", "A CRM can remind you to follow up. Someone still has to find the time to do it.",
    ["SmileOX runs a 14-day sequence matched to the treatment they asked about. If they reply with something that needs a person, your team takes over."]),
   ("5. Missed calls", "If nobody answers and there's no voicemail, there's often nothing to put in a CRM at all.",
    ["SmileOX texts the caller back, so the call turns into a conversation instead of disappearing."]),
   ("6. What the marketing brought in", "Plenty of CRMs can report on this, as long as everyone fills in every field, every time.",
    ["SmileOX sees the lead and the booking, so you can see which channel and which treatment your booked patients came from."]),
  ])}
</div></section>

<section class="section dark"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">Which one do you need?</p><h2 style="margin-top:18px">Straight answer: look at your last ten enquiries.</h2></div>
    <div class="reveal">
      <p class="lead">Write down when each one came in and when somebody first replied. If they were all answered in a few minutes, you don't have a reply problem, and you'll get less out of SmileOX.</p>
      <p style="margin-top:18px">If some waited until the next day, or never heard back, a better place to store them won't help. That's not a dig at your front desk. They've got a patient at the counter and a phone ringing. It's a job for something that isn't also doing three other things.</p>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">Where it fits</p><h2 style="margin-top:18px">Between your marketing and your appointment book.</h2></div>
    <div class="reveal">
      <p class="lead">Your practice management software looks after patients. SmileOX looks after people who aren't patients yet.</p>
      <p style="margin-top:18px">Website forms, Google Ads calls, Meta lead forms, Instagram messages and emails all land in one place and get the same quick reply. We built it because our own campaigns were bringing in leads faster than front desks could answer them. <a class="link" href="{R}smileox.html">See the SmileOX board and how it works</a>.</p>
      <p style="margin-top:18px">If you're paying for clicks, this is the part that decides whether they were worth it. <a class="link" href="{R}dental-google-ads.html">How we run Google Ads for dentists</a>.</p>
    </div>
  </div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="grid g2">
    <div class="card reveal"><h3>A CRM on its own is fine if</h3><ul>
      <li>Someone on your team owns enquiries and has time for them</li>
      <li>Nights and weekends are already covered</li>
      <li>People who don't book straight away still get followed up</li>
      <li>Your main problem is messy records, not slow replies</li>
    </ul></div>
    <div class="card reveal"><h3>SmileOX makes sense if</h3><ul>
      <li>Enquiries arrive when nobody's at the desk</li>
      <li>You're paying for ads and can't say what happened to the leads</li>
      <li>Missed calls don't get a call back</li>
      <li>Your team wants one ranked list instead of five inboxes</li>
    </ul></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="sticky reveal"><p class="eyebrow">Straight answers</p><h2 style="margin-top:18px">Questions practices ask about SmileOX and CRMs.</h2></div>
    <div class="reveal">{SVC_FAQ}</div>
  </div>
</div></section>
{author_section(R)}
{cta("Not sure which one you need?", "Call us and tell us how enquiries get answered now. Twenty minutes, no pitch. If what you've got is working, we'll tell you to keep it.", R=R)}
"""

add(slug="smileox-vs-crm.html",
    title="SmileOX vs CRM: What's the Difference for Dentists? | GYA",
    desc="What is SmileOX, and how is it different from a CRM? A CRM stores your dental leads. SmileOX replies in under 60 seconds, scores them and follows up.",
    crumbs=[("Home", "index.html"), ("SmileOX", "smileox.html"), ("SmileOX vs CRM", "smileox-vs-crm.html")],
    nav="smileox.html",
    schema=[{"@type": "SoftwareApplication", "name": "SmileOX", "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "creator": ORG, "description": "Lead platform for dental practices, built by Generate Your Audience. Replies to new enquiries, scores them, follows up and texts back missed calls."}, SVC_FAQ_S],
    body=smileox_vs_crm_body)
