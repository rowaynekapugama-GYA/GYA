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

# ================= REVIEWS (brand check) =================
REV_FAQ, REV_FAQ_S = faq([
 ("What is Generate Your Audience?", "Generate Your Audience (GYA) is a marketing agency based in Sydney, started in 2015 by Rowayne Kapugama and Brett Dyson. We manage marketing for more than 100 dental clinics across Australia and work with around 30 other industries. That covers SEO, Google Ads, Meta ads, websites and SmileOX, our own lead platform."),
 ("Is Generate Your Audience a real business?", "Yes. Generate Your Audience Pty Ltd, ABN 68 620 590 481. Offices at 119 Willoughby Road, Crows Nest NSW 2065 and 215-217 Church Street, Parramatta NSW 2150. Phone 1300 889 840."),
 ("How do I know if GYA is any good?", "Talk to a practice owner we work with, look at the sites we've built, and ask what we report on. If an agency can't show you booked patients, that tells you more than any star rating."),
 ("Which dental practices does GYA work with?", "Clients named on our site include The Caringbah Dentists, My Dentist in Alderley, Tooth n Care in East Maitland, Horizon Dental in the Sydney CBD, New'Gen Dental Surgery in Seymour and Artarmon Dentists."),
 ("Will GYA work with my competitor?", "Not if they're a dental practice within 7km of you. We don't take on two dental clinics that close to each other."),
 ("Is SmileOX the same company as GYA?", "SmileOX is GYA's own lead platform. We built it, it isn't a reseller product. It replies to new enquiries, scores them and texts back missed calls for our clients."),
])

def reviews_body(R):
    crumbs = [("Home", "index.html"), ("Success stories", "success-stories.html"), ("Reviews", "reviews.html")]
    clients = [("The Caringbah Dentists", "Caringbah NSW", "caringbah", "Our first dental client, about seven years ago. Dr Ram's practice grew, people noticed, and the referrals started from there."),
               ("My Dentist", "Alderley QLD", "my-dentist", ""),
               ("Tooth n Care", "East Maitland NSW", "tooth-n-care", ""),
               ("Horizon Dental", "Sydney CBD", "horizon", ""),
               ("New'Gen Dental Surgery", "Seymour VIC", "newgen", ""),
               ("Artarmon Dentists", "Artarmon NSW", "artarmon", "")]
    rows = "".join(f'<li class="reveal"><strong><a class="link" href="{R}success-stories.html#{slug}">{esc(name)}</a></strong><div><p>{place}</p>{f"<p>{note}</p>" if note else ""}</div></li>' for name, place, slug, note in clients)
    return f"""
<section class="page-hero"><div class="wrap">
  {crumbs_html(R, crumbs)}
  <p class="eyebrow">Generate Your Audience reviews</p>
  <h1 style="margin-top:22px">Checking us out? Good. Don't take our word for it, <span class="u">ask a practice owner</span>.</h1>
  <p class="lead">Generate Your Audience (GYA) is a dental marketing agency in Sydney, started in 2015 by Rowayne Kapugama and Brett Dyson. We look after more than 100 dental clinics across Australia. We're not going to tell you why you should hire us. The most honest review of an agency comes from someone who pays it every month, so this page tells you who we work with and how to check us properly.</p>
  <p class="muted" style="margin-top:14px">Generate Your Audience Pty Ltd, ABN 68 620 590 481. Offices in Crows Nest and Parramatta.</p>
  <div class="hero-actions">{CALL}<a class="btn ghost" href="#check">How to check us</a></div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="grid g3" style="margin-bottom:clamp(40px,6vw,80px)">
    <div class="stat reveal"><strong>100+</strong><span>dental clinics we manage</span></div>
    <div class="stat reveal"><strong>2015</strong><span>the year we started</span></div>
    <div class="stat reveal"><strong>7km</strong><span>minimum gap between our dental clients</span></div>
  </div>
  <div class="split">
    <div class="sticky reveal"><p class="eyebrow">Who we work with</p><h2 style="margin-top:18px">Practices you can look up yourself.</h2>
      <p style="margin-top:18px">These are clients already named on our site. Look at their websites, search for them in their suburb, see where they show up. <a class="link" href="{R}success-stories.html">Read their stories</a>.</p></div>
    <div><ul class="list">{rows}</ul></div>
  </div>
</div></section>
{testimonial_slider(R)}
<section class="section" id="check"><div class="wrap">
  <p class="eyebrow reveal" style="margin-bottom:18px">How to check any dental marketing agency, us included</p>
  {steps([
   ("1. Talk to a practice owner, not the sales person", "Ask the agency for a client you can ring. A practice owner will tell you in five minutes what a proposal won't.",
    ["Ask them how fast enquiries get answered, whether they know what they're paying for, and whether they'd sign again."]),
   ("2. Look at the work", "Websites, ads and map listings are all public, so you can see them without asking anyone.",
    [f"Every site we've built is on our <a class=\"link\" href=\"{R}work.html\">work page</a>. Search for a client's main treatment in their suburb and see where they land."]),
   ("3. Ask what they report on", "Clicks and impressions are easy to make look good. Booked patients aren't.",
    ["We measure our work in booked patients, and we look at the numbers with every client on a call every fortnight. Not just a report in your inbox."]),
   ("4. Ask who you'll actually deal with", "Plenty of agencies are run by people you'll meet once.",
    [f"Rowayne sets the strategy on every account. Brett runs client success, which means the fortnightly calls actually happen. You can read about both of them on our <a class=\"link\" href=\"{R}team.html\">team page</a>."]),
   ("5. Ask if they work with your competitor", "An agency running ads for the practice down the road is bidding against you with your own money.",
    ["We won't take on two dental clinics within 7km of each other."]),
   ("6. Ask where your money goes", "Your budget should be spent on finding you patients.",
    ["We don't spend client money marketing GYA, and every ad and landing page is written to AHPRA's advertising guidelines before it goes live."]),
  ])}
</div></section>

<section class="section dark"><div class="wrap">
  <div class="split">
    <div class="reveal"><p class="eyebrow">About the quotes</p><h2 style="margin-top:18px">Any quote we publish has a real name on it.</h2></div>
    <div class="reveal">
      <p class="lead">We only publish a quote or a number when the practice owner has signed off on it. No first names only, no anonymous five stars.</p>
      <p style="margin-top:18px">They come from practice owners talking about our marketing, not patients talking about their dental care. AHPRA's rules stop practices using patient testimonials about clinical care in their advertising, and we hold our clients to that, so we hold ourselves to the same standard of proof. <a class="link" href="{R}dental-marketing.html">See what we do for dentists</a>.</p>
    </div>
  </div>
</div></section>

<section class="section tight"><div class="wrap">
  <div class="grid g2">
    <div class="card reveal"><h3>What you'll get from us</h3><ul>
      <li>A call every fortnight to look at the numbers together</li>
      <li>Reporting on enquiries and booked patients</li>
      <li>SmileOX on your enquiries, so nobody waits for a reply</li>
      <li>Ads, pages and posts written to AHPRA's rules</li>
    </ul></div>
    <div class="card reveal"><h3>What we won't do</h3><ul>
      <li>Take on another dental clinic within 7km of you</li>
      <li>Spend your budget marketing ourselves</li>
      <li>Publish a quote or a result nobody signed off on</li>
    </ul></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="split">
    <div class="sticky reveal"><p class="eyebrow">Straight answers</p><h2 style="margin-top:18px">What people ask about GYA.</h2></div>
    <div class="reveal">{REV_FAQ}</div>
  </div>
</div></section>
{author_section(R, "brett")}
{cta("Still checking us out? Good.", "Call us and ask the hard questions. Twenty minutes, no pitch, and a straight answer about whether we're the right fit for your practice.", R=R)}
"""

add(slug="reviews.html",
    title="Generate Your Audience Reviews: How to Check Us Out | GYA",
    desc="Looking up Generate Your Audience reviews? Who we are, the dental practices we work with, what we won't do, and how to check any agency before you sign.",
    crumbs=[("Home", "index.html"), ("Success stories", "success-stories.html"), ("Reviews", "reviews.html")],
    nav="work.html",
    schema=[{"@type": "WebPage", "@id": SITE + "/reviews.html", "name": "Generate Your Audience reviews", "about": {"@id": ORG_ID}}, REV_FAQ_S],
    body=reviews_body)
