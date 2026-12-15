#!/usr/bin/env python3
"""Builds the Dry Creek Services static site. Run from repo root: python3 _build/build.py
Folders starting with _ are ignored by GitHub Pages (Jekyll), so this script is not published."""
import base64, hashlib, json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://drycreekservices.xyz"
PHONE = "(208) 985-5394"
TEL = "tel:+12089855394"
PHONE2 = "(215) 859-3267"
TEL2 = "tel:+12158593267"
GOOGLE = "https://www.google.com/search?kgmid=/g/11zbmskjv6"
FACEBOOK = "https://www.facebook.com/profile.php?id=61597583192053"
FORM = "https://formspree.io/f/mrejgagq"
MAPS = "https://www.google.com/maps?q=Dry+Creek+Services+LLC,+Eagle,+ID"
REVIEW = "https://g.page/r/CRPlzcYvb6BmEBM/review"  # Google review form; /review/ redirects here
RATING, RCOUNT = "5.0", 9
YEAR = 2026
LASTMOD = "2026-12-15"

# ---------------------------------------------------------------- icons (Lucide, ISC license)
I = {
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "vent": '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/>',
 "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
 "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
 "drops": '<path d="M7 16.3c2.2 0 4-1.83 4-4.05 0-1.16-.57-2.26-1.71-3.19S7.29 6.75 7 5.3c-.29 1.45-1.14 2.84-2.29 3.76S3 11.1 3 12.25c0 2.22 1.8 4.05 4 4.05z"/><path d="M12.56 6.6A10.97 10.97 0 0 0 14 3.02c.5 2.5 2 4.9 4 6.5s3 3.5 3 5.5a6.98 6.98 0 0 1-11.91 4.97"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
 "tag": '<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r="1"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 "star": '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
 "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
 "flame": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
 "user": '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
 "ext": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
}
def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
STAR = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + I["star"] + '</svg>'
def stars(label="5 out of 5 stars"):
    return f'<span class="stars" role="img" aria-label="{label}">' + STAR * 5 + '</span>'

def pic(name, alt, cls="", sizes="(max-width: 760px) 100vw, 560px", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="/assets/img/{name}-900.webp" srcset="/assets/img/{name}-560.webp 560w, /assets/img/{name}-900.webp 900w" '
            f'sizes="{sizes}" width="900" height="1125" alt="{html.escape(alt)}" {load} decoding="async">')

# ---------------------------------------------------------------- data
SERVICES = [
 dict(slug="dryer-vent-cleaning", name="Dryer Vent Cleaning", short="Dryer vents", icon="vent",
      tag="Fire safety & efficiency", price="Flat $100 for most homes", timing="Under an hour",
      blurb="We brush and clear the full vent line from the dryer inlet to the exterior hood, so your dryer runs cooler, faster and safer.",
      title="Dryer Vent Cleaning Eagle & Boise ID, Flat $100 | Dry Creek",
      desc="Flat $100 dryer vent cleaning in Eagle, Boise and Meridian. Full vent line cleaned in under an hour, with before and after photos. Call (208) 985-5394.",
      h1="Dryer vent cleaning for a flat <em>$100</em>",
      lede="Lint buildup inside a dryer vent is a leading cause of house fires, and a blocked vent means longer dry times and higher energy bills. We clear the entire vent line, not just the part a vacuum can reach.",
      body=["Most homes are finished in under an hour. You see the before and after for yourself, and your dryer goes back to drying a load in a single cycle.",
            "The price is a flat $100 for most single-family homes. If your vent run is unusually long, on the roof, or hard to reach, we tell you before we start, never after."],
      included=["Full vent line brush clean, inlet to exterior hood", "Lint trap and housing flush", "Exhaust duct and exterior flap inspection", "Before and after photos of the line"],
      signs_title="Signs it is time", signs=["Clothes need more than one cycle to dry", "The dryer or the laundry is hot to the touch", "A burning or musty smell while it runs", "The outside vent flap barely opens", "Lint around the exterior hood or behind the dryer", "More than a year since the last cleaning"],
      note="Service reduces fire risk by removing accessible lint buildup. It is not a fire safety inspection or code certification, and we are not responsible for pre-existing ductwork defects, inaccessible duct sections, or causes unrelated to the vent cleaned.",
      photos=[("vent-before", "Dryer vent exterior hood packed with lint before cleaning, Eagle, Idaho", "Before"),
              ("vent-after", "The same dryer vent hood after cleaning, with the duct fully clear", "After")],
      faqs=[("How much does dryer vent cleaning cost?", "Dryer vent cleaning is a flat $100 for most single-family homes. You get a firm price before we begin, and if conditions on site differ from what was described we tell you before any work starts."),
            ("How long does a dryer vent cleaning take?", "Most homes take under an hour. We brush the full vent line, flush the lint trap and housing, and inspect the exhaust duct."),
            ("How often should a dryer vent be cleaned?", "A good rule is at least once a year, and sooner if clothes take longer to dry, the dryer feels hot, or the outside flap barely opens. Large households and long vent runs fill up faster.")],
      cta="Book a vent cleaning"),
 dict(slug="landscaping", name="Landscaping & Yard Work", short="Landscaping", icon="leaf",
      tag="Yard & outdoor", price="Free quote, priced by the job", timing="One-time or recurring",
      blurb="Mowing, edging, mulch, bed maintenance, brush removal, retaining walls and seasonal cleanups, as a one-time job or on a schedule.",
      title="Landscaping & Yard Work in Eagle & Boise, ID | Dry Creek",
      desc="Landscaping, yard cleanups, mowing, mulch and small hardscape projects in Eagle, Boise and Meridian. Free quotes by the job. Call (208) 985-5394.",
      h1="Landscaping and yard work, <em>done right</em>",
      lede="From spring cleanups to regular maintenance and small hardscape projects, we handle the outdoor work you do not have time for. Book a one-time job or a recurring service.",
      body=["Idaho yards change fast with the seasons. We knock down spring overgrowth, keep the lawn sharp through summer, and clear leaves and brush before the first frost.",
            "We also build and repair small retaining walls and raised beds, like the block wall in the photos here. Every job is quoted by the job, never by the hour."],
      included=["Mowing, edging and trimming", "Mulch and bed maintenance", "Brush and overgrowth removal", "Seasonal spring and fall cleanups", "Small retaining walls and raised beds"],
      signs_title="Good to know", signs=["We bring every tool we need", "Yard debris is hauled away when we leave", "Pair it with junk removal for a full property reset"],
      note="Please tell us where underground utilities, irrigation lines or buried structures are before we begin. Call 811 before any digging work.",
      photos=[("yard-wall-1", "Block retaining wall and gravel bed being built along a fence in the Treasure Valley", "In progress"),
              ("yard-wall-2", "Finished block border with a leveled gravel bed beside a backyard fence", "Leveled")],
      faqs=[("Do you offer recurring yard maintenance?", "Yes. You can book a one-time cleanup or a recurring schedule. Either way the quote is free and priced by the job."),
            ("Do you haul away yard debris?", "Yes. Clippings, branches and brush are hauled away when we leave, so there is nothing left for you to bag.")],
      cta="Get a landscaping quote"),
 dict(slug="junk-removal", name="Junk Removal", short="Junk removal", icon="truck",
      tag="Hauling & cleanouts", price="Free quote, priced by load", timing="Same or next-day pickup",
      blurb="Single items to full truckloads. Garage, basement and estate cleanouts where we do all of the lifting and loading.",
      title="Junk Removal in Eagle & Boise, ID | Dry Creek Services",
      desc="Junk removal in Eagle, Boise and Meridian. Furniture, appliances, yard debris and construction junk. Same or next-day pickup. Call (208) 985-5394.",
      h1="Junk removal, <em>same or next day</em>",
      lede="Garage, basement or estate full of stuff you want gone? We load and haul everything, from single items to full truckloads. You point, we lift.",
      body=["Same or next-day pickup is available across the Treasure Valley, which makes it a good fit for move-outs, rental turnovers and renovation debris.",
            "Pricing is by load size, quoted before we lift anything. Tell us what is going and we will give you a flat number."],
      included=["Furniture and appliances", "Garage and basement cleanouts", "Estate and move-out cleanouts", "Yard debris and construction junk", "We do all the lifting and loading"],
      signs_title="What we cannot take", signs=["Paints, solvents and chemicals", "Fuels and batteries", "Asbestos or biohazardous waste"],
      note="No hazardous materials. The customer is responsible for identifying all items for removal before we begin.",
      photos=[],
      faqs=[("What junk can you not take?", "We cannot haul hazardous materials such as paint, chemicals, solvents, fuels, batteries or other regulated waste. Furniture, appliances, yard debris and construction junk are all fine."),
            ("How fast can you pick up?", "Same or next-day pickup is usually available across the Treasure Valley. Call or send the form and we will confirm a time.")],
      cta="Schedule a junk pickup"),
 dict(slug="power-washing", name="Power Washing", short="Power washing", icon="drops",
      tag="Exterior cleaning", price="Free quote, priced by surface", timing="Scheduled at your convenience",
      blurb="Green siding, stained driveways, grimy decks and fences cleaned back up, with a difference you can see from the street.",
      title="Power Washing in Eagle & Boise, Idaho | Dry Creek Services",
      desc="Power washing for siding, driveways, walkways, decks and fences in Eagle, Boise and Meridian. Free quotes priced by surface. Call (208) 985-5394.",
      h1="Power washing for siding, <em>driveways and decks</em>",
      lede="Green siding, black-stained driveways, grimy decks and fences. We wash them back to clean. It is fast, thorough, and makes a difference you can see from the street.",
      body=["Power washing is one of the quickest ways to lift curb appeal before listing a home, hosting an event, or simply after a long winter.",
            "We quote by surface and size. Tell us about aged, painted or delicate surfaces first and we will adjust pressure or recommend a gentler approach."],
      included=["House siding and soffits", "Driveways and walkways", "Decks and fences", "Concrete, brick and pavers"],
      signs_title="Tell us first", signs=["Old, peeling or freshly painted surfaces", "Sealed or delicate materials", "Loose mortar, boards or trim"],
      note="Please disclose aged, painted, or fragile surfaces before we start. We are not liable for damage to surfaces already compromised prior to service.",
      photos=[],
      faqs=[("What surfaces can you power wash?", "Siding, soffits, driveways, walkways, decks, fences, concrete, brick and pavers. Tell us about any painted or delicate surfaces before we start."),
            ("Do I need to be home?", "Not always. We need access to an outdoor water spigot and a clear work area. Please secure pets and point out fragile surfaces ahead of time.")],
      cta="Get a power washing quote"),
]

REVIEWS = [
 ("Mason Snider", "They do great work! Would highly recommend!"),
 ("True Wrestling", "I used these guys to clean up my yard, mow my lawn and a few other handyman type things and they did a great job. Highly recommend."),
 ("Lille Boyle", "Would highly recommend junk removal services from this company!!"),
 ("Micah S. Moore", "Fast and high quality for a good price."),
 ("Liam", "Great service."),
]

FAQ_GENERAL = [
 ("Which areas do you serve?", "We are based in Eagle and serve Boise, Meridian, Star, Nampa, Caldwell and the surrounding Treasure Valley."),
 ("Are quotes really free?", "Yes. Every quote is free and every job is priced by the job, not by the hour, so the number you approve is the number you pay for the scope described."),
 ("Do I need to prepare anything before you arrive?", "No prep is needed. We bring our own equipment. Please secure pets, point out any fragile or painted surfaces before power washing, and confirm which items are going before junk removal."),
 ("What if I am not satisfied with the work?", "Contact us within 48 hours of completion and we will return to correct the issue at no additional charge. The guarantee covers the labor we performed."),
 ("What are your hours and how fast do you respond?", "We work Monday through Saturday, 7 AM to 6 PM, and respond to quote requests the same day. If you need to reschedule, we ask for 24 hours notice."),
]

# How the customer found us. The key lets a link preselect it, e.g. /contact/?from=doorhanger on a door hanger QR code.
SOURCES = [("google", "Google search or Maps"), ("nextdoor", "Nextdoor"), ("facebook", "Facebook"), ("instagram", "Instagram"),
           ("doorhanger", "Door hanger or flyer"), ("nearby", "Saw us working nearby"), ("referral", "Friend or neighbor"),
           ("agent", "Real estate agent or property manager"), ("inspector", "Home inspector"), ("repeat", "I have used you before"),
           ("other", "Other")]

TOWNS = [("Eagle", "Home base", "Ada County"), ("Boise", "", "Ada County"), ("Meridian", "", "Ada County"),
         ("Star", "", "Ada County"), ("Nampa", "", "Canyon County"), ("Caldwell", "", "Canyon County")]

NAV = [("/services/", "Services"), ("/about/", "About"), ("/service-area/", "Service area"), ("/reviews/", "Reviews"), ("/faq/", "FAQ"), ("/contact/", "Contact")]

# ---------------------------------------------------------------- schema
def business():
    return {
     "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business",
     "name": "Dry Creek Services", "legalName": "Dry Creek Services LLC", "url": SITE + "/",
     "image": SITE + "/og.jpg", "logo": SITE + "/assets/img/logo.png", "telephone": "+1-208-985-5394", "priceRange": "$$",
     "description": "Owner-operated home services in Eagle, Idaho: dryer vent cleaning, landscaping, junk removal and power washing with free quotes and flat pricing.",
     "address": {"@type": "PostalAddress", "addressLocality": "Eagle", "addressRegion": "ID", "addressCountry": "US"},
     "areaServed": [{"@type": "City", "name": t + ", Idaho"} for t, _, _ in TOWNS],
     "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "07:00", "closes": "18:00"}],
     "hasMap": MAPS, "geo": {"@type": "GeoCoordinates", "latitude": 43.6955, "longitude": -116.3541},
     "contactPoint": [{"@type": "ContactPoint", "telephone": "+1-208-985-5394", "contactType": "customer service", "areaServed": "US-ID", "availableLanguage": "English"},
                      {"@type": "ContactPoint", "telephone": "+1-215-859-3267", "contactType": "customer service", "description": "Second line", "areaServed": "US-ID"}],
     "sameAs": [GOOGLE, FACEBOOK],
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Home services", "itemListElement": [
        dict({"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{SITE}/{s['slug']}/"}}, **({"price": "100", "priceCurrency": "USD"} if s["slug"] == "dryer-vent-cleaning" else {}))
        for s in SERVICES]}}

def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (u, n) in enumerate(trail)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ---------------------------------------------------------------- logo
# The mark: foothills, sun and creek. Stroke-drawn so the homepage intro can draw it line by line.
MARK = ('<svg class="logo-mark" viewBox="0 0 48 40" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
        '<path class="m-ridge" d="M3 26 14 14l6 5 8-9 17 16"/>'
        '<path class="m-sun" d="M32.5 9a4.5 4.5 0 1 0 9 0a4.5 4.5 0 1 0-9 0"/>'
        '<path class="m-creek" d="M5 31.5q5-3.5 10 0t10 0 10 0 10 0"/>'
        '<path class="m-creek" d="M11 36.5q4.5-3 9 0t9 0 9 0"/></svg>')
def logo(cls="logo"):
    return (f'<a class="{cls}" href="/" aria-label="Dry Creek Services home">{MARK}'
            '<span class="logo-text"><span class="logo-top">Dry Creek</span><span class="logo-sub">Services</span></span></a>')

# Homepage intro: the gate decides before first paint whether the intro plays. It is inlined,
# and the CSP allows it by hash (the CSP allows no other inline script).
GATE = open(os.path.join(ROOT, "_build", "intro-gate.js"), encoding="utf-8").read()
GATE = GATE[GATE.index("*/") + 2:].strip()
GATE_HASH = "'sha256-" + base64.b64encode(hashlib.sha256(GATE.encode()).digest()).decode() + "'"

# ---------------------------------------------------------------- layout
def head(title, desc, path, schema, robots="index, follow"):
    url = SITE + path
    ld = json.dumps(schema, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    t, d = html.escape(title), html.escape(desc)
    intro = path == "/"
    is404 = path == "/404.html"
    canon = "" if is404 else f'<link rel="canonical" href="{url}">\n'
    ogurl = "" if is404 else f'<meta property="og:url" content="{url}">\n'
    gate_hash = " " + GATE_HASH if intro else ""
    intro_tags = f'<script>{GATE}</script>\n<script src="/assets/intro.js?v=3" defer></script>\n' if intro else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{canon}<meta name="robots" content="{robots}">
<meta name="theme-color" content="#071a3a">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'{gate_hash}; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src https://formspree.io; form-action https://formspree.io; frame-src https://www.google.com; base-uri 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" type="image/png" href="/favicon.png?v=2">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dry Creek Services">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
{ogurl}<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dry Creek Services, Eagle, Idaho, with a dryer vent before and after cleaning">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&amp;family=DM+Sans:opsz,wght@9..40,400..700&amp;display=swap">
<link rel="stylesheet" href="/assets/site.css?v=6">
{intro_tags}<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(active):
    links = "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if active == u else ""}>{n}</a></li>' for u, n in NAV)
    mlinks = "".join(f'<a href="{u}"{" aria-current=\"page\"" if active == u else ""}>{n}</a>' for u, n in [("/", "Home")] + NAV)
    svc = "".join(f'<a href="/{s["slug"]}/">{ic(s["icon"])}{s["name"]}</a>' for s in SERVICES)
    return f'''<header class="site-head">
  <div class="wrap nav">
    {logo()}
    <nav aria-label="Main"><ul class="nav-links">{links}</ul></nav>
    <a class="nav-phone" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a>
    <a class="btn btn-primary btn-sm nav-cta" href="/contact/">Free quote</a>
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu">{ic("menu", "ic i-open")}{ic("x", "ic i-close")}</button>
  </div>
  <div class="mobile-menu" id="mobile-menu" hidden>
    <div class="wrap">
      <nav aria-label="Mobile">{mlinks}</nav>
      <p class="mm-label">Services</p>
      <div class="mm-svc">{svc}</div>
      <a class="btn btn-primary" href="/contact/">Get a free quote</a>
      <a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call {PHONE}</a>
    </div>
  </div>
</header>
'''

def footer():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        {logo("logo logo-light")}
        <p>Owner-operated home services based in Eagle, Idaho. Flat pricing, free quotes and a 48-hour satisfaction guarantee.</p>
        <a class="foot-rating" href="{GOOGLE}" target="_blank" rel="noopener">{stars("Rated 5.0 out of 5 on Google")}<span>{RATING} on Google · {RCOUNT} reviews</span></a>
      </div>
      <div><h2>Services</h2><ul>{svc}<li><a href="/services/">Compare all services</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/service-area/">Service area</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/faq/">FAQ</a></li><li><a href="/for-agents/">For agents &amp; property managers</a></li><li><a href="/privacy/">Privacy policy</a></li><li><a href="/terms/">Terms of service</a></li></ul></div>
      <div><h2>Contact</h2><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="{TEL2}">{PHONE2}</a></li><li>Mon–Sat, 7 AM – 6 PM</li><li><a href="/contact/">Request a quote</a></li><li><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></li></ul></div>
    </div>
    <div class="foot-base"><span>© {YEAR} Dry Creek Services LLC · Eagle, Idaho</span><span>Eagle · Boise · Meridian · Star · Nampa · Caldwell</span></div>
  </div>
</footer>
<nav class="mbar" aria-label="Quick contact"><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call</a><a class="btn btn-primary" href="/contact/">Free quote</a></nav>
<script src="/assets/site.js?v=3" defer></script>
</body>
</html>
'''

def crumbs(trail):
    parts = []
    for i, (u, n) in enumerate(trail):
        parts.append(f'<span aria-current="page">{n}</span>' if i == len(trail) - 1 else f'<a href="{u}">{n}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sep" aria-hidden="true">/</span>'.join(parts) + '</nav>'

def page_head(trail, h1, lede, extra=""):
    return f'''<section class="page-head">
  <div class="wrap">
    {crumbs(trail)}
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    {extra}
  </div>
</section>
'''

def eyebrow(t): return f'<p class="eyebrow">{t}</p>'

def cta_band(title="Ready for a safer dryer and a cleaner home?", text="Tell us about the job and get a free, flat-price quote today. Most requests hear back within hours.", btn="Get my free quote", href="/contact/"):
    return f'''<section class="sec sec-tight">
  <div class="wrap">
    <div class="cta reveal">
      <div><h2>{title}</h2><p>{text}</p></div>
      <div class="cta-actions"><a class="btn btn-amber" href="{href}">{btn} {ic("arrow")}</a><a class="btn btn-outline-light" href="{TEL}">{ic("phone")} {PHONE}</a></div>
    </div>
  </div>
</section>
'''

def faq_list(faqs, first_open=True):
    out = []
    for i, (q, a) in enumerate(faqs):
        out.append(f'<details{" open" if first_open and i == 0 else ""}><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>')
    return '<div class="faq">' + "".join(out) + '</div>'

def review_cards(items):
    return '<div class="reviews">' + "".join(
        f'<figure class="review reveal">{stars()}<blockquote>“{t}”</blockquote><figcaption><b>{n}</b><span>Google review</span></figcaption></figure>' for n, t in items) + '</div>'

def service_cards():
    out = []
    for i, s in enumerate(SERVICES):
        media = ""
        if s["photos"]:
            p = s["photos"][1] if s["slug"] == "dryer-vent-cleaning" else s["photos"][1]
            media = f'<div class="card-media">{pic(p[0], p[1], sizes="(max-width: 760px) 100vw, 300px")}</div>'
        else:
            media = f'<div class="card-media card-icon">{ic(s["icon"], "ic ic-xl")}</div>'
        out.append(f'''<article class="card reveal">
  {media}
  <div class="card-body">
    <p class="card-tag">{ic(s["icon"])}{s["tag"]}</p>
    <h3><a href="/{s["slug"]}/">{s["name"]}</a></h3>
    <p>{s["blurb"]}</p>
    <p class="price">{s["price"]} · {s["timing"]}</p>
    <span class="more" aria-hidden="true">Learn more {ic("arrow")}</span>
  </div>
</article>''')
    return '<div class="cards">' + "".join(out) + '</div>'

STEPS = [("Request a quote", "Fill out the short form or call us. Tell us what you need and where. It takes about two minutes."),
         ("Get a flat price", "You get a firm number before we start. If the site differs from what was described, we tell you before touching anything."),
         ("We show up", "On time, with all of our own equipment. There is nothing you need to prep on your end."),
         ("Job done", "We clean up after ourselves and send you before and after photos of the finished work.")]
def steps(items=STEPS):
    return '<ol class="steps">' + "".join(f'<li class="step reveal"><span class="step-n">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items)) + '</ol>'

WHY = [("tag", "Flat, upfront pricing", "You get a price before we touch anything, quoted from the details you give us and priced by the job instead of by the hour."),
       ("camera", "Before & after photos", "We document every job so you can see exactly what was cleaned, hauled or trimmed and what it looked like before."),
       ("shield", "48-hour guarantee", "Not happy? Contact us within 48 hours of completion and we return to make it right at no charge."),
       ("user", "Owner-operated", "The person who quotes your job is the person accountable for how it turns out. No call centers, no subcontractors.")]
def why_grid(items=WHY):
    return '<div class="why-grid">' + "".join(f'<div class="why-item reveal"><span class="why-ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    if full.endswith("/"): full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

def page(path, title, desc, active, main, extra_schema=(), trail=None, robots="index, follow"):
    schema = [business()] + list(extra_schema)
    if trail: schema.append(crumbs_schema(trail))
    write(path, head(title, desc, path, schema, robots) + header(active) + '<main id="main">\n' + main + '</main>\n' + footer())

# ---------------------------------------------------------------- pages
def home():
    vent = SERVICES[0]
    main = f'''<section class="hero hero-solo">
  <div class="wrap">
    <div class="hero-copy">
      <p class="eyebrow">Eagle, Idaho · Owner-operated · Fully insured</p>
      <h1>Dryer vent cleaning &amp; home services in <em>Eagle, Idaho</em></h1>
      <p class="lede">Clogged dryer vents are a leading cause of house fires. Dry Creek Services clears yours in <strong>under an hour, for a flat $100</strong>. We also haul junk, handle landscaping and yard work, and power wash driveways and siding across the Treasure Valley.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="/contact/">Book a service {ic("arrow")}</a>
        <a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call {PHONE}</a>
      </div>
      <a class="hero-rating" href="/reviews/">{stars("Rated 5.0 out of 5")}<span><b>{RATING}</b> from {RCOUNT} Google reviews</span></a>
    </div>
  </div>
  <div class="wrap">
    <ul class="trust">
      <li>{ic("check")}Free quotes</li><li>{ic("check")}Flat pricing</li><li>{ic("check")}Same-day response</li><li>{ic("check")}48-hour guarantee</li>
    </ul>
  </div>
</section>

<section class="sec" id="services">
  <div class="wrap">
    <div class="sec-head">
      <div>{eyebrow("What we do")}<h2>Four home services, <em>one local crew</em></h2></div>
      <p>One call covers the jobs most Treasure Valley homeowners keep putting off. Every service comes with a firm price before we start and our own equipment on the truck.</p>
    </div>
    {service_cards()}
  </div>
</section>

<section class="sec sec-mist">
  <div class="wrap two-col">
    <div class="reveal">
      {eyebrow("Real results")}
      <h2>The same vent, <em>before and after</em></h2>
      <p>This is a real dryer vent we cleaned in the Treasure Valley. The first photo shows the exterior hood packed with lint. The second shows the same vent once the full line was brushed and cleared.</p>
      <a class="text-link" href="/dryer-vent-cleaning/">How dryer vent cleaning works {ic("arrow")}</a>
    </div>
    <div class="ba-pair reveal">
      <figure class="ba ba-before">{pic("vent-before", vent["photos"][0][1], sizes="(max-width: 760px) 50vw, 300px")}<figcaption>Before</figcaption></figure>
      <figure class="ba ba-after">{pic("vent-after", vent["photos"][1][1], sizes="(max-width: 760px) 50vw, 300px")}<figcaption>After</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec sec-navy">
  <div class="wrap band-grid">
    <div>
      {eyebrow("Why vents matter")}
      <h2>Lint is fuel. <em>A clean vent is cheap insurance.</em></h2>
      <p>Every load of laundry pushes lint past the trap and into the vent line. Over time it packs the duct, traps heat and makes your dryer work harder. Failure to clean is the leading cause of home clothes dryer fires.</p>
      <div class="facts">
        <div class="fact"><b>2,900</b><span>home dryer fires reported in the U.S. each year</span></div>
        <div class="fact"><b>$35M</b><span>in property loss from those fires annually</span></div>
        <div class="fact"><b>34%</b><span>caused by failure to clean the dryer</span></div>
      </div>
      <p class="src">Source: <a href="https://www.usfa.fema.gov/downloads/pdf/statistics/v13i7.pdf" target="_blank" rel="noopener">U.S. Fire Administration, Clothes Dryer Fires in Residential Buildings (2008–2010 data)</a></p>
      <a class="btn btn-amber" href="/dryer-vent-cleaning/">See dryer vent cleaning {ic("arrow")}</a>
    </div>
    <div class="signs">
      <h3>{ic("alert")} 6 warning signs your vent is clogged</h3>
      <ul>{"".join(f"<li>{ic('check')}{x}</li>" for x in vent["signs"])}</ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("How it works")}<h2>From first call to <em>job done</em> in four steps</h2></div>
    {steps()}
  </div>
</section>

<section class="sec sec-mist">
  <div class="wrap">
    <div class="sec-head">
      <div>{eyebrow("Reviews")}<h2>Rated <em>{RATING}</em> by local customers</h2></div>
      <p>Every review here is from our Google Business Profile. <a href="/reviews/">Read all reviews</a>.</p>
    </div>
    {review_cards(REVIEWS[:3])}
  </div>
</section>

<section class="sec">
  <div class="wrap two-col">
    <div>
      {eyebrow("Service area")}
      <h2>Based in Eagle, working across the <em>Treasure Valley</em></h2>
      <p>We travel throughout Ada and Canyon County. If your town is nearby and not listed, call and ask.</p>
      <a class="text-link" href="/service-area/">See the full service area {ic("arrow")}</a>
    </div>
    <ul class="towns">{"".join(f'<li>{ic("pin")}<b>{tlink(t)}</b><span>{h or c}</span></li>' for t, h, c in TOWNS)}</ul>
  </div>
</section>
''' + cta_band()
    page("/", "Dryer Vent Cleaning in Eagle, Idaho | Dry Creek Services",
         "Flat $100 dryer vent cleaning, plus landscaping, junk removal and power washing in Eagle, Boise and Meridian, Idaho. Free quotes. Call (208) 985-5394.",
         "/", main)

def services_index():
    rows = "".join(f'<tr><th scope="row"><a href="/{s["slug"]}/">{s["name"]}</a></th><td>{s["price"]}</td><td>{s["timing"]}</td></tr>' for s in SERVICES)
    main = page_head([("/", "Home"), ("/services/", "Services")], "Home services in Eagle, Boise &amp; <em>the Treasure Valley</em>",
        "Four services, one owner-operated crew. Pick a service to see exactly what is included, what it costs, and what we ask you to tell us before we start.") + f'''
<section class="sec sec-tight">
  <div class="wrap">
    <h2 class="sr-only">Our four services</h2>
    {service_cards()}
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("At a glance")}<h2>Compare our services <em>side by side</em></h2></div>
    <div class="table-wrap reveal"><table class="compare"><thead><tr><th scope="col">Service</th><th scope="col">Pricing</th><th scope="col">Typical timing</th></tr></thead><tbody>{rows}</tbody></table></div>
    <p class="center"><a class="text-link" href="/for-agents/">Real estate agent or property manager? See listing prep and rental turnovers {ic("arrow")}</a></p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("The process")}<h2>How every job <em>works</em></h2></div>
    {steps()}
  </div>
</section>
''' + cta_band("Not sure which service you need?", "Describe the problem and we will recommend the right fix, with a free quote and zero pressure.", "Ask for a recommendation")
    page("/services/", "Home Services in Eagle & Boise, Idaho | Dry Creek Services",
         "Dryer vent cleaning, landscaping, junk removal and power washing in Eagle, Boise and the Treasure Valley. Compare pricing, timing and what is included.",
         "/services/", main, trail=[("/", "Home"), ("/services/", "Services")])

def service_page(s):
    trail = [("/", "Home"), ("/services/", "Services"), (f"/{s['slug']}/", s["name"])]
    if s["photos"]:
        gallery = '<div class="gallery">' + "".join(f'<figure class="reveal">{pic(n, a, sizes="(max-width: 760px) 100vw, 400px")}<figcaption>{c}</figcaption></figure>' for n, a, c in s["photos"]) + '</div>'
    else:
        gallery = f'<div class="photo-pending reveal">{ic(s["icon"], "ic ic-xl")}<p>Job photos for {s["short"].lower()} are coming soon. Ask us for before and after photos of recent work.</p></div>'
    others = "".join(f'<a class="other reveal" href="/{o["slug"]}/">{ic(o["icon"])}<span><b>{o["name"]}</b><small>{o["price"]}</small></span>{ic("arrow")}</a>' for o in SERVICES if o is not s)
    extra = f'<div class="hero-cta"><a class="btn btn-primary" href="/contact/?service={s["slug"]}">{s["cta"]} {ic("arrow")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call {PHONE}</a></div><ul class="pills"><li>{ic("tag")}{s["price"]}</li><li>{ic("clock")}{s["timing"]}</li></ul>'
    main = page_head(trail, s["h1"], s["lede"], extra) + f'''
<section class="sec sec-tight">
  <div class="wrap svc-grid">
    <div class="svc-copy">
      {"".join(f"<p>{p}</p>" for p in s["body"])}
      <div class="panel reveal"><h2>{ic("check")} What is included</h2><ul>{"".join(f"<li>{ic('check')}{x}</li>" for x in s["included"])}</ul></div>
      <div class="panel panel-amber reveal"><h2>{ic("alert")} {s["signs_title"]}</h2><ul>{"".join(f"<li>{ic('check')}{x}</li>" for x in s["signs"])}</ul></div>
      <p class="fine">{s["note"]}</p>
    </div>
    <div class="svc-media">{gallery}</div>
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap faq-grid">
    <div>{eyebrow("Questions")}<h2>{s["short"]} <em>FAQ</em></h2><p>More answers on the <a href="/faq/">full FAQ page</a>.</p></div>
    {faq_list(s["faqs"])}
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("Bundle and save a trip")}<h2>Other services from <em>the same crew</em></h2></div>
    <div class="others">{others}</div>
  </div>
</section>
''' + cta_band(f"Get a free {s['short'].lower()} quote", "Tell us about the job and we will reply the same day with a flat price.", s["cta"])
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
                  "url": f"{SITE}/{s['slug']}/", "description": s["blurb"], "provider": {"@id": SITE + "/#business"},
                  "areaServed": [{"@type": "City", "name": t + ", Idaho"} for t, _, _ in TOWNS]}
    if s["slug"] == "dryer-vent-cleaning":
        svc_schema["offers"] = {"@type": "Offer", "price": "100", "priceCurrency": "USD", "description": "Flat rate for most single-family homes"}
    page(f"/{s['slug']}/", s["title"], s["desc"], "/services/", main, [svc_schema, faq_schema(s["faqs"])], trail)

def about():
    trail = [("/", "Home"), ("/about/", "About")]
    main = page_head(trail, "A local crew that <em>owns the result</em>",
        "Dry Creek Services is an owner-operated home services company based in Eagle, Idaho. We started it to do the jobs homeowners keep putting off, and to do them the way we would want them done at our own house.") + f'''
<section class="sec sec-tight">
  <div class="wrap two-col">
    <div class="prose">
      {eyebrow("Our story")}
      <h2>Small on purpose</h2>
      <p>We are not a franchise and we do not hand your job to a subcontractor. The person who quotes the work is the person accountable for how it turns out.</p>
      <p>That keeps things simple: you get a flat price before we start, we show up when we say we will, and we send before and after photos so you can see exactly what was done.</p>
      <p>We focus on four services that pair well together, so one visit can clear a dryer vent, haul away a garage full of junk, clean up the yard, or wash the driveway.</p>
    </div>
    <figure class="about-photo reveal">{pic("yard-wall-2", "Dry Creek Services crew leveling a gravel bed beside a block retaining wall", sizes="(max-width: 760px) 100vw, 480px")}<figcaption>On the job in the Treasure Valley</figcaption></figure>
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("Why Dry Creek")}<h2>The standard is <em>simple</em></h2></div>
    {why_grid()}
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("How it works")}<h2>Four steps, <em>no surprises</em></h2></div>
    {steps()}
  </div>
</section>
''' + cta_band()
    page("/about/", "About Dry Creek Services | Owner-Operated in Eagle, Idaho",
         "Meet Dry Creek Services, an owner-operated home services company in Eagle, Idaho. Flat pricing, free quotes and a 48-hour guarantee.",
         "/about/", main, trail=trail)


def tlink(t):
    return f'<a href="/{t.lower()}/">{t}</a>' if t.lower() in CITIES else t
CITIES = {
 "eagle": ("Eagle", "Home base", "Ada County", "We are based in Eagle, so Eagle jobs get the shortest drive and the most flexible scheduling."),
 "meridian": ("Meridian", "", "Ada County", "Meridian is a short drive from our Eagle base, and we book Meridian jobs most weeks."),
 "boise": ("Boise", "", "Ada County", "We travel from Eagle to Boise for single jobs and for bundled visits, with travel included in the quote."),
}
def city_page(slug):
    name, _, county, intro = CITIES[slug]
    path = f"/{slug}/"
    trail = [("/", "Home"), ("/service-area/", "Service area"), (path, name)]
    cards = service_cards()
    faqs = [(f"Do you serve {name}, Idaho?", f"Yes. {intro} Call {PHONE} or request a quote online."),
            (f"How much is dryer vent cleaning in {name}?", "Dryer vent cleaning is a flat $100 for most homes, with the full vent line cleaned in under an hour. Unusually long or hard-to-reach runs are quoted before we start."),
            (f"What other services do you offer in {name}?", "Landscaping and yard work, junk removal and power washing, all priced by the job with a free quote."),
            ("What are your hours?", "Monday to Saturday, 7 AM to 6 PM.")]
    main = page_head(trail, f"Dryer vent cleaning and home services in <em>{name}, Idaho</em>",
        f"{intro} Flat-price dryer vent cleaning, plus landscaping, junk removal and power washing. Free quotes, owner-operated and fully insured.",
        f'<div class="hero-cta"><a class="btn btn-primary" href="/contact/">Get my free quote {ic("arrow")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call {PHONE}</a></div>') + f'''
<section class="sec sec-tight">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow(f"Serving {name}")}<h2>Four services, one local <em>crew</em></h2></div>
    {cards}
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap faq-grid">
    <div>{eyebrow("Questions")}<h2>{name} <em>FAQ</em></h2><p>More answers on the <a href="/faq/">full FAQ page</a>.</p></div>
    {faq_list(faqs)}
  </div>
</section>
''' + cta_band(f"Get a free quote in {name}", "Tell us about the job and we will reply the same day with a flat price.", "Get my free quote")
    page(path, f"Dryer Vent Cleaning in {name}, ID, Flat $100 | Dry Creek Services",
         f"Flat $100 dryer vent cleaning in {name}, Idaho, plus landscaping, junk removal and power washing. Owner-operated, free quotes. Call {PHONE}.",
         "/service-area/", main, [faq_schema(faqs)], trail)

def service_area():
    trail = [("/", "Home"), ("/service-area/", "Service area")]
    main = page_head(trail, "Serving Eagle and the <em>Treasure Valley</em>",
        "We are based in Eagle and travel throughout Ada and Canyon County. If your town is nearby and not listed, call us and ask.") + f'''
<section class="sec sec-tight">
  <div class="wrap two-col">
    <div>
      <ul class="towns towns-lg">{"".join(f'<li>{ic("pin")}<b>{tlink(t)}</b><span>{h + " · " if h else ""}{c}</span></li>' for t, h, c in TOWNS)}</ul>
      <p class="fine">Also nearby: Kuna, Middleton, Garden City and surrounding communities. Travel is included in every quote.</p>
    </div>
    <div class="map reveal">
      <iframe title="Map of Dry Creek Services in Eagle, Idaho" src="https://www.google.com/maps?q=Dry+Creek+Services+LLC,+Eagle,+ID&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("Every service, every town")}<h2>What we do across the <em>valley</em></h2></div>
    {service_cards()}
  </div>
</section>
''' + cta_band()
    page("/service-area/", "Service Area: Eagle, Boise, Meridian, Nampa | Dry Creek Services",
         "Dry Creek Services serves Eagle, Boise, Meridian, Star, Nampa and Caldwell with dryer vent cleaning, landscaping, junk removal and power washing.",
         "/service-area/", main, trail=trail)

def reviews():
    trail = [("/", "Home"), ("/reviews/", "Reviews")]
    extra = f'<a class="hero-rating" href="{GOOGLE}" target="_blank" rel="noopener">{stars("Rated 5.0 out of 5")}<span><b>{RATING}</b> from {RCOUNT} Google reviews {ic("ext")}</span></a>'
    main = page_head(trail, "What customers <em>say</em>",
        "Every review on this page comes from our Google Business Profile. We do not edit them, and we do not pay for them.", extra) + f'''
<section class="sec sec-tight">
  <div class="wrap">
    {review_cards(REVIEWS)}
    <div class="center"><a class="btn btn-ghost" href="{GOOGLE}" target="_blank" rel="noopener">Read every review on Google {ic("ext")}</a></div>
  </div>
</section>
''' + cta_band("Want to be our next five-star review?", "Get a free, flat-price quote today. Most requests hear back within hours.")
    page("/reviews/", "Customer Reviews | Dry Creek Services, Eagle, Idaho",
         f"Read Google reviews for Dry Creek Services in Eagle, Idaho. Rated {RATING} from {RCOUNT} reviews for dryer vent cleaning, yard work and junk removal.",
         "/reviews/", main, trail=trail)

def faq():
    trail = [("/", "Home"), ("/faq/", "FAQ")]
    allfaqs = FAQ_GENERAL[:]
    groups = [("General", FAQ_GENERAL)] + [(s["name"], s["faqs"]) for s in SERVICES]
    for s in SERVICES: allfaqs += s["faqs"]
    sections = "".join(f'<div class="faq-group reveal"><h2>{g}</h2>{faq_list(f, first_open=(i == 0))}</div>' for i, (g, f) in enumerate(groups))
    main = page_head(trail, "Questions, <em>answered</em>",
        "Straight answers about pricing, timing and what to expect. Still not sure? Ask us directly and we will get back to you the same day.") + f'''
<section class="sec sec-tight">
  <div class="wrap narrow">{sections}</div>
</section>
''' + cta_band("Still have a question?", "Call, or send the form, and the owner will get back to you the same day.", "Ask a question")
    page("/faq/", "Frequently Asked Questions | Dry Creek Services",
         "Answers about pricing, timing, service area and what to expect from Dry Creek Services in Eagle, Idaho. Dryer vent cleaning is a flat $100 for most homes.",
         "/faq/", main, [faq_schema(allfaqs)], trail)

def contact():
    trail = [("/", "Home"), ("/contact/", "Contact")]
    opts = "".join(f'<option value="{s["name"]}" data-slug="{s["slug"]}">{s["name"]}</option>' for s in SERVICES) + '<option value="Listing prep or rental turnover" data-slug="for-agents">Listing prep or rental turnover</option><option value="Not sure, need advice">Not sure, need advice</option>'
    srcs = '<option value="">Choose one (optional)</option>' + "".join(f'<option value="{n}" data-key="{k}">{n}</option>' for k, n in SOURCES)
    main = page_head(trail, "Request a free quote from <em>Dry Creek Services</em>",
        "Tell us what you need and where. We reply <strong>the same day with a flat price</strong>, and nothing is scheduled until you approve it.") + f'''
<section class="sec sec-tight" id="quote">
  <div class="wrap contact-grid">
    <form class="form" id="quote-form" action="{FORM}" method="POST">
      <h2>Quote request <span>Takes about two minutes</span></h2>
      <div class="form-row">
        <div class="field"><label for="first_name">First name <i aria-hidden="true">*</i></label><input id="first_name" name="first_name" type="text" autocomplete="given-name" required maxlength="80"></div>
        <div class="field"><label for="last_name">Last name <i aria-hidden="true">*</i></label><input id="last_name" name="last_name" type="text" autocomplete="family-name" required maxlength="80"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="30"></div>
        <div class="field"><label for="email">Email <i aria-hidden="true">*</i></label><input id="email" name="email" type="email" autocomplete="email" required maxlength="120"></div>
      </div>
      <div class="field"><label for="service">Service needed</label><select id="service" name="service">{opts}</select></div>
      <div class="field"><label for="message">Address and job details</label><textarea id="message" name="message" maxlength="3000" placeholder="Your address and any details about the job"></textarea></div>
      <div class="field"><label for="source">How did you hear about us?</label><select id="source" name="heard_about_us">{srcs}</select></div>
      <div class="hp" aria-hidden="true"><label for="gotcha">Leave this empty</label><input id="gotcha" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
      <button class="btn btn-primary" type="submit" id="quote-submit">Send request {ic("arrow")}</button>
      <p class="form-status" id="form-status" role="status" aria-live="polite"></p>
      <p class="fine">Your information is used only to respond to your request and is never sold or shared. By submitting you agree to our <a href="/terms/">Terms of Service</a> and <a href="/privacy/">Privacy Policy</a>.</p>
    </form>
    <aside class="aside" aria-label="Contact details">
      <dl>
        <div><dt>{ic("phone")} Phone</dt><dd><a href="{TEL}">{PHONE}</a><small>Second line: <a href="{TEL2}">{PHONE2}</a></small></dd></div>
        <div><dt>{ic("clock")} Hours</dt><dd>Mon–Sat, 7 AM – 6 PM<small>Quote requests answered the same day</small></dd></div>
        <div><dt>{ic("pin")} Based in</dt><dd>Eagle, Idaho<small>Serving the Treasure Valley · <a href="/service-area/">service area</a></small></dd></div>
        <div><dt>{ic("star")} Reviews</dt><dd><a href="/reviews/">{RATING} on Google</a><small>From {RCOUNT} local customers</small></dd></div>
      </dl>
    </aside>
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("What happens next")}<h2>After you hit <em>send</em></h2></div>
    {why_grid([("check", "1. We read it today", "The owner reviews your request and replies by phone or email the same day."), ("tag", "2. You get one number", "A flat price for the work described. If anything on site changes it, you hear about it before we begin."), ("clock", "3. We book and deliver", "Pick a time Monday through Saturday. We arrive with our own gear and finish with a photo summary.")])}
  </div>
</section>
'''
    page("/contact/", "Free Quote & Contact | Dry Creek Services, Eagle, Idaho",
         "Request a free, flat-price quote from Dry Creek Services in Eagle, Idaho. Same-day response, Monday to Saturday, 7 AM to 6 PM. Call (208) 985-5394.",
         "/contact/", main, trail=trail)

AGENT_FAQS = [
 ("Can you bundle several services into one quote?", "Yes. Tell us everything the property needs and you get one flat price for the whole job before any work starts."),
 ("How fast can you get a property ready?", "Junk pickup is usually available the same or next day across the Treasure Valley. Tell us your listing, showing or move-in date when you request a quote and we will confirm what fits before you commit."),
 ("Do I need to be at the property?", "Not always. Tell us how we get access and point out anything that stays. For power washing we also need an outdoor water spigot."),
 ("Is the dryer vent cleaning an inspection?", "No. We clean the vent line and document it with before and after photos. It is not a fire safety inspection or code certification."),
 ("Which areas do you cover?", "Eagle, Boise, Meridian, Star, Nampa, Caldwell and nearby communities across Ada and Canyon County."),
]
AGENT_STEPS = [("Send the address and date", "Tell us the property, what it needs and the date that matters: listing photos, a showing, closing or move-in."),
               ("Get one flat quote", "One price for everything on the list, before we start. If the property differs from what was described, you hear about it first."),
               ("Tell us how to get in", "Meet us there or let us know how we get access, and point out anything that stays with the property."),
               ("Photos when it is done", "We send before and after photos of the finished work, ready to forward to the seller, owner or tenant.")]

def agents():
    trail = [("/", "Home"), ("/for-agents/", "For agents &amp; property managers")]
    q = "/contact/?service=for-agents"
    vent = SERVICES[0]
    extra = (f'<div class="hero-cta"><a class="btn btn-primary" href="{q}">Request a property quote {ic("arrow")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call {PHONE}</a></div>'
             f'<ul class="pills"><li>{ic("tag")}One flat quote per property</li><li>{ic("clock")}Same or next-day junk pickup</li><li>{ic("camera")}Before and after photos</li></ul>')
    covers = [("truck", "Junk haul-out", "Leftover furniture, appliances, and garage or basement contents, loaded and hauled away."),
              ("leaf", "Yard reset", "Mowing, edging, overgrowth cut back, beds mulched and the debris hauled off."),
              ("drops", "Power washing", "Driveway, walkways, siding, decks and fences, for a front that photographs clean."),
              ("vent", "Dryer vent cleaning", "The full vent line cleared in under an hour, a flat $100 for most homes.")]
    cover_list = "".join(f'<li>{ic(i)}<span><b>{t}.</b> {d}</span></li>' for i, t, d in covers)
    who = why_grid([("camera", "Listing agents", "Get a home photo-ready before it goes live. We clear out leftover furniture, cut back the yard and wash the driveway and siding so the photos show the house, not the mess."),
                    ("truck", "Property managers &amp; landlords", "Turn a unit around between tenants. We haul out what the last tenant left, reset the yard and wash the exterior so it is ready to show again."),
                    ("vent", "Inspection repairs", "When an inspection report flags a lint-clogged dryer vent, we clean the full line for a flat $100 in most homes and send before and after photos for the file.")])
    main = page_head(trail, "Listing prep and rental turnovers, <em>one call</em>",
        "For real estate agents, property managers and landlords across the Treasure Valley. We haul out what was left behind, reset the yard, power wash the outside and clear the dryer vent, on one flat quote with photos you can forward to your client.", extra) + f'''
<section class="sec sec-tight">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("Who we work with")}<h2>Built around <em>your deadline</em></h2></div>
    {who}
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap two-col">
    <div class="reveal">
      {eyebrow("One visit, one number")}
      <h2>What we handle <em>at a property</em></h2>
      <div class="panel"><ul>{cover_list}</ul></div>
      <p>Book one service or all four. Every job is priced by the job, so you get one number for the property before any work starts.</p>
    </div>
    <div class="ba-pair reveal">
      <figure class="ba ba-before">{pic("vent-before", vent["photos"][0][1], sizes="(max-width: 760px) 50vw, 300px")}<figcaption>Before</figcaption></figure>
      <figure class="ba ba-after">{pic("vent-after", vent["photos"][1][1], sizes="(max-width: 760px) 50vw, 300px")}<figcaption>After</figcaption></figure>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head solo">{eyebrow("How it works")}<h2>From address to <em>ready to show</em></h2></div>
    {steps(AGENT_STEPS)}
  </div>
</section>
<section class="sec sec-mist">
  <div class="wrap faq-grid">
    <div>{eyebrow("Questions")}<h2>For agents and <em>property managers</em></h2><p>More answers on the <a href="/faq/">full FAQ page</a>.</p></div>
    {faq_list(AGENT_FAQS)}
  </div>
</section>
''' + cta_band("Have a listing or turnover coming up?", "Send the address and your date. You get one flat quote for the whole property, the same day.", "Request a property quote", q)
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": "Listing preparation and rental turnover services",
                  "serviceType": "Property preparation", "url": f"{SITE}/for-agents/",
                  "description": "Junk haul-outs, yard cleanups, power washing and dryer vent cleaning for real estate agents, property managers and landlords, on one flat quote per property.",
                  "provider": {"@id": SITE + "/#business"}, "audience": {"@type": "BusinessAudience", "name": "Real estate agents and property managers"},
                  "areaServed": [{"@type": "City", "name": t + ", Idaho"} for t, _, _ in TOWNS]}
    page("/for-agents/", "Listing Prep & Rental Turnovers in Boise, ID | Dry Creek",
         "Junk haul-outs, yard cleanups, power washing and dryer vent cleaning for real estate agents and property managers in Eagle, Boise and Meridian. One flat quote.",
         "", main, [svc_schema, faq_schema(AGENT_FAQS)], [("/", "Home"), ("/for-agents/", "For agents & property managers")])

def legal(path, name, body_file, desc):
    trail = [("/", "Home"), (path, name)]
    body = open(body_file, encoding="utf-8").read()
    main = page_head(trail, name, "Effective June 6, 2026 · Eagle, Idaho") + f'<section class="sec sec-tight"><div class="wrap narrow">{body}</div></section>\n'
    page(path, f"{name} | Dry Creek Services, Eagle, Idaho", desc, "", main, trail=trail)

def notfound():
    main = page_head([("/", "Home"), ("/404.html", "Page not found")], "This page got <em>hauled away</em>",
        "The link you followed is broken or the page has moved. Everything you need is one click from here.",
        f'<div class="hero-cta"><a class="btn btn-primary" href="/">Back to the homepage</a><a class="btn btn-ghost" href="/services/">Our services</a><a class="btn btn-ghost" href="/contact/">Get a quote</a></div>')
    page("/404.html", "Page Not Found | Dry Creek Services", "The page you were looking for could not be found.", "", main, robots="noindex, follow")

def redirect(path, to):
    write(path, f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting | Dry Creek Services</title>
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={to}">
{"" if to.startswith("http") else f'<link rel="canonical" href="{SITE}{to}">' + chr(10)}</head>
<body><p><a href="{to}">Continue</a></p></body>
</html>
''')

def sitemap():
    urls = ["/", "/services/"] + [f"/{s['slug']}/" for s in SERVICES] + ["/about/", "/service-area/"] + [f"/{c}/" for c in CITIES] + ["/reviews/", "/faq/", "/for-agents/", "/contact/", "/privacy/", "/terms/"]
    body = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')

if __name__ == "__main__":
    B = os.path.join(ROOT, "_build")
    home(); services_index()
    for s in SERVICES: service_page(s)
    about(); service_area()
    for c in CITIES: city_page(c)
    reviews(); faq(); agents(); contact()
    legal("/privacy/", "Privacy Policy", os.path.join(B, "privacy_body.html"), "How Dry Creek Services in Eagle, Idaho collects, uses and protects the contact details you share when you request a home services quote.")
    legal("/terms/", "Terms of Service", os.path.join(B, "terms_body.html"), "Terms for quotes, pricing, the satisfaction guarantee and each home service provided by Dry Creek Services in Eagle and the Treasure Valley, Idaho.")
    notfound()
    redirect("/services.html", "/services/"); redirect("/contact.html", "/contact/")
    redirect("/privacy.html", "/privacy/"); redirect("/terms.html", "/terms/")
    redirect("/review/", REVIEW)  # short link for texts, receipts and QR codes
    sitemap()
    print("built")
