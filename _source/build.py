# -*- coding: utf-8 -*-
import os, shutil, html
from content import *

OUT = "/home/claude/netsmartz-website"
EMAIL = "info@netsmartz.online"
ADDRESS = "Sector 82, IT City, Mohali, Punjab 140308"
HOURS = [("Monday", "9:00 am – 5:00 pm"), ("Tuesday", "9:00 am – 5:00 pm"), ("Wednesday", "9:00 am – 5:00 pm"),
         ("Thursday", "9:00 am – 5:00 pm"), ("Friday", "9:00 am – 5:00 pm"), ("Saturday", "Closed"), ("Sunday", "Closed")]
FORM_ACTION = f"https://formsubmit.co/{EMAIL}"
e = html.escape

CHECK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PIN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 10-14 0c0 5.8 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.6" fill="currentColor"/></svg>'
MAIL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3.5 6.5l8.5 7 8.5-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
CLOCK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
SWOOSH = '<svg class="swoosh" viewBox="0 0 600 220" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40 C 180 260, 420 230, 600 20 L600 70 C 430 250, 170 250, 0 90 Z" fill="currentColor"/></svg>'

def photo(key, alt, cls="ph", w=1200, eager=False):
    lazy = '' if eager else ' loading="lazy"'
    return f'<figure class="{cls}"><img src="{img(key, w)}" alt="{e(alt)}"{lazy} onerror="this.remove()"></figure>'

def checklist(items, cls="checks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{CHECK}<span>{e(i)}</span></li>" for i in items) + "</ul>"

# ------------------------------------------------------------------ NAV
def nav():
    cols = [SPECIALTIES[i::4] for i in range(4)]
    spec = "".join('<ul>' + "".join(f'<li><a href="{s["slug"]}.html">{e(s["name"])}</a></li>' for s in col) + '</ul>' for col in cols)
    serv = "".join(f'<li><a href="{s["slug"]}.html">{e(s["name"])}</a></li>' for s in SERVICES)
    def dd(label, inner, mega=False):
        return (f'<li class="has-dd{" mega" if mega else ""}"><button class="dd-btn" aria-expanded="false">{label}'
                f'<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button>'
                f'<div class="dd">{inner}</div></li>')
    return f'''
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap topbar-in">
  <span>{PIN}{ADDRESS}</span>
  <a href="mailto:{EMAIL}">{MAIL}{EMAIL}</a>
  <span class="tb-hours">{CLOCK}Mon–Fri, 9:00 am – 5:00 pm</span>
</div></div>
<header class="site-header"><div class="wrap nav-in">
  <a class="brand" href="index.html" aria-label="Netsmartz home"><img src="assets/img/logo.png" alt="Netsmartz" width="64" height="64"><span>Netsmartz</span></a>
  <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="menu" aria-label="Main">
    <ul class="menu-list">
      <li><a href="index.html">Home</a></li>
      {dd("Physician Billing", f'<p class="dd-head"><a href="physician-billing-services.html">Physician billing by specialty</a></p><div class="mega-cols">{spec}</div>', True)}
      {dd("Services", f'<ul>{serv}</ul>')}
      {dd("Global Delivery", '<ul><li><a href="business-analytics.html">Business Analytics</a></li><li><a href="hipaa-compliance.html">HIPAA Compliance</a></li><li><a href="states-we-cover.html">States We Cover</a></li></ul>')}
      {dd("Company", '<ul><li><a href="about.html">About Us</a></li><li><a href="careers.html">Careers</a></li><li><a href="partners.html">Partners</a></li></ul>')}
      <li><a href="contact.html">Contact</a></li>
    </ul>
    <a class="btn btn-primary nav-cta" href="contact.html">Book a consultation</a>
  </nav>
</div></header>'''

def footer():
    hours = "".join(f"<tr><th>{d[:3]}</th><td>{h}</td></tr>" for d, h in HOURS)
    serv = "".join(f'<li><a href="{s["slug"]}.html">{e(s["short"])}</a></li>' for s in SERVICES[:7])
    return f'''
<section class="trust"><div class="wrap trust-in">
  <div><h2>A partner you can trust</h2><p>Netsmartz is a medical billing company focused on accuracy and dependable results. Practices rely on us for revenue that grows steadily and predictably.</p></div>
  <form class="news" action="{FORM_ACTION}" method="POST">
    <label for="nl-email">Get billing updates in your inbox</label>
    <div class="news-row"><input id="nl-email" type="email" name="email" required placeholder="you@practice.com" autocomplete="email">
    <button class="btn btn-primary" type="submit">Sign up</button></div>
    <input type="hidden" name="_subject" value="Newsletter sign-up (Netsmartz website)"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
    <small>We send one short email a month. Unsubscribe any time.</small>
  </form>
</div></section>
<footer class="site-footer"><div class="wrap foot-grid">
  <div class="foot-brand">
    <a class="brand brand-foot" href="index.html"><img src="assets/img/logo.png" alt="" width="56" height="56"><span>Netsmartz</span></a>
    <p>Medical billing, coding and revenue cycle services for physicians, hospitals and suppliers.</p>
    <ul class="contact-lines"><li>{PIN}<span>{ADDRESS}</span></li><li>{MAIL}<a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
    <div class="social"><a href="#" aria-label="LinkedIn">LinkedIn</a><a href="#" aria-label="Facebook">Facebook</a><a href="#" aria-label="Instagram">Instagram</a><a href="#" aria-label="X">X</a><a href="#" aria-label="YouTube">YouTube</a></div>
  </div>
  <div><h3>Services</h3><ul class="foot-links">{serv}</ul></div>
  <div><h3>Company</h3><ul class="foot-links"><li><a href="about.html">About Us</a></li><li><a href="careers.html">Careers</a></li><li><a href="partners.html">Partners</a></li><li><a href="states-we-cover.html">States We Cover</a></li><li><a href="privacy-policy.html">Privacy Policy</a></li><li><a href="terms-and-conditions.html">Terms &amp; Conditions</a></li><li><a href="contact.html">Contact</a></li></ul></div>
  <div><h3>Hours</h3><table class="hours">{hours}</table></div>
</div>
<div class="wrap foot-bottom"><span>© <span id="yr">2026</span> Netsmartz. All rights reserved.</span><span><a href="privacy-policy.html">Privacy</a> · <a href="terms-and-conditions.html">Terms</a></span></div>
</footer>'''

def page(fname, title, desc, body):
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Netsmartz</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Lexend:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
{nav()}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js"></script>
</body>
</html>'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(doc)

def page_hero(title, sub, key, crumbs=None, cta=True):
    bc = ""
    if crumbs:
        bc = '<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a>' + "".join(f' <span>/</span> {c}' for c in crumbs) + '</nav>'
    btn = '<div class="hero-cta"><a class="btn btn-primary" href="contact.html">Contact us</a></div>' if cta else ""
    return f'''<section class="phero"><div class="wrap phero-in">
  <div class="phero-text">{bc}<h1>{e(title)}</h1><p class="lead">{e(sub)}</p>{btn}</div>
  {photo(key, title, "ph ph-hero", 1000, True)}
</div>{SWOOSH}</section>'''

def cta_band(title="Book a free billing consultation", text="Tell us about your practice and we'll show you where revenue is being lost and how we'd recover it."):
    return f'''<section class="cta-band"><div class="wrap cta-in">
  <div><h2>{e(title)}</h2><p>{e(text)}</p></div>
  <div class="cta-actions"><a class="btn btn-primary" href="contact.html">Get started</a><a class="btn btn-ghost-light" href="mailto:{EMAIL}">Email {EMAIL}</a></div>
</div></section>'''

def software_block(title="Software we work in every day", note="We work inside your existing EHR and practice management system. No migration needed."):
    chips = "".join(f"<li>{e(s)}</li>" for s in SOFTWARE)
    return f'''<section class="sec sec-mist"><div class="wrap">
  <div class="sec-head"><h2>{e(title)}</h2><p>{e(note)}</p></div>
  <ul class="chips">{chips}</ul>
  <p class="center"><a class="btn btn-outline" href="contact.html">Let us handle your billing</a></p>
</div></section>'''

def stats_band(stats=STATS, title="What Netsmartz clients can expect"):
    items = "".join(f'<div class="stat"><strong>{v}</strong><span>{e(l)}</span></div>' for v, l in stats)
    return f'<section class="stats"><div class="wrap"><h2>{e(title)}</h2><div class="stat-row">{items}</div></div></section>'

def faq_block(faq):
    items = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    return f'<section class="sec"><div class="wrap narrow"><h2>Frequently asked questions</h2><div class="faq">{items}</div></div></section>'

def contact_form(heading="Talk to us", interest_label="I'm interested in", options=ROLES, subject="Website enquiry", extra=""):
    opts = "".join(f"<option>{e(o)}</option>" for o in options)
    return f'''<form class="form" action="{FORM_ACTION}" method="POST" {extra}>
  <h3>{e(heading)}</h3>
  <div class="f2"><label>Full name<input name="name" required autocomplete="name"></label>
  <label>Email<input type="email" name="email" required autocomplete="email"></label></div>
  <div class="f2"><label>Phone<input type="tel" name="phone" required autocomplete="tel"></label>
  <label>{e(interest_label)}<select name="interest" required><option value="">Choose one</option>{opts}</select></label></div>
  <label>Message<textarea name="message" rows="4"></textarea></label>
  <label class="consent"><input type="checkbox" required> <span>I agree to be contacted about my enquiry and accept the <a href="privacy-policy.html">Privacy Policy</a>.</span></label>
  <input type="hidden" name="_subject" value="{e(subject)}"><input type="hidden" name="_template" value="table"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
  <button class="btn btn-primary" type="submit">Send message</button>
</form>'''

# ------------------------------------------------------------------ HOME
def home():
    serv_rows = "".join(f'''<li><a href="{s["slug"]}.html"><h3>{e(s["name"])}</h3><p>{e(s["intro"])}</p><span class="more">View service</span></a></li>'''
                        for s in [SERVICE_BY_SLUG[k] for k in ["physician-billing-services", "dme-billing-services", "hospital-billing-services", "revenue-cycle-management", "medical-billing-services"]])
    tabs = [("Technology", "Moving ahead with technology", "dashboard",
             "We use automation and claim-scrubbing tools to cut paperwork, catch errors before submission and lower your denial rate. Your team spends less time on admin and more time with patients."),
            ("Innovation", "Making room for new ideas", "tech_woman",
             "We keep testing better ways to work, from coding assistance to smarter worklists, so claims move faster and denials keep falling."),
            ("Integration", "Adapting as rules change", "meeting",
             "Regular gap analyses and compliance reviews keep your billing aligned with the latest payer guidelines and regulations, so changes don't catch you out.")]
    tab_btns = "".join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{t[0]}</button>' for i, t in enumerate(tabs))
    tab_panels = "".join(f'''<div role="tabpanel" id="p{i}" aria-labelledby="t{i}" class="tabpanel"{"" if i==0 else " hidden"}>
      <div class="tp-text"><h3>{e(t[1])}</h3><p>{e(t[3])}</p><a class="btn btn-primary" href="contact.html">Request an appointment</a></div>
      {photo(t[2], t[1], "ph ph-tab", 900)}</div>''' for i, t in enumerate(tabs))
    big_stats = STATS + [("1,500+", "people on our delivery team"), ("4", "delivery locations")]
    body = f'''
<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <h1>Medical billing your practice can count on</h1>
    <p class="lead">We help physicians collect everything they've earned and run a leaner front office, with certified coders, clean claims and steady follow-up.</p>
    <div class="hero-cta"><a class="btn btn-primary" href="contact.html">Get in touch</a><a class="btn btn-outline" href="contact.html#form">Schedule a demo</a></div>
  </div>
  <div class="hero-art">{photo("doctor_screen", "Physician reviewing patient data on screen", "ph ph-big", 1100, True)}</div>
</div>{SWOOSH}</section>

<section class="pillars"><div class="wrap pillar-row">
  <div class="pillar"><h2>Book online</h2><p>Request a consultation in a few quick steps and pick a time that suits you.</p><a href="contact.html">Make an appointment</a></div>
  <div class="pillar"><h2>Dependable turnaround</h2><p>Claims go out fast, and our team answers questions promptly throughout the working week.</p><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div class="pillar"><h2>Specialty-trained team</h2><p>Billers and coders who know the rules of your specialty, not just billing in general.</p><a href="physician-billing-services.html">See specialties</a></div>
</div></section>

<section class="sec"><div class="wrap split">
  {photo("team", "Netsmartz revenue cycle team at work", "ph ph-curve", 1000)}
  <div><h2>Raising the standard in revenue cycle management</h2>
  <p>Netsmartz manages billing, coding and collections for practices across the United States. We combine specialist knowledge with practical technology to reduce administrative load, improve cash flow and keep every claim compliant.</p>
  <p>Our goal is simple: give providers a billing partner they never have to worry about, so they can focus on care.</p>
  <a class="btn btn-outline" href="about.html">Read more about us</a></div>
</div></section>

{stats_band(big_stats)}

<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>How we keep your billing ahead</h2></div>
  <div class="tabs"><div role="tablist" aria-label="Our approach" class="tablist">{tab_btns}</div>{tab_panels}</div>
</div></section>

<section class="sec sec-mist"><div class="wrap">
  <div class="sec-head row"><h2>Our services</h2><a class="link-strong" href="services.html">See all services</a></div>
  <ul class="svc-list">{serv_rows}</ul>
</div></section>

<section class="sec"><div class="wrap split">
  <div><h2>Security and compliance, built in</h2>
  <p>Patient data is protected at every step. Our processes follow HIPAA safeguards, and access to your systems is limited to the people working on your account.</p>
  {checklist(["HIPAA-aligned workflows and staff training", "Encrypted data exchange", "Role-based access and audit trails", "Regular internal quality and security audits"])}
  <a class="btn btn-outline" href="hipaa-compliance.html">How we protect data</a></div>
  {photo("lock", "Data security", "ph ph-curve-r", 1000)}
</div></section>

{software_block()}
{cta_band()}'''
    page("index.html", "Medical Billing Company You Can Trust", "Netsmartz provides medical billing, coding and revenue cycle management services for physicians, hospitals and DME suppliers.", body)

# ------------------------------------------------------------------ SERVICE PAGES
def service_page(s):
    ov = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in s["overview"])
    steps = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in s["steps"])
    why = "".join(f"<p>{e(p)}</p>" for p in s["why"])
    extra = ""
    if s["slug"] == "physician-billing-services":
        grid = "".join(f'<li><a href="{x["slug"]}.html">{e(x["name"])}</a></li>' for x in SPECIALTIES)
        extra = f'<section class="sec sec-mist" id="specialties"><div class="wrap"><div class="sec-head"><h2>Specialties we bill for</h2><p>Choose your specialty to see how we handle its billing rules.</p></div><ul class="spec-grid">{grid}</ul></div></section>'
    if s["slug"] == "dme-billing-services":
        extra = f'<section class="sec sec-mist"><div class="wrap split"><div><h2>Need CPAP billing?</h2><p>Our CPAP service adds compliance tracking to standard DME billing so rentals don\'t stall.</p><a class="btn btn-outline" href="cpap-billing.html">View CPAP billing</a></div></div></section>'
    body = f'''
{page_hero(s["title"], s["intro"], s["photo"], [f'<a href="services.html">Services</a>', e(s["short"])])}
<section class="sec sec-tight"><div class="wrap">{checklist(s["bullets"], "checks checks-row")}</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>{e(s["overview_title"])}</h2></div>
  <ul class="grid3 ruled">{ov}</ul>
</div></section>
{extra}
<section class="sec sec-mist"><div class="wrap split">
  {photo(s["photo2"], s["name"], "ph ph-curve", 1000)}
  <div><h2>{e(s["why_title"])}</h2>{why}<h3 class="h-sm">What you gain</h3>{checklist(s["benefits"], "checks two-col")}
  <a class="btn btn-primary" href="contact.html">Get in touch</a></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>How it works</h2><p>A clear four-step process from onboarding to ongoing improvement.</p></div>
  <ol class="steps">{steps}</ol>
</div></section>
{stats_band(STATS_ALT, "Results our clients see")}
<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>How we raise the bar</h2></div>
  <div class="grid3 features">
    <div><h3>Full compliance</h3><p>Processes aligned with HIPAA and payer rules, reviewed every quarter.</p></div>
    <div><h3>Careful claim audits</h3><p>Samples of our own work are audited each month for accuracy.</p></div>
    <div><h3>Continuous training</h3><p>Our coders and billers train on every major coding update.</p></div>
  </div>
</div></section>
{software_block()}
{faq_block(s["faq"])}
{cta_band()}'''
    page(f'{s["slug"]}.html', s["name"], s["intro"], body)

def services_hub():
    rows = "".join(f'''<li><a href="{s["slug"]}.html"><h3>{e(s["name"])}</h3><p>{e(s["intro"])}</p><span class="more">View service</span></a></li>''' for s in SERVICES)
    body = f'''{page_hero("Our services", "Billing, coding and revenue cycle support for every part of your practice, available as a full service or one piece at a time.", "meeting", ["Services"])}
<section class="sec"><div class="wrap"><ul class="svc-list">{rows}</ul></div></section>
{software_block()}{cta_band()}'''
    page("services.html", "Services", "Medical billing, revenue cycle, hospital, DME, denial and AR management services from Netsmartz.", body)

# ------------------------------------------------------------------ SPECIALTY PAGES
def specialty_page(sp):
    n = sp["name"]
    ch = "".join(f"<li>{e(c)}</li>" for c in sp["challenges"])
    body = f'''
{page_hero(f"{n} medical billing", sp["lead"], sp["photo"], ['<a href="physician-billing-services.html">Physician Billing</a>', e(n)])}
<section class="sec"><div class="wrap split">
  <div><h2>End-to-end {e(n)} billing</h2>
  <p>From the first encounter to the final payment, we manage the full billing workflow for your {e(n)} practice, including:</p>
  {checklist(sp["areas"])}
  <a class="btn btn-primary" href="contact.html">Contact us</a></div>
  {photo("stethoscope" if sp["photo"]!="stethoscope" else "paperwork", f"{n} billing", "ph ph-curve-r", 1000)}
</div></section>
<section class="sec sec-mist"><div class="wrap">
  <div class="sec-head"><h2>Why {e(n)} billing is hard to get right</h2><p>These are the issues we see most often, and the ones we fix first.</p></div>
  <ul class="problems">{ch}</ul>
  <p class="note-line">Our team handles these rules every day, so your claims go out right the first time and your staff stop chasing payments.</p>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2>How our coders work</h2><p>Accurate billing starts with good coding habits. For {e(n)} practices we follow these practices on every claim:</p>{checklist(sp["practices"])}</div>
  <div class="panel"><h3>Our specialists are</h3>{checklist(TEAM_POINTS)}<a class="btn btn-outline" href="contact.html">Get in touch</a></div>
</div></section>
{software_block()}
{stats_band(STATS_ALT, "Results our clients see")}
<section class="sec"><div class="wrap">
  <div class="sec-head"><h2>Why practices choose Netsmartz</h2></div>
  {checklist(WHY_US, "checks two-col")}
  <p class="note-line">You focus on patients. We'll make sure you're paid for the care you provide.</p>
</div></section>
{cta_band()}'''
    page(f'{sp["slug"]}.html', f"{n} Medical Billing", sp["lead"], body)

# ------------------------------------------------------------------ COMPANY
def about():
    values = [("Integrity", "We do what we say and report results honestly, good or bad."),
              ("Expertise", "Certified coders and experienced billers on every account."),
              ("Trust", "We protect your data and your reputation as if they were ours."),
              ("Experience", "Years of work across specialties, payers and systems."),
              ("Specialisation", "Teams organised by specialty, not just by volume."),
              ("Transparency", "Clear pricing and reporting you can check at any time.")]
    vals = "".join(f"<div><h3>{v}</h3><p>{e(d)}</p></div>" for v, d in values)
    sol = "".join(f'<li><a href="{s["slug"]}.html">{e(s["name"])}</a></li>' for s in SERVICES)
    body = f'''
{page_hero("Smart technology. Genuine care.", "We provide complete, technology-led billing and revenue cycle services for healthcare providers.", "consult", ["About us"], cta=False)}
<section class="sec"><div class="wrap split">
  <div><h2>Who we are</h2>
  <p>Netsmartz is a medical billing and coding company. We take administrative work off providers' plates so they can give their full attention to patients.</p>
  <p>Alongside billing, we offer documentation support that strengthens your practice's financial health, from cleaner charts to better-supported claims.</p>
  <a class="btn btn-primary" href="contact.html">Talk to us</a></div>
  {photo("professional", "Netsmartz team member", "ph ph-curve-r", 900)}
</div></section>
<section class="sec sec-mist"><div class="wrap split">
  {photo("meeting", "Leadership meeting", "ph ph-curve", 1000)}
  <div><h2>A message from our leadership</h2>
  <p>"We built Netsmartz on industry expertise, technology-driven processes and personal accountability. Every client should feel they have a billing team that is as invested in their success as they are."</p>
  <p class="sig">Leadership team, Netsmartz</p></div>
</div></section>
<section class="sec"><div class="wrap split">
  <div><h2>Our solutions</h2><ul class="link-list">{sol}</ul></div>
  <div><h2>Our approach</h2><p>We tailor billing to each client, covering claim generation, coding and charge capture. The result is lower costs, higher revenue and a healthier, more predictable cash flow.</p>
  <a class="btn btn-outline" href="contact.html">Let us handle your billing</a></div>
</div></section>
{stats_band([("99.9%", "accuracy on eligibility and prior authorization"), ("97%", "collection rate, including aged AR"), ("65%", "less time spent processing documents"), ("80%", "lower operational billing costs")], "Why partner with us")}
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Our values</h2></div><div class="grid3 features">{vals}</div></div></section>
{cta_band("Talk to the experts", "Find out what a dedicated billing partner could change for your practice.")}'''
    page("about.html", "About Us", "Learn about Netsmartz, a medical billing and revenue cycle company.", body)

def careers():
    roles = "".join(f"<li>{e(r)}</li>" for r in ROLES)
    form = contact_form("Apply now", "Role you're applying for", ROLES, "Job application (Netsmartz website)",
                        'enctype="multipart/form-data"').replace(
        '<label>Message', '<div class="f2"><label>Total experience<input name="experience" placeholder="e.g. 3 years"></label><label>Resume (PDF or JPG)<input type="file" name="attachment" accept=".pdf,.jpg,.jpeg"></label></div><label>Message')
    body = f'''
{page_hero("Join a team that celebrates you", "We grow together, learn together and make time to recharge together. If you care about doing billing well, you'll fit right in.", "team", ["Careers"], cta=False)}
<section class="sec"><div class="wrap split">
  <div><h2>Why work with us</h2>
  {checklist(["Structured training and coding certification support", "Clear paths to team lead and specialist roles", "Regular team sessions to recharge and connect", "Modern office in IT City, Mohali"])}
  <h3 class="h-sm">Roles we hire for</h3><ul class="tags">{roles}</ul></div>
  <div id="apply">{form}</div>
</div></section>'''
    page("careers.html", "Careers", "Build your career in medical billing and coding with Netsmartz in Mohali.", body)

def partners():
    ps = [("Industry associations", "We work alongside home care and medical equipment associations to support providers and DME suppliers with revenue cycle services."),
          ("Patient engagement and data", "Partners for patient contact and data management help DME, home care, physician groups, hospitals and pharmacies stay connected with patients."),
          ("Coding education and credentialing", "Our coders hold credentials from recognised coding bodies, and we invest in their continuing education.")]
    cards = "".join(f'<div class="partner"><div class="pmark">Partner logo</div><h3>{t}</h3><p>{e(d)}</p></div>' for t, d in ps)
    body = f'''
{page_hero("Partners", "Committed to excellence in healthcare. We work with a carefully chosen network of partners for their expertise and the way they fit with our services.", "meeting", ["Partners"], cta=False)}
<section class="sec"><div class="wrap"><div class="grid3">{cards}</div></div></section>
<section class="sec sec-mist"><div class="wrap split">
  <div><h2>Become a partner</h2><p>If your organisation serves healthcare providers and you'd like to work together, tell us a little about what you do and we'll call you back.</p></div>
  {contact_form("We'll call you", "Partnership type", ["Technology", "Association", "Referral", "Other"], "Partnership enquiry (Netsmartz website)")}
</div></section>'''
    page("partners.html", "Partners", "Netsmartz partners with healthcare organisations to deliver better revenue cycle outcomes.", body)

def contact():
    hours = "".join(f"<tr><th>{d}</th><td>{h}</td></tr>" for d, h in HOURS)
    body = f'''
{page_hero("Contact us", "Email us or fill in the form. Ask about our newsletter, book a meeting or request a free consultation.", "portrait_doc", ["Contact"], cta=False)}
<section class="sec" id="form"><div class="wrap split split-top">
  {contact_form("Send us a message", "I'm interested in", ROLES, "Contact enquiry (Netsmartz website)")}
  <div class="contact-side">
    <div class="info"><h3>{MAIL} Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div class="info"><h3>{PIN} Office</h3><p>Netsmartz<br>{ADDRESS}<br>India</p></div>
    <div class="info"><h3>{CLOCK} Hours</h3><table class="hours hours-dark">{hours}</table></div>
  </div>
</div></section>
<section class="map"><iframe title="Map to the Netsmartz office" src="https://www.google.com/maps?q=Sector+82+IT+City+Mohali+Punjab+140308&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></section>'''
    page("contact.html", "Contact Us", "Contact Netsmartz in Mohali. Email info@netsmartz.online or send us a message.", body)

# ------------------------------------------------------------------ GLOBAL DELIVERY
def analytics():
    body = f'''
{page_hero("Business analytics", "Industry insight, practical tools and skilled people, working together to improve your revenue.", "dashboard", ["Global Delivery", "Business Analytics"])}
<section class="sec"><div class="wrap split">
  <div><h2>Data you can act on</h2><p>Analytics turns your billing data into clear statistical insight. Our research team runs gap analyses to find problems and trends early, and our reporting system lets you build the reports your practice needs.</p>
  {checklist(["Custom dashboards and reports", "Denial and payer trend analysis", "Provider productivity tracking", "Benchmarking against specialty norms"])}</div>
  {photo("laptop_charts", "Analytics dashboard", "ph ph-curve-r", 1000)}
</div></section>
<section class="sec sec-mist"><div class="wrap"><div class="grid3 features">
  <div><h3>Transformation</h3><p>Real change drives revenue. We pair process management with measurable, auditable metrics that show where the gaps are and how growth will happen.</p></div>
  <div><h3>Operations</h3><p>Lean Six Sigma is our main improvement method. It helps us lower costs, shorten cycle times and reduce defects across the billing process.</p></div>
  <div><h3>Delivery</h3><p>We deliver measurable business value with dependable, cost-effective solutions that fit the way your practice works.</p></div>
</div></div></section>
{faq_block([("What data do you need?", "Read access to your practice management system or regular exports. We handle the rest."),
            ("Can we get custom reports?", "Yes. You can request any report, and frequently used ones can be scheduled automatically."),
            ("How often is data refreshed?", "Most dashboards refresh daily; financial summaries are produced monthly.")])}
{cta_band()}'''
    page("business-analytics.html", "Business Analytics", "Revenue cycle analytics, reporting and Lean Six Sigma process improvement from Netsmartz.", body)

def hipaa():
    pol = [("Confidentiality policy", "Patient information is used only for the work we are engaged to do and is never shared beyond it."),
           ("Security policy", "Systems are protected with encryption, access controls, monitoring and regular reviews."),
           ("Employee policy", "Every team member signs a confidentiality agreement and completes HIPAA training. Breaches lead to disciplinary action."),
           ("Information security", "Workstations, networks and storage follow defined security standards and are checked regularly."),
           ("Privacy protection", "Non-compliance with HIPAA can lead to fines and criminal penalties. We treat privacy as a core responsibility.")]
    pols = "".join(f"<div><h3>{t}</h3><p>{e(d)}</p></div>" for t, d in pol)
    body = f'''
{page_hero("HIPAA compliance", "Security and privacy come first. Data in transit is encrypted, and we work to a zero-violation standard.", "cyber", ["Global Delivery", "HIPAA"])}
<section class="sec"><div class="wrap split">
  <div><h2>Understanding HIPAA compliance</h2>
  <p>HIPAA requires covered entities and their business associates to protect patient information with three kinds of safeguards:</p>
  <ul class="defs"><li><strong>Technical</strong> access control, encryption and audit controls on systems that hold patient data.</li>
  <li><strong>Physical</strong> controlled access to facilities and secured workstations.</li>
  <li><strong>Administrative</strong> staff training, risk assessments and documented incident handling.</li></ul></div>
  {photo("lock", "Secure data", "ph ph-curve-r", 900)}
</div></section>
<section class="sec sec-mist"><div class="wrap split">
  <div><h2>HIPAA is federal law</h2><p>It applies to anyone who can access Protected Health Information (PHI). We help the healthcare professionals we work with understand their obligations and keep up with changes.</p></div>
  <div><h2>Billing that stays compliant</h2><p>Our billing and coding teams work to HIPAA requirements, receive training on every update and are supported by a dedicated data security team.</p></div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Our policies</h2></div><div class="grid3 features">{pols}</div>
<p class="note-line">Our compliance programme is built around the seven elements of an effective compliance programme published by the HHS Office of Inspector General.</p></div></section>
{cta_band()}'''
    page("hipaa-compliance.html", "HIPAA Compliance", "How Netsmartz protects patient data and follows HIPAA requirements.", body)

def states():
    lis = "".join(f"<li>{s}</li>" for s in STATES)
    body = f'''
{page_hero("States we cover", "We provide medical billing services to practices in all 50 US states, and we know the Medicaid and payer rules that differ from state to state.", "corridor", ["States We Cover"])}
<section class="sec"><div class="wrap"><ul class="states">{lis}</ul></div></section>{cta_band()}'''
    page("states-we-cover.html", "States We Cover", "Netsmartz provides medical billing services across all 50 US states.", body)

def legal(fname, title, sections):
    secs = "".join(f"<h2>{t}</h2>" + "".join(f"<p>{e(p)}</p>" for p in ps) for t, ps in sections)
    body = f'''<section class="phero phero-plain"><div class="wrap"><nav class="crumbs"><a href="index.html">Home</a> <span>/</span> {title}</nav><h1>{title}</h1><p class="lead">Last updated: December 2026</p></div></section>
<section class="sec"><div class="wrap narrow prose">{secs}<p class="note-line">This is sample text for the website preview and should be reviewed by a legal adviser before launch.</p></div></section>'''
    page(fname, title, f"Netsmartz {title}.", body)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + "/assets/img"); os.makedirs(OUT + "/assets/css"); os.makedirs(OUT + "/assets/js")
    shutil.copy("/home/claude/site_src/style.css", OUT + "/assets/css/style.css")
    shutil.copy("/home/claude/site_src/main.js", OUT + "/assets/js/main.js")
    from PIL import Image
    im = Image.open("/mnt/user-data/uploads/9e532614-image.webp").convert("RGBA")
    im = im.crop(im.getbbox())
    # keep only the N mark for the header (the wordmark is rendered as text)
    w, h = im.size
    mark = im.crop((0, 0, w, int(h * 0.68))); mark = mark.crop(mark.getbbox())
    side = max(mark.size); sq = Image.new("RGBA", (side, side), (0, 0, 0, 0)); sq.paste(mark, ((side - mark.size[0]) // 2, (side - mark.size[1]) // 2))
    sq.resize((160, 160), Image.LANCZOS).save(OUT + "/assets/img/logo.png")
    sq.resize((64, 64), Image.LANCZOS).save(OUT + "/assets/img/favicon.png")
    im.save(OUT + "/assets/img/logo-full.png")
    home(); services_hub(); about(); careers(); partners(); contact(); analytics(); hipaa(); states()
    for s in SERVICES: service_page(s)
    for sp in SPECIALTIES: specialty_page(sp)
    legal("privacy-policy.html", "Privacy Policy", [
        ("Information we collect", ["We collect the details you share through our forms, such as your name, email, phone number and message, and basic analytics about how the site is used."]),
        ("How we use it", ["We use your information to respond to enquiries, send updates you've asked for and improve our services. We do not sell personal information."]),
        ("Text and email messages", ["If you agree to be contacted, we may send messages about appointments, billing status or your enquiry. You can opt out at any time by replying STOP or using the unsubscribe link."]),
        ("Data security", ["We use administrative, technical and physical safeguards to protect information, including encryption and access controls."]),
        ("Contact", [f"Questions about this policy can be sent to {EMAIL}."])])
    legal("terms-and-conditions.html", "Terms & Conditions", [
        ("Use of this website", ["By using this website you agree to these terms. Content is provided for general information and is not legal, financial or medical advice."]),
        ("Services", ["Specific services are provided under a separate written agreement between Netsmartz and each client."]),
        ("Intellectual property", ["Text, graphics and logos on this site belong to Netsmartz unless stated otherwise and may not be reused without permission."]),
        ("Limitation of liability", ["Netsmartz is not liable for losses arising from the use of information on this site."]),
        ("Changes", ["We may update these terms from time to time. The current version is always available on this page."])])
    page("404.html", "Page not found", "Page not found", f'<section class="sec"><div class="wrap narrow center"><h1>This page doesn\'t exist</h1><p class="lead">The link may be out of date. Head back to the homepage or contact us.</p><p><a class="btn btn-primary" href="index.html">Go to homepage</a></p></div></section>')
    open(OUT + "/.nojekyll", "w").close()
    print(len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")

if __name__ == "__main__":
    build()
