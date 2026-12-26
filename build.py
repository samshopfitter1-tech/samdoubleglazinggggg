#!/usr/bin/env python3
"""Builds the static website into ./dist  —  run:  python3 build.py"""
import json, os, re, shutil, html, math, datetime
from site_config import *
from content import SERVICES, REGIONS, GALLERY, HOME_WORK, HOME_FAQS, POSTS, TOWNS
from landing import LANDINGS

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
def load_json(name, default):
    p = os.path.join(DATA, name)
    if os.path.exists(p):
        try: return json.load(open(p))
        except Exception as e: print("WARNING: could not read", name, e)
    return default
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "dist")
TODAY = datetime.date.today().isoformat()
PAGES = []  # (path, lastmod, priority) for the sitemap
esc = html.escape

# ---------------------------------------------------------------- icons
IC = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "wa": '<path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "check": '<path d="m5 12 5 5 9-10"/>',
 "pound": '<path d="M17 19H7c2-1.5 2.5-3.5 2.5-6V8a3.5 3.5 0 0 1 6.5-1.8"/><path d="M6 13h8"/>',
 "quote": '<path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7l5 5v11a2 2 0 0 1-2 2z"/><path d="M9 13h6M9 17h4"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "window": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
 "glass": '<rect x="3" y="4" width="7" height="16" rx="1"/><rect x="14" y="4" width="7" height="16" rx="1"/><path d="M5.5 8l2 -2M16.5 8l2-2"/>',
 "door": '<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17"/><path d="M3 21h18"/><circle cx="15" cy="12" r="1"/>',
 "bifold": '<path d="M3 4h18v17H3z"/><path d="m3 4 4.5 2v13L3 21M12 4v17M12 4l4.5 2v13L12 21"/>',
 "skylight": '<path d="M3 20 12 4l9 16z"/><path d="m9.5 13 5-1 1 3-5 1z"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.3-1.3a4 4 0 0 0-5-5L3 10l8-8 3 3z" transform="scale(.9) translate(1.3 1.3)"/>',
 "shop": '<path d="M3 9h18l-1.5-5h-15z"/><path d="M4 9v11h16V9"/><path d="M10 20v-6h4v6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.7-3.4 3.2-5 6-5s5.3 1.6 6 5"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14.5c2.6 0 4.4 1.5 5 4.5"/>',
 "award": '<circle cx="12" cy="9" r="5.5"/><path d="m9 13.5-1.5 7.5 4.5-2.5 4.5 2.5-1.5-7.5"/><path d="m10 9 1.4 1.4L14 7.8"/>',
 "leaf": '<path d="M20 4C9 4 4 9.5 4 16c0 1.3.2 2.6.6 4C8 12 13 9 17 8c-5 2.8-8.6 6.5-11 12 9.5 0 14-6 14-16z"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7.5 14h1M11.5 14h1M15.5 14h1M7.5 17.5h1M11.5 17.5h1"/>',
 "edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
 "cube": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
 "send": '<path d="M21 3 3 10.5l7 3 3 7z"/><path d="m10 13.5 4.5-4.5"/>',
 "chevl": '<path d="m15 6-6 6 6 6"/>',
 "chevr": '<path d="m9 6 6 6-6 6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>',
 "zoom": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2M11 8v6M8 11h6"/>',
 "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
 "alert": '<path d="M12 3 2 21h20z"/><path d="M12 10v5M12 18v.5"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21 8 9l4-6 4 6z"/>',
 "dl": '<path d="M12 4v11M7 10l5 5 5-5"/><path d="M4 19h16"/>',
}
SOC = {
 "facebook": '<path d="M14 8h3V4h-3a5 5 0 0 0-5 5v3H6v4h3v8h4v-8h3l1-4h-4V9a1 1 0 0 1 1-1z"/>',
 "instagram": '<path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm5 5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 2a3 3 0 1 1 0 6 3 3 0 0 1 0-6zm5.5-3.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/>',
 "tiktok": '<path d="M16 2c.4 3 2.3 4.8 5 5v4c-1.9 0-3.5-.6-5-1.6V16a6 6 0 1 1-6-6v4a2 2 0 1 0 2 2V2z"/>',
 "youtube": '<path fill-rule="evenodd" d="M4.5 5h15A2.5 2.5 0 0 1 22 7.5v9a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 16.5v-9A2.5 2.5 0 0 1 4.5 5zM10 8.5v7l6-3.5z"/>',
}
SOC_NAME = {"facebook": "Facebook", "instagram": "Instagram", "tiktok": "TikTok", "youtube": "YouTube"}
def ic(name, cls=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{(" class=%s" % cls) if cls else ""}>{IC[name]}</svg>'

# ---------------------------------------------------------------- helpers
def fill(s, R):
    return s.replace("{R}", R).replace("{TEL}", PHONE_TEL).replace("{PHONE}", PHONE_DISPLAY)

def img(R, name, alt, cls="", eager=False, sizes=None):
    from PIL import Image
    p = os.path.join(SRC, "images", name + ".webp")
    if not os.path.exists(p): p = os.path.join(OUT, "images", name + ".webp")
    im = Image.open(p); w, h = im.size
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    srcset = ""
    if w > 900:  # smaller copy for phones
        small = os.path.join(OUT, "images", name + "-800.webp")
        if not os.path.exists(small):
            os.makedirs(os.path.dirname(small), exist_ok=True)
            im.convert("RGB").resize((800, round(h * 800 / w)), Image.LANCZOS).save(small, quality=80, method=6)
        srcset = f' srcset="{R}images/{name}-800.webp 800w, {R}images/{name}.webp {w}w" sizes="{sizes or "(max-width: 760px) 100vw, 1200px"}"'
    return f'<img src="{R}images/{name}.webp"{srcset} alt="{esc(alt)}" width="{w}" height="{h}" {load}{(" class=%s" % cls) if cls else ""}>'

def phero_cls(name):
    from PIL import Image
    p = os.path.join(SRC, "images", name + ".webp")
    if not os.path.exists(p): return "phero-img"
    w, h = Image.open(p).size
    return "phero-img tall" if (h > w or "before-after" in name or name.startswith("card-broken") or name.startswith("card-window-hinge")) else "phero-img"

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

BIZ_ID = DOMAIN + "/#business"
def business_schema():
    same = [u for u in SOCIAL.values() if u] + [p["url"] for p in REVIEW_PLATFORMS if p["url"]]
    gmap = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "google" and p["url"]), "")
    o = {
      "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": BIZ_ID,
      "name": BRAND, "legalName": LEGAL_NAME, "url": DOMAIN + "/",
      "logo": DOMAIN + "/images/logo.png", "image": DOMAIN + "/images/og-image.jpg",
      "telephone": PHONE_TEL, "email": EMAIL, **({"hasMap": gmap} if gmap else {}),
      "address": {"@type": "PostalAddress", "streetAddress": ADDRESS["street"], "addressLocality": ADDRESS["town"],
                  "addressRegion": "London", "postalCode": ADDRESS["postcode"], "addressCountry": ADDRESS["country"]},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
         "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "07:00", "closes": "22:00"}],
      "areaServed": [{"@type": "City", "name": "London"}] + [{"@type": "Place", "name": r["name"]} for r in REGIONS]
                    + [{"@type": "AdministrativeArea", "name": n} for n in ("Essex", "Kent")]
                    + [{"@type": "City", "name": n} for n in GBP_AREAS],
      "identifier": {"@type": "PropertyValue", "propertyID": "Companies House number", "value": COMPANY_NO},
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Windows, doors and glazing services",
         "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{DOMAIN}/services/{s['slug']}/"}} for s in SERVICES]},
    }
    if same: o["sameAs"] = same
    return o

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + "/" + p} for i, (n, p) in enumerate(items)]}

def faq_schema(faqs, R=""):
    import re
    clean = lambda s: re.sub("<[^>]+>", "", fill(s, ""))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in faqs]}

def crumbs_html(R, items):
    li = "".join(f'<li><a href="{R}{p}">{esc(n)}</a></li>' for n, p in items[:-1]) + f'<li aria-current="page">{esc(items[-1][0])}</li>'
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{li}</ol></nav>'

# ---------------------------------------------------------------- page shell
NAV = [("3D Configurator", "design-your-window/"), ("Door Styles", "door-styles/"), ("Recent Work", "our-work/"), ("About Us", "about/"), ("Contact Us", "contact/")]
NAV_BUSINESS = [("Care homes", "care-home-window-repairs/"), ("Blocks of flats", "block-management-window-repairs/"), ("Landlords and letting agents", "landlords-letting-agents/"),
                ("Window restrictors", "window-restrictor-fitting/"), ("Damp reports and Awaab’s Law", "awaabs-law-letting-agents/")]
MOB_EXTRA = [("Reviews", "reviews/"), ("Areas we cover", "areas/"), ("Blog", "blog/")]

def html_attr(t): return t.replace("&", "&amp;").replace('"', "&quot;")

def wa_text(path):
    """Ready WhatsApp message for each page, so no button opens an empty chat."""
    tail = " My postcode is ____. I’ll attach a photo."
    slug = path.strip("/").split("/")[-1]
    if slug == "upvc-windows-ilford": return "Hi Sam, I’d like a quote for new uPVC windows in Ilford. Number of windows: ____." + tail
    if "cat-flap" in slug: return "Hi Sam, I’d like a cat flap fitted in glass." + tail
    if "survey-report" in slug: return "Hi Sam, a home survey report has flagged the windows or doors. The property postcode is ____. I’ll attach the page from the report and any photos."
    if "block-management" in slug: return "Hi Sam, we manage a block of flats and need a window or door repair. The block postcode is ____. I’ll attach a photo."
    if "restrictor" in slug: return "Hi Sam, I’d like window restrictors fitted. Number of windows: ____." + tail
    if "conservatory-glass" in slug: return "Hi Sam, I need a repair in my conservatory. The problem is ____." + tail
    if "leaking" in slug: return "Hi Sam, water is coming in at my window / door." + tail
    if "awaabs" in slug: return "Hi Sam, I’m a landlord or letting agent with a damp or condensation report. The property postcode is ____. I’ll attach photos of the windows."
    if "landlords" in slug: return "Hi Sam, I’m a landlord or letting agent with a repair. The property postcode is ____. I’ll attach a photo."
    if "misted" in slug or "condensation" in slug: return "Hi Sam, my double glazing is misted. Number of panes: ____." + tail
    if any(k in slug for k in ("emergency", "broken")): return "Hi Sam, I have broken glass. My postcode is ____. Can the property be locked: yes / no. I’ll attach a photo."
    if "glazier" in slug: return "Hi Sam, I need a glazier. The glass is in a window / door." + tail
    if "glass" in slug: return "Hi Sam, I need glass replaced. It is in a window / door." + tail
    if any(k in slug for k in ("window-repair", "window-hinge", "window-handle", "window-wont", "window-dropped", "draughty")): return "Hi Sam, I need a window repaired. The problem is ____." + tail
    if any(k in slug for k in ("door-lock", "door-repair", "dropped-upvc-door", "door-panel-replacement")): return "Hi Sam, I need a door repaired. The problem is ____." + tail
    if "repair" in slug: return "Hi Sam, I need a window or door repaired. The problem is ____." + tail
    if path.startswith("services/") and slug != "services" or any(k in slug for k in ("styles", "fensa", "bifold", "design-your")):
        s = next((x for x in SERVICES if x["slug"] == slug), None)
        what = {"new-windows-doors": "new windows or doors", "upvc-windows": "uPVC windows", "tilt-and-turn-windows": "tilt and turn windows", "aluminium-windows": "aluminium windows",
                "french-doors": "French doors", "patio-doors": "patio doors", "bifold-doors": "bifold doors", "aluminium-sliding-doors": "aluminium sliding doors", "conservatories": "a conservatory",
                "roof-lanterns": "a roof lantern", "flat-rooflights": "a flat rooflight", "front-doors": "a front door"}.get(slug) or ("a new door" if "styles" in slug else "new windows or doors")
        return f"Hi Sam, I’d like a quote for {what}. Rough size: ____." + tail
    return "Hi Sam, I need help with a window or door." + tail

def header(R, path):
    cur = lambda p: ' aria-current="page"' if path == p else ""
    groups = {}
    for s_ in SERVICES:
        if s_.get("menu", True): groups.setdefault(s_["group"], []).append(s_)
    dd = "".join(f'<div class="ddg"><span>{g}</span>' + "".join(f'<a href="{R}services/{x["slug"]}/">{esc(x["name"])}</a>' for x in items) + "</div>" for g, items in groups.items()) + f'<a class="ddall" href="{R}services/"><b>All services</b> {ic("arrow")}</a>'
    links = "".join(f'<a href="{R}{p}"{cur(p)}>{esc(n)}</a>' for n, p in NAV)
    biz = "".join(f'<a href="{R}{p}"{cur(p)}>{esc(n)}</a>' for n, p in NAV_BUSINESS)
    biz_cur = ' class="on"' if path in [p for _, p in NAV_BUSINESS] else ""
    mob_sub = "".join(f'<a href="{R}services/{s["slug"]}/">{esc(s["name"])}</a>' for s in SERVICES if s.get("menu", True))
    mob = "".join(f'<a href="{R}{p}">{esc(n)}</a>' for n, p in [("Home", "")] + NAV + MOB_EXTRA)
    home_cur = ' aria-current="page"' if path == "" else ""
    svc_cur = ' class="on"' if path.startswith("services/") else ""
    quote_href = "#quote" if path == "" else f"{R}contact/"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
 <div class="wrap hbar">
  <a class="brand" href="{R or './'}" aria-label="{BRAND} — home"><img class="logo" src="{R}images/logo.webp" srcset="{R}images/logo.webp 640w, {R}images/logo-large.webp 1200w" sizes="240px" alt="{BRAND} logo" width="640" height="172"></a>
  <div class="hcta"><a class="hphone" href="tel:{PHONE_TEL}">{ic("phone")}<span>{PHONE_DISPLAY}<small>{HOURS_SHORT}</small></span></a><span class="hdiv"></span><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp Us</a></div>
  <div class="hright"><a class="icon-btn call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{ic("phone")}</a><a class="icon-btn wa" href="https://wa.me/{WHATSAPP}" aria-label="WhatsApp {BRAND}">{ic("wa")}</a><button class="icon-btn menu" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobnav">{ic("menu")}</button></div>
 </div>
</header>
<div class="mstrip"><a href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><span>{ic("clock")}{HOURS_SHORT}</span></div>
<nav class="navbar" aria-label="Main">
 <div class="wrap navin">
  <a href="{R or './'}" class="home"{home_cur}>{ic("home")}Home</a>
  <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true"{svc_cur}>Our Services {ic("chev")}</button><div class="dd-menu">{dd}</div></div>
  <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true"{biz_cur}>For Business {ic("chev")}</button><div class="dd-menu dd-one">{biz}</div></div>
  {links}
  <a class="navcta" href="{quote_href}">Online Quote Form {ic("arrow")}</a>
 </div>
</nav>
<nav class="mobnav" id="mobnav" aria-label="Mobile">
 <a href="{R}services/">Our Services</a><div class="sub">{mob_sub}</div><p class="mobh">For Business</p><div class="sub">{biz}</div>{mob}
 <div class="btn-row"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div>
 <p style="margin-top:1.2rem;color:var(--mute);font-size:.9rem">{HOURS_SHORT} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</nav>'''

LOCAL_LINKS = [("New uPVC Windows Ilford", "upvc-windows-ilford/"), ("Glazier in London", "glazier-london/"), ("Double Glazing Repairs Ilford", "double-glazing-repairs-ilford/"), ("Double Glazing Repairs Romford", "double-glazing-repairs-romford/"),
               ("Double Glazing Repairs Elm Park", "double-glazing-repairs-elm-park/"), ("Misted Double Glazing Repairs Ilford", "misted-double-glazing-repairs-ilford/"), ("Broken Glass Replacement Ilford", "broken-glass-replacement-ilford/"), ("Emergency Glazier East London", "emergency-glazier-east-london/"),
               ("Cat Flap Fitter East London", "cat-flap-fitter-east-london/"), ("Sofa Won't Fit? Window Removed and Refitted", "sofa-wont-fit-through-door/"), ("Window Repairs Dagenham", "window-repairs-dagenham/"),
               ("Window Repairs Loughton", "window-repairs-loughton/"), ("Window Repairs Chigwell", "window-repairs-chigwell/")]

def footer(R):
    svc = "".join(f'<li><a href="{R}services/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in SERVICES)
    comp = "".join(f'<li><a href="{R}{p}">{n}</a></li>' for n, p in [("About us", "about/"), ("3D configurator", "design-your-window/"), ("Recent work", "our-work/"), ("Reviews", "reviews/"), ("Landlords &amp; agents", "landlords-letting-agents/"), ("Blocks of flats", "block-management-window-repairs/"), ("Care homes", "care-home-window-repairs/"), ("Window restrictors", "window-restrictor-fitting/"), ("Conservatory repairs", "conservatory-glass-door-repairs/"), ("Leaking windows &amp; doors", "leaking-window-door-repair/"), ("Survey report repairs", "survey-report-window-repairs/"), ("Glass price index", "glass-price-index/"), ("Trickle vents", "trickle-vent-fitting/"), ("Areas we cover", "areas/"), ("Blog", "blog/"), ("Get a free quote", "contact/")])
    legal = "".join(f'<a href="{R}{p}">{n}</a>' for n, p in [("Privacy policy", "privacy-policy/"), ("Cookie policy", "cookie-policy/"), ("Terms &amp; conditions", "terms/")]) + ('<a href="#" data-cookie-settings>Cookie settings</a>' if (GA_ID or GTM_ID or META_PIXEL_ID) else "")
    soc = "".join(f'<a href="{u}" rel="noopener" aria-label="{BRAND} on {SOC_NAME[k]}"><svg viewBox="0 0 24 24" aria-hidden="true">{SOC[k]}</svg></a>' for k, u in SOCIAL.items() if u)
    soc = f'<div class="social">{soc}</div>' if soc else ""
    fnav = "".join(f'<a href="{R}{p}">{n}</a>' for n, p in [("Home", ""), ("About Us", "about/"), ("Services", "services/"), ("Recent Work", "our-work/"), ("Reviews", "reviews/"), ("Contact", "contact/")])
    return f'''<footer class="site-foot">
 <div class="wrap">
  <div class="ftop"><a class="brand" href="{R or './'}" aria-label="{BRAND} — home"><img class="logo" src="{R}images/logo.webp" srcset="{R}images/logo.webp 640w, {R}images/logo-large.webp 1200w" sizes="260px" alt="{BRAND} logo" width="640" height="172" loading="lazy"></a>{soc}</div>
  <div class="fcontact">
   <a href="tel:{PHONE_TEL}">{ic("phone")}<span>Call us<b>{PHONE_DISPLAY}</b></span></a>
   <a href="https://wa.me/{WHATSAPP}">{ic("wa")}<span>WhatsApp<b>Chat with us</b></span></a>
   <a href="mailto:{EMAIL}">{ic("mail")}<span>Email<b>{EMAIL}</b></span></a>
  </div>
  <p class="fserve">{ic("pin")}Serving all of London · {ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]} · Open 7 days, 7am – 10pm</p>
  <div class="fcols">
   <div><h4>Our services</h4><ul class="two-col">{svc}<li><a href="{R}repair-prices/">Repair Prices</a></li></ul></div>
   <div><h4>Local repairs</h4><ul>{"".join(f'<li><a href="{R}{p}">{n}</a></li>' for n, p in LOCAL_LINKS)}</ul></div>
   <div><h4>Company</h4><ul>{comp}</ul></div>
   <div><h4>10-Year Frame Guarantee</h4><ul><li>Fully insured</li><li>Free, no-obligation quotes</li><li>Frames – 10 years</li><li>Glass – 10 years</li><li>Locking mechanisms – 5 years</li></ul></div>
  </div>
  <nav class="fnav" aria-label="Footer">{fnav}</nav>
  <div class="fbottom"><span>© {datetime.date.today().year} {LEGAL_NAME} ({SHORT_LEGAL}) · Registered in England &amp; Wales · Company no. {COMPANY_NO}</span><span class="flegal">{legal}</span></div>
 </div>
</footer>'''

def mbar(R):
    return f'''<div class="mbar" aria-label="Quick contact"><a class="c" href="tel:{PHONE_TEL}">{ic("phone")}Call Now</a><a class="w" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div>'''

def cookie(R):
    return f'''<div class="cookie" id="cookie" role="dialog" aria-modal="false" aria-labelledby="ck-t">
 <p id="ck-t"><b>Cookies</b> help us see how the site is used and measure our adverts. <a href="{R}cookie-policy/">Cookie policy</a></p>
 <div class="ck-prefs" hidden>
  <label><input type="checkbox" checked disabled> Necessary <small>always on</small></label>
  <label><input type="checkbox" data-ck="analytics"> Analytics <small>Google Analytics</small></label>
  <label><input type="checkbox" data-ck="marketing"> Marketing <small>Google Ads and Meta (Facebook &amp; Instagram)</small></label>
 </div>
 <div class="btn-row"><button class="btn btn-primary" data-c="all" type="button">Accept all</button><button class="btn btn-outline" data-c="none" type="button">Reject</button><button class="btn btn-link" data-c="manage" type="button">Manage</button><button class="btn btn-primary" data-c="save" type="button" hidden>Save choices</button></div>
</div>'''

def fit_title(t, n=60):
    """Google shows about 60 characters of a title: drop trailing ' | ' parts (brand last) until it fits."""
    parts = t.split(" | ")
    while len(" | ".join(parts)) > n and len(parts) > 1: parts.pop()
    return " | ".join(parts)

def page(path, title, desc, body, schema=(), noindex=False, og=None, priority="0.7", body_class="", scripts=()):
    title = fit_title(title)
    depth = path.count("/")
    R = "../" * depth
    canon = DOMAIN + "/" + path
    og_img = DOMAIN + "/images/" + (og + ".webp" if og else "og-image.jpg")
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ""
    gsc = f'<meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY and path == "" else ""
    schemas = "".join(ld(s) for s in schema)
    doc = f'''<!DOCTYPE html>
<html lang="en-GB" data-ga="{GA_ID}" data-gtm="{GTM_ID}" data-pixel="{META_PIXEL_ID}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">{robots}{gsc}
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{og_img}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#10294B">
<link rel="icon" href="{R}favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="{R}favicon.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="{R}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{R}assets/site.css?v=nav-20261226e">
{schemas}
<script>/* owner opt-out: open any page once with ?notrack=1 on a device to stop counting its visits (?notrack=0 turns counting back on) */(function(){{try{{var q=new URLSearchParams(location.search).get('notrack');if(q==='1')localStorage.setItem('sdg-notrack','1');if(q==='0')localStorage.removeItem('sdg-notrack')}}catch(e){{}}}})();window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};window.va('beforeSend',function(ev){{try{{if(localStorage.getItem('sdg-notrack'))return null}}catch(e){{}}return ev}});</script><script defer src="/_vercel/insights/script.js"></script>
</head>
<body{(' class="%s"' % body_class) if body_class else ""}>
{header(R, path)}
<main id="main">
{"<div class=\"rate-strip\"><div class=\"wrap\">" + rating_badges() + "</div></div>"}
{fill(body, R)}
</main>
{footer(R)}
{mbar(R)}
<div class="lb" id="lb" role="dialog" aria-label="Photo viewer"><button class="x" type="button" aria-label="Close">✕</button><button class="pv" type="button" aria-label="Previous">←</button><img alt=""><button class="nx" type="button" aria-label="Next">→</button><p></p></div>
{cookie(R)}
<script src="{R}assets/site.js?v=fixes-20261226c" defer></script>{"".join(f'<script src="{R}assets/{x}" defer></script>' for x in scripts)}
</body>
</html>'''
    from urllib.parse import quote as _q
    m = _re.search(r'<section class="phero">.*?</section>', doc, _re.S)
    if m and 'class="btn-row"' in m.group(0) and "btn-wa" not in m.group(0):
        top = m.group(0).replace('<div class="btn-row">', f'<div class="btn-row"><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a>', 1)
        doc = doc.replace(m.group(0), top, 1)
    doc = doc.replace(f'href="https://wa.me/{WHATSAPP}"', f'href="https://wa.me/{WHATSAPP}?text={_q(wa_text(path))}"')
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    if not noindex: PAGES.append((path, priority))

# ---------------------------------------------------------------- shared blocks
def need_for(s):
    """Quote-form job type for a service page (install / glass / repair / other)."""
    if s["slug"] == "cat-flap-in-glass": return "other"
    if s.get("glass") or s["slug"] in ("misted-glass-replacement", "double-glazed-glass-replacement", "emergency-glass-replacement", "door-glass-replacement", "toughened-safety-glass"): return "glass"
    if s.get("repair") or s["slug"] in ("window-door-repairs", "window-hinge-repair", "door-lock-repair"): return "repair"
    return "install"

def quote_form(R, title="Get your free quote", sub="Tell us about the job — photos help us price it faster.", design=False):
    if FORM_BACKEND == "netlify":
        FORM_ATTRS = f'action="{R}thank-you/" data-netlify="true" netlify-honeypot="_honey"'
        FORM_HIDDEN = ""
    else:
        FORM_ATTRS = f'action="{FORM_ACTION}"'
        FORM_HIDDEN = '<input type="hidden" name="_subject" value="New quote request — samdoubleglazingltd.co.uk"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_next" value="">'

    prods = [("uPVC Windows", "upvc-windows"), ("Tilt and Turn Windows", "tilt-and-turn-windows"), ("Aluminium Windows", "aluminium-windows"), ("French Doors", "french-doors"), ("Patio Doors", "patio-doors"),
             ("Bi-fold Doors", "bifold-doors"), ("Aluminium Sliding Doors", "aluminium-sliding-doors"), ("Front / back door", "new-windows-doors"),
             ("Conservatories", "conservatories"), ("Roof Lanterns", "roof-lanterns"), ("Flat Rooflights", "flat-rooflights"), ("Other / not sure", "")]
    opts = "".join(f'<option value="{esc(n)}" data-slug="{sl}">{esc(n)}</option>' for n, sl in prods)
    needs = [("install", "Installation or replacement", "window"), ("glass", "Misted or broken glass", "glass"), ("repair", "Window or door repair", "wrench"), ("other", "Other / not sure", "chat")]
    nd = "".join(f'<input type="radio" id="{{FID}}n-{k}" name="need" value="{esc(t)}" data-need="{k}"><label for="{{FID}}n-{k}">{ic(icn)}<span>{esc(t)}</span></label>' for k, t, icn in needs)
    wa_fb = f"https://wa.me/{WHATSAPP}"
    NEEDS = html_attr(json.dumps({s["slug"]: need_for(s) for s in SERVICES}, separators=(",", ":")))
    if design:
        # Everything the configurator knows is shown here but cannot be typed over, so the enquiry never contradicts itself.
        hid = "".join(f'<input type="hidden" name="{n}">' for n in ["design_reference", "product", "material", "width_mm", "height_mm", "layout", "colour_outside", "colour_inside", "glass", "georgian_bars", "handles", "design_details", "design_picture_status"])
        details = f'''<div class="fld full"><label for="f-email">Email <span class="opt">(optional)</span></label><span class="inp">{ic("mail")}<input id="f-email" type="email" name="email" autocomplete="email"></span><span class="msg">Please check your email address</span></div>
  <div class="fld full fdesign"><div class="fd-top"><b>Your design <span class="fd-ref"></span></b><button type="button" class="edit-design">{ic("edit")}Edit design</button></div><dl class="fd-list"></dl><img class="fd-img" alt="Picture of your design" hidden><p class="fd-pic" role="status"></p>{hid}<input type="file" name="design_picture" accept="image/png" hidden tabindex="-1"></div>'''
    else:
        details = f'''<details class="fld full more"><summary>{ic("plus")}Add more details <span class="opt">(optional — sizes, colours, handles)</span></summary>
   <div class="fgrid more-in">
    <p class="fld full mm-note">No measurements? No problem — we measure everything at the free survey.</p>
    <div class="fld full"><label for="f-email">Email <span class="opt">(optional)</span></label><span class="inp">{ic("mail")}<input id="f-email" type="email" name="email" autocomplete="email"></span><span class="msg">Please check your email address</span></div>
    <div class="fld full"><label for="f-svc">Product</label><select id="f-svc" name="product"><option value="" selected>Please choose</option>{opts}</select></div>
    <div class="fld"><label for="f-w">Width (mm, approx.)</label><input id="f-w" type="text" name="width_mm" inputmode="numeric" placeholder="e.g. 1200"></div>
    <div class="fld"><label for="f-h">Height (mm, approx.)</label><input id="f-h" type="text" name="height_mm" inputmode="numeric" placeholder="e.g. 1050"></div>
    <div class="fld"><label for="f-col">Colour</label><select id="f-col" name="colour"><option value="">Not sure yet</option>{"".join(f'<option>{c}</option>' for c in ["White", "Anthracite Grey", "Black", "Golden Oak", "Rosewood", "Other"])}</select></div>
    <div class="fld"><label for="f-hdl">Handles</label><select id="f-hdl" name="handles"><option value="">Not sure yet</option>{"".join(f'<option>{c}</option>' for c in ["White", "Chrome", "Black", "Gold"])}</select></div>
    <div class="fld full"><label for="f-design">Other specifications</label><textarea id="f-design" name="design_details" rows="2" placeholder="Style, glass, opening — or use our 3D designer"></textarea></div>
   </div>
  </details>'''
    return f'''<div class="form-card" id="quote-form">
<div class="fc-head">{ic("edit")}<h3>{title}</h3></div><p class="fc-sub">{sub}</p>
<div class="fail" role="alert" hidden><b>Your enquiry may not have been sent.</b><p>Your details are still filled in below — please try again, or send them to us on WhatsApp instead.</p><a class="btn btn-wa wa-fallback" href="{wa_fb}" rel="noopener">{ic("wa")}Send on WhatsApp instead</a></div>
<form class="qform" name="quote" {FORM_ATTRS} method="POST" enctype="multipart/form-data" data-next="{R}thank-you/" data-needs="{NEEDS}"{" data-design" if design else ""} novalidate>
 <input type="hidden" name="form-name" value="quote">
 {FORM_HIDDEN}
 <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
 <input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign"><input type="hidden" name="utm_term"><input type="hidden" name="utm_content">
 <input type="hidden" name="click_id"><input type="hidden" name="referrer"><input type="hidden" name="landing_page"><input type="hidden" name="page">
 <fieldset class="fld full need"><legend>What do you need help with?</legend><div class="needs">{nd}</div><span class="msg">Please choose one</span></fieldset>
 <div class="fgrid">
  <div class="fld"><label for="f-name">Your name</label><span class="inp">{ic("user")}<input id="f-name" type="text" name="name" autocomplete="name" required></span><span class="msg">Please enter your name</span></div>
  <div class="fld"><label for="f-phone">Phone</label><span class="inp">{ic("phone")}<input id="f-phone" type="tel" name="phone" autocomplete="tel" inputmode="tel" required></span><span class="msg">Please enter a phone number we can call</span></div>
  <div class="fld full"><label for="f-pc">Postcode</label><span class="inp">{ic("pin")}<input id="f-pc" type="text" name="postcode" autocomplete="postal-code" autocapitalize="characters" required></span><span class="msg">Please enter your postcode, e.g. IG1 2ER</span></div>
  <div class="fld full"><label for="f-msg"><span class="dlabel">Short job description</span> <span class="opt">(optional)</span></label><textarea id="f-msg" name="description" rows="3" placeholder="e.g. Misted glass in the back bedroom window / back door has dropped and won't lock"></textarea></div>
  <div class="fld full"><span style="font-weight:700;font-size:.88rem">Photos <span class="opt">(optional)</span></span>
   <div class="drop" tabindex="0" role="button" aria-label="Add photos">{ic("upload")} Add photos — <b>take or choose</b><small class="cnt">Up to 6 photos</small></div>
   <input class="pick" type="file" accept="image/*" multiple hidden>
   <div class="thumbs"></div><div class="slots">{"".join(f'<input type="file" name="photo_{i}" accept="image/*" hidden>' for i in range(1, 7))}</div></div>
  {details}
  <div class="fld full"><label class="consent"><input type="checkbox" name="consent" value="Yes" required><span>I agree to {SHORT_LEGAL} using these details to reply to my enquiry, as explained in the <a href="{R}privacy-policy/">privacy policy</a>.</span></label><span class="msg">Please tick to let us reply to you</span></div>
 </div>
 <div class="fsubmit"><button class="btn btn-send" type="submit"><span>Send Enquiry</span>{ic("arrow")}</button><small>We reply during opening hours: {HOURS_TEXT}.</small></div>
</form>
</div>'''.replace("{FID}", "")

def promise_list():
    items = [("shield", "10-Year Frame Guarantee", "Frames – 10 years · Glass – 10 years · Locking mechanisms – 5 years"),
             ("check", "Fully insured", "on every job"),
             ("quote", "Free quotations", "no obligation, no pressure")]
    return '<ul class="promise">' + "".join(f'<li><span class="pi">{ic(i)}</span><div><b>{t}</b><span>{s}</span></div></li>' for i, t, s in items) + "</ul>"

def contact_details():
    return f'''<div class="cdetails">
 <div>{ic("home")}<span><b>{SHORT_LEGAL}</b> (registered as {LEGAL_NAME}, company no. {COMPANY_NO})</span></div>
 <div>{ic("phone")}<span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> — call or WhatsApp</span></div>
 <div>{ic("mail")}<span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
 <div>{ic("pin")}<span>{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</span></div>
 <div>{ic("clock")}<span>{HOURS_TEXT}</span></div>
</div>'''

def quote_section(R, heading="Get a free, no-obligation quote", sid="quote"):
    return f'''<section class="quote-sec" id="{sid}">
 <div class="wrap quote-grid">
  <div class="qinfo rv"><p class="kicker">Free quote</p><h2>{heading}</h2>
   <p class="lead">Send the details and a few photos — we'll come back with a free, no-obligation quote.</p>
   {promise_list()}
   <div class="btn-row"><a class="btn btn-light" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div>
  <div class="rv">{quote_form(R)}</div>
 </div>
</section>'''

def stars(n):
    return '<span class="stars" aria-hidden="true">' + "★" * int(round(n)) + "</span>" if n else ""

def platform_cards(R):
    out = []
    for p in REVIEW_PLATFORMS:
        if not (p["url"] or p["widget"]): continue
        score = ""
        if p["score"]:
            cnt = f'<small>{p["count"]} {p["unit"]}</small>' if p["count"] else ""
            score = f'<div class="plat-score"><b>{esc(p["score"])}</b>{stars(p["stars"])}{cnt}</div>'
            if p["stars"]: score += f'<span class="sr">Rated {esc(p["score"])} on {p["name"]}</span>'
        widget = f'<div class="widget">{p["widget"]}</div>' if p["widget"] else ""
        blurb = "" if (score or widget) else f'<p>Read what our customers say about us on {p["name"]}.</p>'
        link = f'<a class="link" href="{p["url"]}" rel="noopener">Read all reviews on {p["name"]} {ic("arrow")}</a>' if p["url"] else ""
        out.append(f'<div class="plat rv"><div class="plat-top"><span class="plat-logo" style="background:{p["color"]}">{p["letter"]}</span><span class="plat-name">{p["name"]} reviews</span></div>{score}{widget}{blurb}{link}</div>')
    return '<div class="rev-plat">' + "".join(out) + "</div>"

GOOGLE_G = '<svg viewBox="0 0 48 48" width="30" height="30" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'

def reviews_block(R, home=False):
    """Reviews section: platform score cards, tabs, auto-sliding cards. Only real reviews and figures are shown."""
    plats = [p for p in REVIEW_PLATFORMS if p["url"] or p["widget"]]
    pcards = []
    for p in plats:
        n = sum(1 for r in FEATURED_REVIEWS if r["platform"] == p["name"])
        sc = f'<span class="sc">{esc(str(p["score"]))}</span> ' if p["score"] else ('<span class="sc"></span> ' if p.get("live_id") else "")
        st = '<span class="st">★★★★★</span>' if p["score"] else ""
        cnt = f'<small><span class="cn">{p["count"]}</span> {p["unit"]}</small>' if p["count"] else ""
        wid = ""
        link = f'<a href="{p["url"]}" target="_blank" rel="noopener">Read all on {p["name"]} →</a>' if p["url"] else ""
        logo = f'<img src="{R}assets/logo-{p["key"]}.png" alt="{p["name"]}" width="44" height="44" loading="lazy">' if p["key"] in ("mybuilder", "myjobquote") else (GOOGLE_G if p["key"] == "google" else p["letter"])
        pcards.append(f'<div class="rx-pc" data-k="{p["key"]}" style="--c:{p["color"]}"><span class="rx-lg{" img" if p["key"] in ("mybuilder", "myjobquote", "google") else ""}">{logo}</span><div><b>{p["name"]}</b><div>{sc}{st}</div>{cnt}{wid}{link}</div></div>')
    revs = FEATURED_REVIEWS
    used = [p for p in plats if p.get("live_id") or any(r["platform"] == p["name"] for r in revs)]
    gw = "".join(f'<div class="rx-widget" data-p="{p["key"]}">{p["widget"]}</div>' for p in plats if p["widget"])
    live = next((p for p in plats if p.get("live_id")), None)
    tabs = ""
    if len(used) > 1:
        tabs = '<div class="rx-tabs"><button type="button" data-f="all" aria-pressed="true">All reviews</button>' + "".join(
            f'<button type="button" data-f="{p["key"]}" aria-pressed="false">{p["name"]}</button>' for p in used) + "</div>"
    col = {p["name"]: (p["color"], p["key"]) for p in REVIEW_PLATFORMS}
    cards = ""
    for r in revs:
        c, k = col.get(r["platform"], ("#10294B", "other"))
        n = int(r.get("stars") or 5)
        title = f'<h3>{esc(r["title"])}</h3>' if r.get("title") else ""
        date = f'<small> · {esc(r["date"])}</small>' if r.get("date") else ""
        st = "★" * n + "<i>" + "★" * (5 - n) + "</i>"
        cards += (f'<figure class="rx-card" data-p="{k}" style="--c:{c}"><div class="rx-top"><span class="st" role="img" aria-label="{n} out of 5 stars">{st}</span>'
                  f'<span class="rx-badge">{esc(r["platform"])}</span></div>{title}<blockquote>“{esc(r["text"])}”</blockquote><figcaption>{esc(r["name"])}{date}</figcaption></figure>')
    slider = ""
    if cards or live:
        slider = (tabs + f'<div class="rx-slider"><button class="rx-arr prev" type="button" aria-label="Previous review">{ic("chevl")}</button>'
                  f'<div class="rx-track">{cards}</div><button class="rx-arr next" type="button" aria-label="Next review">{ic("chevr")}</button></div><div class="rx-dots"></div>')
    g = next((p for p in REVIEW_PLATFORMS if p["key"] == "google"), {})
    second = f'<a class="btn btn-line" href="{R}reviews/">See all reviews</a>' if home else f'<a class="btn btn-line" href="{R}contact/">Get a free quote</a>'
    cta = f'<div class="rx-cta"><a class="btn btn-red" href="{g.get("url", "")}" target="_blank" rel="noopener">Leave us a Google review</a>{second}</div>'
    head = '<div class="ctitle"><p class="kicker">Customer feedback</p><h2>What our customers say</h2><p>Real reviews from Google, MyBuilder and MyJobQuote</p></div>' if home else ""
    cls = "sec rx tint" if home else "sec rx"
    mjq = f' data-mjq="{esc(live["live_id"])}" data-mjq-c="{live["color"]}"' if live else ""
    return f'<section class="{cls}" id="reviews"{mjq}><div class="wrap">{gw}{head}<div class="rx-plats">{"".join(pcards)}</div>{slider}{cta}</div></section>'

def featured_reviews(limit=None):
    revs = FEATURED_REVIEWS[:limit] if limit else FEATURED_REVIEWS
    if not revs: return ""
    cards = "".join(f'<figure class="quote-card rv">{stars(r.get("stars"))}<blockquote>“{esc(r["text"])}”</blockquote><footer><b>{esc(r["name"])}</b><span>via {esc(r["platform"])}</span></footer></figure>' for r in revs)
    return f'<div class="quotes">{cards}</div>'

def faq_html(faqs, R):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="ans"><p>{fill(a, R)}</p></div></details>' for q, a in faqs) + "</div>"

def svc_cards(R, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude: continue
        urgent = " urgent" if s.get("emergency") else ""
        out.append(f'<a class="svc-card rv{urgent}" href="{R}services/{s["slug"]}/"><span class="svc-ic">{ic(s["icon"])}</span><div><h3>{esc(s["name"])}</h3><p>{esc(s["tag"])}</p></div><span class="go">{ic("arrow")}</span></a>')
    return '<div class="svc-grid">' + "".join(out) + "</div>"

def work_grid(R, names, filters=False, rail=False):
    g = {n: (t, c, k, a) for n, t, c, k, a in GALLERY}
    figs = "".join(f'<figure class="work rv" data-cat="{g[n][2]}"><button type="button" aria-label="View larger: {esc(g[n][0])}">{img(R, n, g[n][3])}</button><figcaption><b>{esc(g[n][0])}</b><span>{esc(g[n][1])}</span></figcaption></figure>' for n in names)
    lb = ""
    fl = ""
    if filters:
        cats = [("all", "All")] + [(k, c) for k, c in dict((x[3], x[2]) for x in GALLERY).items()]
        fl = '<div class="filters">' + "".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{c}</button>' for k, c in cats) + "</div>"
    return fl + f'<div class="work-grid{" rail" if rail else ""}">{figs}</div>{lb}'

def trust_strip(R):
    g = REVIEW_PLATFORMS[0]
    gtxt = f'{esc(g["score"])}★ Google' if g["score"] else "Google<br>Reviews"
    items = [("shield", "Fully<br>Insured"), ("gem", "High Quality<br>Workmanship"), ("home", "All London<br>Coverage"), ("quote", "Free<br>Quotations"), ("star", "10-Year Frame<br>Guarantee")]
    lis = "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in items)
    return f'''<div class="trust"><div class="trust-in"><ul>{lis}</ul><a class="trust-call" href="tel:{PHONE_TEL}">{ic("phone")}<span>Call Now<b>{PHONE_DISPLAY}</b></span></a></div></div>'''

HOME_CARDS = [("Windows", "services/upvc-windows/", "card-upvc-windows-clean", "White uPVC window with a top opener"),
              ("Doors", "services/#doors", "card-french-doors-retouched", "White uPVC French doors fitted by Sam Double Glazing Ltd"),
              ("French Doors", "services/french-doors/", "card-french-doors-retouched", "White uPVC French doors"),
              ("Patio Doors", "services/patio-doors/", "illus-patio-doors", "Illustration of a sliding patio door partly open"),
              ("Roof Lanterns", "services/roof-lanterns/", "card-roof-lanterns", "White roof lantern"),
              ("Bi-fold Doors", "services/bifold-doors/", "illus-bifold-doors", "Illustration of bi-fold doors partly folded")]
def service_tiles(R):
    return '<div class="tiles six">' + "".join(f'<a class="tile rv" href="{R}{u}"><span class="tile-im">{img(R, im, alt)}</span><span class="tile-lb">{esc(n)} {ic("arrow")}</span></a>' for n, u, im, alt in HOME_CARDS) + "</div>"

# ---------------- design tool
CFG_STYLES = [("casement", "Casement"), ("tilt-turn", "Tilt & Turn"), ("bay", "Bay Window"), ("sash", "Sash Window"), ("french", "French doors"), ("sliding", "Patio / sliding doors"), ("bifold", "Bi-fold doors")]
CFG_COLOURS = [("#f7f7f5", "White (RAL 9016)"), ("#383e42", "Anthracite Grey (RAL 7016)"), ("#090909", "Black (RAL 9005)"), ("wood:#b5762f", "Golden Oak (woodgrain finish)"), ("wood:#6b2f22", "Rosewood (woodgrain finish)")]
CFG_GLASS = [("clear", "Clear"), ("obscure", "Obscure")]
CFG_HANDLES = [("#f2f2f2", "White"), ("#c9ccd1", "Chrome"), ("#222", "Black"), ("#c9a24a", "Gold")]
def design_tool(R, full=False):
    st = "".join(f'<button type="button" data-k="style" data-v="{v}" aria-pressed="{str(i == 0).lower()}">{n}</button>' for i, (v, n) in enumerate(CFG_STYLES))
    co = "".join(f'<button type="button" class="sw" data-k="colour" data-v="{v}" data-n="{n}" aria-pressed="{str(i == 0).lower()}" aria-label="{n}" title="{n}" style="--c:{v.split(":")[-1]}"{" data-wood" if v.startswith("wood") else ""}></button>' for i, (v, n) in enumerate(CFG_COLOURS))
    gl = "".join(f'<button type="button" data-k="glass" data-v="{v}" aria-pressed="{str(i == 0).lower()}">{n}</button>' for i, (v, n) in enumerate(CFG_GLASS))
    CHROME = "Chrome"
    ha = "".join(f'<button type="button" class="sw sm" data-k="handle" data-v="{v}" data-n="{n}" aria-pressed="{str(n == CHROME).lower()}" aria-label="{n} handles" title="{n}" style="--c:{v}"></button>' for i, (v, n) in enumerate(CFG_HANDLES))
    return f'''<div class="cfg rv" id="design" data-quote="{R}contact/" data-wa="{WHATSAPP}">
 <div class="cfg-view">
  <span class="ext-badge">External view</span>
  <div class="stage" aria-hidden="true"><div class="turn"><svg class="cfg-svg" viewBox="0 0 320 360"></svg></div><div class="floor"></div></div>
  <div class="cfg-turn"><button type="button" class="spin" aria-label="Turn the design">⟲ 360°</button><span>Drag to turn</span></div>
 </div>
 <div class="cfg-ctl">
  <h2 class="cfg-title">Design Your Window &amp; Door</h2>
  <p class="cfg-sub"><b>Designing is completely free. No registration needed.</b> Choose a style, colour, glass and handles, and your design updates instantly. Send it to us and get a free estimate within 1 hour (7am–10pm). <a href="{R}contact/">In a hurry? Send a quick enquiry</a></p>
  <div class="cfg-step"><span class="n">1</span><div><b>Choose style</b><div class="opts">{st}</div></div></div>
  <div class="cfg-step"><span class="n">2</span><div><b>Select colour <em class="cn">White</em></b><div class="opts sws">{co}</div></div></div>
  <div class="cfg-step"><span class="n">3</span><div><b>Add glass &amp; handles</b><div class="opts">{gl}</div><div class="opts sws" style="margin-top:.6rem">{ha}<span class="hn">Chrome handles</span></div></div></div>
  <div class="cfg-go">
   <a class="btn btn-primary go-quote" href="{R}contact/">Get a quote for this design {ic("arrow")}</a>
   <a class="btn btn-wa go-wa" href="https://wa.me/{WHATSAPP}" rel="noopener">{ic("wa")}Send this design on WhatsApp</a>
   <button class="btn btn-outline go-dl" type="button">{ic("dl")}Download design image</button>
   <small>Designs sent 7am–10pm get an estimate within 1 hour. Later ones are answered by 8am. Final design confirmed at your free survey.</small>
  </div>
 </div>
</div>'''

def cta_band(R, svc=None):
    q = f"contact/?service={svc}" if svc else ("#quote" if not R else "contact/")
    return f'''<section><div class="wrap"><div class="cta-band rv"><div><h2>Ready for a free quote?</h2><p>Send photos on WhatsApp or use our quick form. {HOURS_SHORT}.</p></div>
<div class="btn-row"><a class="btn btn-light" href="{R}{q}">Get a free quote {ic("arrow")}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div></div></section>'''

def steps_html():
    s = [("Send photos", "Use the quote form or WhatsApp a few photos and rough sizes."), ("Free quote", "We send a clear price, and visit to measure where needed."),
         ("Made & fitted", "Made to measure and fitted by us, with the mess cleared away."), ("Guaranteed", "Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years.")]
    return '<ol class="steps">' + "".join(f'<li class="rv"><b>{a}</b><p>{b}</p></li>' for a, b in s) + "</ol>"

def london_map(R):
    cx, cy, rx, ry = 300, 230, 280, 205
    def pt(a, k=1): return cx + rx * k * math.cos(math.radians(a)), cy + ry * k * math.sin(math.radians(a))
    zones = [("north-london", "North", -135, -45), ("east-london", "East", -45, 45), ("south-london", "South", 45, 135), ("west-london", "West", 135, 225)]
    out = []
    for slug, lab, a1, a2 in zones:
        x1, y1 = pt(a1); x2, y2 = pt(a2); lx, ly = pt((a1 + a2) / 2, .64)
        out.append(f'<a href="{R}areas/{slug}/" aria-label="{lab} London"><path class="zone" d="M{cx} {cy} L{x1:.1f} {y1:.1f} A{rx} {ry} 0 0 1 {x2:.1f} {y2:.1f} Z"/><text x="{lx:.0f}" y="{ly - (34 if lab == "West" else 0):.0f}" text-anchor="middle">{lab}</text></a>')
    river = "M8 214 C 90 200, 150 260, 225 240 S 330 205, 380 250 S 500 285, 592 236"
    bx, by = pt(-22, .72)
    return f'''<svg class="lmap" viewBox="0 0 600 460" role="img" aria-label="Map of London: we cover North, East, South, West and Central London">
{"".join(out)}<path class="river" d="{river}"/>
<a href="{R}areas/central-london/" aria-label="Central London"><circle class="zone" cx="{cx}" cy="{cy}" r="78"/><text x="{cx}" y="{cy + 5}" text-anchor="middle">Central</text></a>
<circle class="base" cx="{bx:.0f}" cy="{by:.0f}" r="7"/><text x="{bx - 12:.0f}" y="{by - 14:.0f}" text-anchor="middle" style="font-size:16px">Ilford (our base)</text>
</svg>'''

def region_pills(R):
    return '<div class="pills rv">' + "".join(f'<a href="{R}areas/{r["slug"]}/">{r["name"]} {ic("arrow")}</a>' for r in REGIONS) + "</div>"

def region_cards(R):
    ilf = f'<a class="region rv wide home-base" href="{R}double-glazing-ilford/"><b>Ilford — our home base</b><span>Seven Kings, Goodmayes, Gants Hill, Newbury Park and all IG postcodes</span></a>'
    return '<div class="region-list">' + ilf + "".join(f'<a class="region rv{" wide" if r["slug"] == "central-london" else ""}" href="{R}areas/{r["slug"]}/"><b>{r["name"]}</b><span>{", ".join(r["places"][:4])} and more</span></a>' for r in REGIONS) + "</div>"

# ================================================================ PAGES
HOME_SVC = [("uPVC Windows", "services/upvc-windows/", "upvc-green-bay-windows-french-doors", "Green uPVC bay windows with French doors fitted by Sam Double Glazing Ltd"),
            ("Aluminium Windows", "services/aluminium-windows/", "aluminium-window-green", "Green aluminium window fitted by Sam Double Glazing Ltd"),
            ("French Doors", "services/french-doors/", "hero-french-doors-clean", "Anthracite grey uPVC French doors with side panels fitted by Sam Double Glazing Ltd"),
            ("Bi-fold Doors", "services/bifold-doors/", "illus-bifold-doors", "Illustration of bi-fold doors partly folded"),
            ("Sliding Patio Doors", "services/patio-doors/", "illus-patio-doors", "Illustration of a sliding patio door partly open"),
            ("Misted Glass Replacement", "services/misted-glass-replacement/", "card-misted-glass", "The same window misted before and clear after")]
BOROUGHS = ["Redbridge", "Newham", "Barking & Dagenham", "Waltham Forest", "Havering", "Hackney", "Tower Hamlets", "Croydon", "Lewisham", "Greenwich", "Ealing", "Barnet"]

def trust_row(R):
    items = [("award", "300+ Glass Units<br>Replaced"), ("shield", "Fully<br>Insured"), ("users", "Local London<br>Team"), ("cal", "Free<br>Quotation"), ("star", "10-Year Frame<br>Guarantee")]
    return '<div class="trow"><div class="wrap"><ul>' + "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in items) + "</ul></div></div>"

def cfg_art():
    """Small illustration for the configurator banner (laptop with a window design)."""
    sw = "".join(f'<rect x="{150 + i * 26}" y="176" width="20" height="14" rx="3" fill="{c}" stroke="#cfd6df"/>' for i, c in enumerate(["#ffffff", "#efe6cf", "#383e42", "#b5762f", "#6b2f22"]))
    return f'''<svg class="cfg-art" viewBox="0 0 330 250" aria-hidden="true">
 <rect x="30" y="20" width="270" height="180" rx="12" fill="#1b2a3d"/><rect x="40" y="30" width="250" height="160" rx="6" fill="#f4f6f8"/>
 <rect x="0" y="200" width="330" height="16" rx="8" fill="#c9d1db"/><rect x="130" y="200" width="70" height="6" rx="3" fill="#aab4c0"/>
 <rect x="56" y="44" width="80" height="140" rx="3" fill="#383e42"/><rect x="62" y="50" width="32" height="128" fill="#bcdcf0"/><rect x="98" y="50" width="32" height="128" fill="#bcdcf0"/>
 <path d="M66 54h12L66 90z" fill="#fff" opacity=".6"/><rect x="92" y="108" width="3" height="16" rx="1.5" fill="#c9ccd1"/>
 <rect x="150" y="46" width="124" height="10" rx="5" fill="#10294B"/><rect x="150" y="66" width="90" height="7" rx="3.5" fill="#cfd6df"/>
 <rect x="150" y="84" width="56" height="26" rx="6" fill="#fff" stroke="#D92732" stroke-width="2"/><rect x="212" y="84" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/>
 <rect x="150" y="118" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/><rect x="212" y="118" width="56" height="26" rx="6" fill="#fff" stroke="#cfd6df"/>
 <rect x="150" y="152" width="80" height="7" rx="3.5" fill="#cfd6df"/>{sw}
 <circle cx="292" cy="32" r="27" fill="#D92732" stroke="#fff" stroke-width="4"/><text x="292" y="40" text-anchor="middle" font-family="Poppins,sans-serif" font-weight="800" font-size="21" fill="#fff">3D</text>
</svg>'''

def review_carousel(R):
    if FEATURED_REVIEWS:
        cards = "".join(f'''<figure class="rc">{stars(r.get("stars") or 5)}<blockquote>“{esc(r["text"])}”</blockquote><figcaption>– {esc(r["name"])} <span>via {esc(r["platform"])}</span></figcaption></figure>''' for r in FEATURED_REVIEWS)
        return f'''<div class="carousel"><button class="cbtn prev" type="button" aria-label="Previous review">{ic("chevl")}</button><div class="ctrack">{cards}</div><button class="cbtn next" type="button" aria-label="Next review">{ic("chevr")}</button><div class="cdots"></div></div>'''
    return platform_cards(R)

def ba_items(service=None):
    out = []
    for it in load_json("before_after.json", {}).get("items") or []:
        b, a = image_stem(it.get("before", "")), image_stem(it.get("after", ""))
        if not (b and a): continue
        if not all(os.path.exists(os.path.join(SRC, "images", x + ".webp")) or os.path.exists(os.path.join(OUT, "images", x + ".webp")) for x in (b, a)):
            print("WARNING: before/after photo not found:", it.get("before"), it.get("after")); continue
        svcs = it.get("service") or []
        svcs = [svcs] if isinstance(svcs, str) else svcs
        if service and service not in svcs: continue
        from PIL import Image as _I
        _w, _h = _I.open(os.path.join(SRC, "images", b + ".webp")).size
        out.append({"ratio": f"{_w}/{_h}", "b": b, "a": a, "title": it.get("title") or "Before and after", "area": it.get("area", ""), "desc": it.get("description", "")})
    return out

def ba_cards(R, items, swipe=False):
    cards = ""
    for it in items:
        cap = esc(it["title"]) + (f' — {esc(it["area"])}' if it["area"] else "")
        cards += f'''<figure class="bacard rv"><div class="bapair">
 <button type="button" class="bai zoom" style="aspect-ratio:{it['ratio']}" aria-label="Enlarge before photo: {cap}">{img(R, it["b"], "Before: " + it["title"] + (", " + it["area"] if it["area"] else ""))}<em class="ba-lbl ba-b">Before</em><i class="zi">{ic("zoom")}</i></button>
 <button type="button" class="bai zoom" style="aspect-ratio:{it['ratio']}" aria-label="Enlarge after photo: {cap}">{img(R, it["a"], "After: " + it["title"] + (", " + it["area"] if it["area"] else ""))}<em class="ba-lbl ba-a">After</em><i class="zi">{ic("zoom")}</i></button>
</div><figcaption><b>{cap}</b>{("<span>" + esc(it["desc"]) + "</span>") if it["desc"] else ""}</figcaption></figure>'''
    if swipe:
        nav = ('<div class="sw-nav"><button type="button" class="sw-btn" data-dir="-1" aria-label="Previous job">&#8249;</button>'
               '<button type="button" class="sw-btn" data-dir="1" aria-label="Next job">&#8250;</button></div>')
        js = """<script>(function(){var g=document.currentScript.previousElementSibling.previousElementSibling;if(!g)return;var paused=false,t;
function step(d){var c=g.querySelector('.bacard');if(!c)return;var w=c.getBoundingClientRect().width+parseFloat(getComputedStyle(g).columnGap||16);
var end=g.scrollLeft+g.clientWidth>=g.scrollWidth-5;if(d>0&&end){g.scrollTo({left:0,behavior:'smooth'})}else{g.scrollBy({left:d*w,behavior:'smooth'})}}
function go(){clearInterval(t);if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;t=setInterval(function(){if(!paused&&!document.hidden)step(1)},4500)}
['mouseenter','touchstart','focusin'].forEach(function(e){g.addEventListener(e,function(){paused=true},{passive:true})});
['mouseleave','touchend','focusout'].forEach(function(e){g.addEventListener(e,function(){setTimeout(function(){paused=false},3000)},{passive:true})});
g.parentNode.querySelectorAll('.sw-btn').forEach(function(bt){bt.addEventListener('click',function(){step(+bt.dataset.dir);go()})});go()})();</script>"""
        return f'<div class="bagrid swipe">{cards}</div>{nav}{js}'
    return f'<div class="bagrid">{cards}</div>'

def before_after(R, service=None, heading="Before &amp; After", wrap=True, limit=None, more=False):
    items = ba_items(service)[:limit]
    if not items: return ""
    inner = f'''<div class="ctitle"><h2>{heading}</h2><p>Real jobs, photographed before and after. Tap a photo to enlarge it.</p></div>{ba_cards(R, items, swipe=more)}{f'<p class="center" style="margin-top:1.4rem"><a class="link" href="{R}our-work/">See more before &amp; after jobs {ic("arrow")}</a></p>' if more else ""}'''
    return f'<section class="ba-sec"><div class="wrap">{inner}</div></section>' if wrap else inner

OPTIONS = [("window", "New Windows &amp; Doors", "Installation and replacement of uPVC and aluminium windows, French, patio and bi-fold doors.", "services/new-windows-doors/"),
           ("glass", "Misted Glass Replacement", "Misted or broken units replaced in your existing frame. Window units from £100 to £250 fitted, depending on size.", "services/misted-glass-replacement/"),
           ("wrench", "Window &amp; Door Repairs", "Faulty hinges, handles and locks, and dropped doors that won't close or lock.", "services/window-door-repairs/")]
QUOTE_WA = "https://wa.me/" + WHATSAPP + "?text=" + __import__("urllib.parse").parse.quote("Hi Sam, I’d like a free quote for windows or doors.")
REPAIR_WA = "https://wa.me/" + WHATSAPP + "?text=" + __import__("urllib.parse").parse.quote("Hi Sam, I’d like a repair quote. My postcode is ____. The problem is ____. I’ll attach a photo.")

# Repair guides and the homepage symptom selector
REPAIR_GUIDES = {
    "upvc-window-dropped": ("My window has dropped", "A corner catches on the frame", "window", "A replacement pair of window hinges costs from £150 to £250 fitted, depending on size. We quote for realignment separately after checking how the window sits."),
    "window-wont-close": ("My window won’t close", "The sash sticks or leaves a gap", "window", "A pair of window hinges costs from £150 to £250 fitted, depending on size. A window locking mechanism starts at £150. We check which part is at fault before recommending a replacement."),
    "window-handle-spinning": ("My window handle spins", "The handle turns without engaging", "wrench", "A replacement window handle starts at £60. If the internal locking mechanism has failed, replacement starts at £150."),
    "misted-double-glazing-how-to-fix-it": ("My glass is misted", "There’s moisture between the panes", "glass", "A double-glazed window unit costs from £100 to £250 fitted, depending on size, and a small toughened unit starts at £140. We measure first and arrange fitting once the new unit is ready."),
    "door-lock-repair": ("My door won’t lock", "The key turns or the handle sticks", "door", "A replacement door gearbox starts at £190. If the locking points no longer line up with the frame, an adjustment may be enough. We quote for alignment after checking the door."),
    "dropped-upvc-door-repair-or-replace": ("My door rubs on the floor", "The bottom corner drags or catches", "door", "Door alignment and hinge work are quoted by photo. A rubbing door does not usually need a new gearbox. If the gearbox has also failed, replacement starts at £190."),
}

def symptom_links(R):
    links = []
    for slug, (label, hint, icon, _) in REPAIR_GUIDES.items():
        folder = "services" if slug == "door-lock-repair" else "blog"
        links.append(f'<a class="ocard" href="{R}{folder}/{slug}/"><span class="oic">{ic(icon)}</span><span class="obody"><b>{esc(label)}</b><span>{esc(hint)}</span></span><span class="ogo">{ic("arrow")}</span></a>')
    more = "".join(f'<a href="{R}{p}">{esc(n)} {ic("arrow")}</a>' for n, p in [("uPVC window repairs", "services/upvc-window-repairs/"), ("uPVC door repairs", "services/upvc-door-repairs/"),
        ("Window handles and locks", "services/window-handle-lock-repair/"), ("Glazier in London", "glazier-london/"), ("Landlords and letting agents", "landlords-letting-agents/")])
    return f"""<section class="sec tint" id="repair-help"><div class="wrap">
    <div class="ctitle"><h2>What's wrong with your window or door?</h2><p>Choose a problem to see likely causes, repair options and costs.</p></div>
    <div class="opt3">{''.join(links)}</div>
    <p class="center" style="margin:1.3rem 0 .8rem"><a class="link" href="{R}repair-prices/">See our repair prices {ic("arrow")}</a></p>
    <div class="pills more-repairs">{more}</div></div></section>"""

PHOTO_TIPS = {
    "upvc-window-dropped": "Show the whole window straight on and the corner that catches.",
    "window-wont-close": "Photograph the gap from indoors and tell us where the window stops closing.",
    "window-handle-spinning": "Show the handle and the whole opening section. Tell us if it is stuck open or closed.",
    "misted-double-glazing-how-to-fix-it": "Send a close-up of the mist and a photo of the full window. Include rough dimensions if available.",
    "door-lock-repair": "Show the handle and, if the door opens normally, the metal strip along the door edge.",
    "dropped-upvc-door-repair-or-replace": "Show the whole door, the hinge side and the bottom corner that rubs.",
}

def repair_estimate(slug, R):
    if slug not in REPAIR_GUIDES:
        return ""
    from urllib.parse import quote
    label, _, _, pricing = REPAIR_GUIDES[slug]
    msg = quote(f"Hi Sam, {label.lower()}. My postcode is ____. I'll attach a photo. Could you quote for the repair?")
    return f"""<div class="box" style="margin-bottom:1.5rem">
    <h2>Repair costs and timing</h2><p>{esc(pricing)}</p>
    <p>Prices include supply and fitting. No call-out charge. Include your postcode for a free quote and an estimated repair time.</p>
    <p><strong>Photos to send:</strong> {esc(PHOTO_TIPS[slug])}</p>
    <div class="btn-row"><a class="btn btn-wa" style="color:#082c24;text-decoration:none;white-space:normal" href="https://wa.me/{WHATSAPP}?text={msg}">Send a photo on WhatsApp</a>
    <a class="link" href="{R}repair-prices/">All repair prices</a></div></div>"""

REPAIR_QUESTIONS = {
    "condensation-on-windows-inside-outside-between": [
      ("Why are my double glazed windows wet inside every morning?", "Moist air in the room settles on the glass when it gets cold overnight. More ventilation and steady heating usually reduce it."),
      ("Is condensation between the panes dangerous?", "Not usually, but the unit has failed, so it insulates less well and the view will not clear. The glass unit can be replaced without changing the frame."),
      ("Does condensation on the outside mean my windows are faulty?", "No. It means the outer pane is cold because the heat is staying in your home. It clears as the day warms up."),
    ],
    "upvc-window-dropped": [
        ("Do I need a whole new window?", "Often the existing frame can stay. We check the hinges and glass supports before quoting for replacement parts."),
        ("How long will it take?", "A straightforward adjustment may be completed during the visit. A special hinge size can mean a return visit."),
        ("What if the corner only catches sometimes?", "Tell us when it catches and send a photo of any rub marks. This helps us check whether the clearance changes across the frame.")],
    "window-wont-close": [
        ("Should I force the handle down?", "No. Forcing it can damage the locking mechanism. Tell us if the window is stuck open."),
        ("Can you fix a draught without replacing the window?", "If the frame is sound, correcting the alignment or replacing a worn seal or hinge may close the gap."),
        ("Can it be fixed in one visit?", "An adjustment may be possible on the first visit. If a part needs ordering, we will confirm the fitting date with you.")],
    "window-handle-spinning": [
        ("Does a spinning handle mean I need a new lock?", "Not always. We check whether the handle or spindle has failed before quoting for a lock."),
        ("Can you match my existing handle?", "A clear photo helps us check the shape and finish. We confirm the available options before fitting."),
        ("What guarantee covers a replacement handle?", "A handle fitted as part of a repair has a 5-year guarantee.")],
    "misted-double-glazing-how-to-fix-it": [
        ("Will wiping the glass clear the mist?", "Moisture between the sealed panes cannot be wiped away. If it wipes off indoors, it is surface condensation."),
        ("Will the existing frame stay?", "Yes, if it is sound and suitable for the replacement sealed unit."),
        ("How soon can you fit the glass?", "The unit is made to measure. Once we know its size and glass type, we can give you a fitting estimate.")],
    "dropped-upvc-door-repair-or-replace": [
        ("Does a rubbing door need a new gearbox?", "Rubbing alone does not mean the gearbox has failed. We check how the door sits first."),
        ("Can you keep the existing glass?", "If the glass is sound, it can often be supported again in the correct position without replacing it."),
        ("How long does realignment take?", "We can often realign a door during the first visit. If a hinge needs ordering, we will confirm a return date.")],
}

def guide_questions(slug, R):
    questions = REPAIR_QUESTIONS.get(slug)
    return '<h2>Common questions</h2>' + faq_html(questions, R) if questions else ""

def prepare_repair_guides():
    mist = next(p for p in POSTS if p["slug"] == "misted-double-glazing-how-to-fix-it")
    mist.update(img="card-misted-glass", alt="Misted glazing before and after the sealed unit was replaced")
    door = next(p for p in POSTS if p["slug"] == "dropped-upvc-door-repair-or-replace")
    door.update(title="Dropped uPVC door: repair or replace?", seo_title=f"Dropped uPVC Door Rubbing on the Floor | {BRAND}",
        h1="Why is my uPVC door rubbing on the floor?", img="illus-upvc-door-rubbing-sill", alt="Illustration: a dropped white uPVC front door rubbing on the sill at the lock side",
        desc="If the bottom corner catches or you need to lift the door to lock it, the door may have dropped. Here’s how we check the alignment.",
        body="""<h2>Where does the door catch?</h2>
<p>A door that scrapes at the bottom on the handle side may have dropped on its hinges. If the rubbing began after new flooring was fitted, the clearance under the door may have changed instead.</p>
<h2>Can the existing door be saved?</h2>
<p>We check the hinges, the gap around the door and the way the glass is supported. We can often realign the door, reposition the glazing packers or replace a worn hinge while keeping the existing frame.</p>
<p>If the door sits straight but the key turns without securing it, see our <a href="{R}services/door-lock-repair/">door lock repair guide</a>. Avoid forcing the handle.</p>
<h2>What should I photograph?</h2><p>Show the whole door, the corner that catches and the hinges. A clear photo helps us identify matching parts before a visit. If the frame is badly distorted, we’ll explain whether replacement makes better sense.</p>
<p>Is it a window that catches? See <a href="{R}blog/upvc-window-dropped/">how we repair a dropped window</a>.</p>""")
    def guide(slug, title, desc, image, alt, body):
        return dict(slug=slug, title=title, h1=title, cat="Repairs", mins=1, desc=desc, img=image, alt=alt, body=body)
    POSTS[:0] = [
        guide("upvc-window-dropped", "Has your uPVC window dropped?",
            "A dipping corner, uneven gap or scrape mark along the sill can mean the opening part of the window has slipped out of alignment.",
            "card-window-hinge", "Worn uPVC window hinge before and after replacement", """
<h2>How to spot a dropped window</h2>
<p>Look at the gap between the opening section, called the sash, and the fixed frame. On a side-opening window, the corner furthest from the hinges can sit lower than the hinge side. The bottom edge may rub and the handle can feel stiff as the locking points miss their keeps.</p>
<h2>Does it need new hinges?</h2>
<p>Worn friction stays can let the sash sag. Sometimes the hinges are sound but the glass needs supporting differently inside the sash. We check the hinge tracks, fixings and glazing packers first. Sometimes a uPVC window adjustment is enough: we realign the sash so it closes squarely again. Otherwise we <a href="{R}services/window-hinge-repair/">fit a matching pair of hinges</a>.</p>
<h2>Photos that help us quote</h2>
<p>From indoors, take a straight-on photo of the whole window and a close-up of the corner that catches. Tell us whether it opens from the side or the top. If a hinge looks loose, leave the window alone until it can be checked.</p>
<p>If the gaps look even, see <a href="{R}blog/window-wont-close/">other reasons a window won’t close</a>.</p>"""),
        guide("window-wont-close", "Why won’t my uPVC window close?",
            "Where the window stops moving tells us whether to check the hinges, seals or locking mechanism first.",
            "card-window-hinge-top", "Worn top window hinge before and new hinge after", """
<h2>Does the window reach the frame?</h2>
<p>If the hinge side stays open, a worn friction stay or an obstruction in the track can prevent the sash pulling in. A folded seal can leave a local gap. If the lower corner scrapes, check the <a href="{R}blog/upvc-window-dropped/">signs of a dropped window</a>.</p>
<h2>Does the sash close but the handle stop short?</h2>
<p>The locking points may be out of line with the keeps on the frame. Forcing the handle can damage the gearbox. If the handle turns freely instead, see <a href="{R}blog/window-handle-spinning/">why a window handle spins</a>.</p>
<h2>What happens on a repair visit?</h2>
<p>We check how the sash sits, inspect the seals and test the locking points. Where adjustment solves the problem, you can keep the existing hardware. If parts are needed, the visit time depends on the hinge size or lock model.</p>
<p>Send an indoor photo showing where the gap is widest. If you cannot secure the window, call <a href="tel:{TEL}">{PHONE}</a> to discuss availability.</p>"""),
        guide("window-handle-spinning", "Why does my window handle spin without opening the window?",
            "A loose handle and a failed window lock can feel similar. The difference determines which part needs replacing.",
            "illus-window-handle-spinning", "Illustration of a window handle spinning round without opening the window", """
<h2>Is the handle loose or turning freely?</h2>
<p>If the base moves against the frame, the fixings or handle body may be loose. If the base stays still but the lever turns without resistance, the spindle may no longer engage the gearbox inside the window.</p>
<h2>Will a new handle solve it?</h2>
<p>We check the handle and spindle first. If the gearbox has failed, a new handle alone will still turn without moving the locking points. We identify the matching mechanism and test the window after fitting. See <a href="{R}services/window-handle-lock-repair/">window handle and lock replacement</a> for prices.</p>
<h2>What to send for a quote</h2>
<p>Send a close-up of the handle and a wider photo showing the opening section. Tell us if the window is stuck open or closed. There’s no need to remove the handle. A matching replacement can often be fitted on the first visit if the part is available.</p>
<p>If the handle is stiff rather than loose, see <a href="{R}blog/window-wont-close/">why a window won’t close</a>.</p>""")
    ]

def build_home():
    R = ""
    slides = HERO_SLIDES
    sl = "".join(f'<figure class="hs{" on" if i == 0 else ""}">{img(R, n, a, eager=(i == 0))}</figure>' for i, (n, a) in enumerate(slides))
    cur = ' aria-current="true"'
    dots = "".join(f'<button type="button" aria-label="Show photo {i + 1}"{cur if i == 0 else ""}></button>' for i in range(len(slides)))
    if len(slides) < 2: dots = ""
    video = ""
    if HERO_VIDEO:
        poster = f"{R}images/{slides[0][0]}.webp"
        video = f'<video class="hero2-video" muted autoplay loop playsinline preload="metadata" poster="{poster}" data-src="{R}{HERO_VIDEO}" aria-hidden="true"></video>'
    photo_wa = "https://wa.me/" + WHATSAPP + "?text=" + __import__("urllib.parse").parse.quote(wa_text(""))
    hero = f'''<section class="hero2 hero2--cinematic" aria-label="Sam Double Glazing Ltd — London windows and doors">
 <div class="hero2-slides" data-interval="2000" aria-hidden="true">{sl}</div>{video}
 <div class="hero2-shade"></div>
 <div class="wrap hero2-in">
  <div class="hero2-txt">
   <h1>Double Glazing Repairs &amp; New Windows Across London</h1>
   <p class="hero2-kicker">Broken or misted glass, faulty windows and doors, and new installations. We come to you anywhere in London, with no call-out charge.</p>
   <div class="hero-quote-actions">
    <a class="hero-photo-cta" href="{photo_wa}" target="_blank" rel="noopener">{ic("wa")}<span><b>Send a Photo on WhatsApp</b><small>Estimate within 1 hour, 7am–10pm</small></span></a>
    <a class="btn btn-lg hero-call" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a>
    <a class="hero-design-text" href="{R}design-your-window/">Planning new windows or doors? Design them in 3D {ic("arrow")}</a>
   </div>
   <ul class="hero-trust"><li>{ic("shield")}10-yr glass guarantee</li><li>{ic("check")}Free quotes</li><li>{ic("check")}Fully insured</li></ul>
  </div>
  <div class="hero2-dots" role="group" aria-label="Photos">{dots}</div>
 </div>
</section>
<div class="urgent-bar"><div class="wrap urgent-in"><a class="urgent-txt" href="{R}services/emergency-glass-replacement/">{ic("alert")}<span><b>Broken glass?</b> <span data-normal>Same-day board-up</span><span data-until="{HOLIDAY_UNTIL}" hidden>Open Christmas &amp; New Year</span></span></a><a class="urgent-call" href="tel:{PHONE_TEL}">{ic("phone")}Call now</a></div></div>
<section class="hero-details"><div class="wrap hero-details-in">
 <p class="hero-details-copy">Send a photo and your postcode and we reply with an estimate within 1 hour, 7am to 10pm, 7 days a week. Often you do not need a new window: we change the glass, hinge or lock and keep your frame. When you do want new windows or doors, we measure, supply and fit them. <a href="#quote">Prefer a form? Use our quote form</a>.</p>
</div></section>'''
    options = f'''<section class="opts-sec" id="options"><div class="wrap"><div class="opt3">{"".join(f'<a class="ocard rv" href="{R}{u}"><span class="oic">{ic(i)}</span><span class="obody"><b>{t}</b><span>{d}</span></span><span class="ogo">{ic("arrow")}</span></a>' for i, t, d, u in OPTIONS)}</div></div></section>'''
    cards = "".join(f'''<a class="pcard rv" href="{R}{u}"><span class="pim{' pim-portrait' if im in ('card-french-doors-retouched', 'hero-french-doors-clean', 'aluminium-window-green') else ''}">{img(R, im, alt)}</span><span class="plb"><b>{esc(n)}</b><i>{ic("arrow")}</i></span></a>''' for n, u, im, alt in HOME_SVC)
    services = f'''<section id="services" class="sec"><div class="wrap">
 <div class="ctitle"><h2>Our Services</h2><p>Professional installation, replacement and repairs for your home or business.</p></div>
 <div class="pgrid">{cards}</div>
 <div class="center" style="margin:1.2rem 0"><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></div>
 <div class="center" style="margin:0 0 1.2rem"><a class="link" href="{R}glass-price-index/">See real prices for misted glass {ic("arrow")}</a></div>
 <div class="center"><a class="btn btn-outline-red" href="{R}services/">View All Services {ic("arrow")}</a></div>
</div></section>'''
    banner = f'''<section class="sec-tight"><div class="wrap"><div class="cfg-banner rv">
 <div><h2>Design Your Windows &amp; Doors</h2><p>Try our 3D configurator — choose the style, size, colour and glass and see it on screen before you get a quote.</p>
 <a class="btn btn-primary btn-lg" href="{R}design-your-window/">Try 3D Configurator {ic("arrow")}</a></div>{cfg_art()}
</div></div></section>'''
    why_items = [("award", "High-Quality Installations", "Durable, long-lasting and fitted by us."),
                 ("leaf", "Energy Efficiency", "Help reduce heat loss and save on energy bills."),
                 ("shield", "Security &amp; Peace of Mind", "Modern, reliable multi-point locking systems."),
                 ("wrench", "Repairs &amp; Replacements", "Keep your doors and windows in top condition."),
                 ("users", "Friendly, Local Service", "Honest advice and a no-pressure, free quote."),
                 ("check", "Fully Insured &amp; Guaranteed", "Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years.")]
    why = f'''<section class="sec tint"><div class="wrap">
 <div class="ctitle left"><h2>Why Choose Us?</h2><p>A trusted, local team for quality doors and windows across London.</p></div>
 <div class="wlist">{"".join(f'<div class="witem rv"><span class="wic">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in why_items)}</div>
</div></section>'''
    reviews = reviews_block(R, home=True)
    faqs = [("Do you offer free quotations?", "Yes — every quote is free and without obligation. Send us a few photos and rough sizes using the quote form or WhatsApp and we'll come back to you."),
            ("Can I replace just the glass unit?", "Often, yes. If the frame is in good condition we replace just the sealed glass unit — ideal for misted or broken double glazing. See <a href=\"{R}services/misted-glass-replacement/\">misted glass replacement</a>."),
            ("What areas in London do you cover?", "All of London — North, East, South, West and Central London, including every E, IG and RM postcode. See <a href=\"{R}areas/\">areas we cover</a>."),
            ("What guarantee do you provide?", "Our 10-Year Frame Guarantee: Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years. We're also fully insured."),
            ("How long does installation take?", "We'll confirm this with your quote. As a guide, a single window takes a few hours and a typical house is often done in one to two days. Glass replacements are usually done in one visit."),
            ("Do you supply and install, or just install?", "We do both — we measure, supply and install, and we also repair existing windows and doors."),
            ("Will I get a FENSA certificate?", "For full window and door replacement that we supply and install, FENSA certification is provided through our FENSA-registered partner, where applicable. Repairs and glass replacement do not need a certificate. <a href=\"{R}blog/do-i-need-a-fensa-certificate/\">More about certificates</a>.")]
    faq_quote = f'''<section class="sec tint" id="quote"><div class="wrap fq">
 <div class="fq-faq"><div class="ctitle left"><h2>Frequently Asked Questions</h2></div><div class="faq2">{"".join(f'<details class="rv"><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="ans"><p>{fill(a, R)}</p></div></details>' for q, a in faqs)}</div></div>
 <div>{quote_form(R, "Get a Free Quote", "Installation, glass or repair — tell us what you need and we'll get back to you with a free, no-obligation quote.")}</div>
</div></section>'''
    areas = f'''<section class="sec"><div class="wrap ac">
 <div class="area-card rv"><div class="amap"><span class="apin">{ic("pin")}<b>All of London<small>&amp; surrounding areas</small></b></span></div>
  <div class="abody"><h2>{ic("pin")}Areas We Cover</h2><p><b>All London boroughs</b>, from our base in Ilford — North, East, South, West and Central London.</p>
  <ul class="achecks">{"".join(f"<li>{ic('check')}{b}</li>" for b in BOROUGHS)}<li>{ic('check')}…and the rest of London</li></ul>
  <p style="font-size:.92rem;margin:.2rem 0 .8rem"><b>Local pages:</b> <a href="{R}double-glazing-ilford/">Ilford</a> · <a href="{R}double-glazing-romford/">Romford</a> · <a href="{R}double-glazing-barking-dagenham/">Barking &amp; Dagenham</a> · <a href="{R}double-glazing-walthamstow/">Walthamstow</a> · <a href="{R}double-glazing-repairs-ilford/">Repairs in Ilford</a> · <a href="{R}double-glazing-repairs-romford/">Repairs in Romford</a> · <a href="{R}emergency-glazier-east-london/">Emergency glazier</a></p>
  <a class="link" href="{R}areas/">See all areas {ic("arrow")}</a></div></div>
 <div class="side-cards">
  <a class="consult rv" href="{R}contact/"><span class="cic">{ic("cal")}</span><span><b>Book Your Free Home Survey</b>At a time that works for you — 7 days, 7am – 10pm.</span>{ic("arrow")}</a>
  <div class="guar-mini rv"><h3>10-Year Frame Guarantee</h3><div><b>10</b><span>years<br>Frames</span></div><div><b>10</b><span>years<br>Glass</span></div><div><b>5</b><span>years<br>Locking mechanisms</span></div></div>
  <div class="cta-mini rv"><h3>Ready to upgrade your windows or doors?</h3><div class="btn-row"><a class="btn btn-call" href="tel:{PHONE_TEL}">{ic("phone")}Call Now</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div>
 </div>
</div></section>'''
    tool = f'''<section class="dprev-sec" id="design"><div class="wrap"><a class="dprev rv" href="{R}design-your-window/">
 <span class="dprev-art">{cfg_art()}</span>
 <span class="dprev-txt"><b>Design your window or door in 3D</b><span>Choose the style, colour, glass and handles, see it from outside, then send the design with your quote — no need to type it all again.</span>
 <span class="btn btn-primary">{ic("window")}Design Your Window or Door</span></span></a></div></section>'''
    dpicks = (load_json("door_styles.json", {}).get("items") or [])
    dpicks = [d for d in dpicks if not d["name"].startswith("SDG ")][::max(1, len(dpicks) // 6)][:6]
    dcards = "".join(f'<a class="dstyle dhome rv" href="{R}door-styles/"><span class="dsi">{img(R, d["img"], "uPVC front door panel style " + d["name"])}</span><b>{esc(d["name"])}</b></a>' for d in dpicks)
    doorstyles = f'''<section class="sec" id="door-styles"><div class="wrap">
 <div class="ctitle"><h2>Front Door Panel Designs</h2><p>Browse over 50 uPVC front door and panel designs, pick one you like and get a price on WhatsApp.</p></div>
 <div class="dstyles">{dcards}</div>
 <div class="btn-row" style="margin-top:1.4rem;justify-content:center"><a class="btn btn-primary" href="{R}door-styles/">See all door designs {ic("arrow")}</a> <a class="btn btn-outline" href="{R}composite-door-styles/">Composite door styles {ic("arrow")}</a></div>
</div></section>'''
    services = services.replace("<h2>Our Services</h2>", "<h2>All Our Services</h2>")
    services = services.replace("<p>Professional installation, replacement and repairs for your home or business.</p>",
        f'<p><a href="{R}services/upvc-windows/">uPVC window installation and replacement</a>, <a href="{R}services/aluminium-windows/">aluminium window installation and replacement</a>, '
        f'<a href="{R}services/tilt-and-turn-windows/">tilt and turn window installation</a>, <a href="{R}services/french-doors/">French door installation</a>, and '
        f'<a href="{R}services/patio-doors/">patio door installation and replacement</a> in Ilford and across London. We also repair windows and doors.</p>')
    body = hero + options + symptom_links(R) + before_after(R, limit=None, more=True, heading="Our Recent Work") + reviews + tool + doorstyles + trust_row(R) + services + faq_quote + why + areas
    page("", f"Double Glazing London & Ilford | {BRAND}",
         f"Double glazing, uPVC and aluminium windows, French, patio and bi-fold doors across London. Misted glass replacement and repairs. Free quotes — {PHONE_DISPLAY}.",
         body, schema=[business_schema(), faq_schema([(q, a) for q, a in faqs])], priority="1.0")

CFG_RULES_DEFAULT = {"windows": {"min_panel": 450, "max_panel": 800, "max_panels": 6, "two_panel_max": 1300, "three_panel_max": 2000,
                                 "fanlight_from": 1000, "fanlight_height": 300, "side_hung_min_height": 700},
                     "french": {"door_min": 1000, "door_max": 1600, "side_min": 300},
                     "bifold": {"min_panel": 600, "max_panel": 1000, "max_panels": 7},
                     "sliding": {"min_panel": 800, "max_panel": 1800, "max_panels": 4}}  # sizes that can be made ("limits") are in data/configurator.json

def build_design():
    R = "../"
    cr = [("Home", ""), ("3D configurator", "design-your-window/")]
    rules = CFG_RULES_DEFAULT.copy(); rules.update(load_json("configurator.json", {}))
    steps = ["Product", "Style", "Colour", "Size", "Layout", "Glass", "Review", "Send"]
    stp = "".join(f'<li><button type="button" data-go="{i + 1}"><b>{i + 1}</b><span>{n}</span></button></li>' for i, n in enumerate(steps))
    sw = lambda k: "".join(f'<button type="button" class="sw" data-k="{k}" data-v="{v}" title="{n}" aria-label="{n}" style="--c:{v.split(":")[-1]}"{" data-wood" if v.startswith("wood") else ""}><i></i><span>{n}</span></button>' for v, n in CFG_COLOURS)
    body = f'''<section class="wz-hero"><div class="wrap"><h1>Window &amp; Door Configurator</h1><p>Design · Customise · Get a Free Quote</p></div></section>
<section class="wz-sec"><div class="wrap">
<div class="wz" id="wz" data-wa="{WHATSAPP}" data-three="{R}assets/doors3d.js?v=9" data-rules=\'{json.dumps(rules)}\'>
 <ol class="wz-steps">{stp}</ol>
 <div class="wz-prog"><span>Step <b class="wz-n">1</b> of 8</span><div class="bar"><i></i></div><span class="pct">13% complete</span></div>
 <div class="wz-grid">
  <div class="wz-left">
   <div class="wz-view">
    <div class="wz-vtop"><span class="ext-badge">{ic("cube")}<em class="vlabel">Seen from outside</em></span><div class="vt" role="group" aria-label="View"><button type="button" data-view="out" aria-pressed="true">Outside</button><button type="button" data-view="in" aria-pressed="false">Inside</button></div></div>
    <div class="stage"><div class="turn"><div class="wz-svg"></div></div><div class="floor"></div></div>
    <div class="wz-3d"></div><p class="wz-load3">Loading 3D view…</p>
    <div class="cfg-turn"><button type="button" class="open3 only3d" hidden>Open</button><button type="button" class="one3 only3d" hidden>One door</button><button type="button" class="spin">⟲ Turn</button><button type="button" class="flat3" hidden>Drawing</button><span class="turnhint">Drag to turn</span></div>
   </div>
   <div class="wz-sum"><h3>{ic("check")}Your configuration</h3><dl class="wz-dl"></dl></div>
  </div>
  <div class="wz-right">
   <p class="no3d" role="status" hidden><span class="no3d-t"></span><button type="button" class="try3" hidden>Show 3D</button></p>
   <div class="wz-pane" data-step="1"><h2>{ic("cube")}Choose your product</h2><p class="hint">Pick one to start. You can change the size, colour, layout and glass in the next steps.</p><div class="prods"></div></div>
   <div class="wz-pane" data-step="2"><h2>Style &amp; material</h2>
    <div class="q-first"></div>
    <div class="dir-first" hidden><h3>Do the doors open outward or inward?</h3><div class="opts"><button type="button" data-k="dir" data-v="Outward">Outward <small>(to the garden)</small></button><button type="button" data-k="dir" data-v="Inward">Inward <small>(into the room)</small></button></div></div>
    <h3>Frame material</h3><div class="opts" data-group="material"><button type="button" data-k="material" data-v="uPVC">uPVC</button><button type="button" data-k="material" data-v="Aluminium">Aluminium</button></div>
    <p class="wz-note" role="status" hidden></p>
    <div class="only-win"><h3>Opening style</h3><div class="opts"><button type="button" data-k="style" data-v="Casement">Casement</button><button type="button" data-k="style" data-v="Tilt &amp; Turn">Tilt &amp; Turn</button><button type="button" data-k="style" data-v="Bay Window">Bay Window</button><button type="button" data-k="style" data-v="Sash Window">Sash Window</button></div></div>
   </div>
   <div class="wz-pane" data-step="4"><h2>Size</h2><p class="hint">Enter the approximate size of the opening in millimetres.</p>
    <div class="dims"><label>Width (mm)<input type="number" inputmode="numeric" class="in-w" min="300" max="8000" step="10"></label><label>Height (mm)<input type="number" inputmode="numeric" class="in-h" min="300" max="3000" step="10"></label></div>
    <p class="dim-msg" role="alert" hidden></p><p class="wz-note" role="status" hidden></p>
    <div class="q-light"></div>
    <h3>Layouts for this size <small>(seen from outside)</small></h3><div class="sugs"></div><p class="note">Approximate sizes are fine. We measure everything and confirm what can be made at your free survey.</p>
   </div>
   <div class="wz-pane" data-step="3"><h2>Colour</h2>
    <h3>Outside colour <em class="cn-out"></em></h3><div class="sws">{sw("out")}</div>
    <h3>Inside colour <em class="cn-in"></em></h3><div class="sws">{sw("in")}</div>
    <p class="note">Tap "Inside" above the picture to see the inside colour.</p>
   </div>
   <div class="wz-pane" data-step="6"><h2>Glass &amp; handles</h2>
    <h3>Double or triple glazing</h3><div class="opts glaze-opts"><button type="button" data-k="glaze" data-v="Double">Double glazing<small>Two panes of glass</small></button><button type="button" data-k="glaze" data-v="Triple">Triple glazing<small>Three panes, keeps more heat in. Costs about 15 to 20% extra.</small></button></div>
    <h3>Glass</h3><div class="opts glass-opts"><button type="button" data-k="glass" data-v="Clear"><i class="gsw g-clear"></i>Clear<small>See-through glass</small></button><button type="button" data-k="glass" data-v="Stippolyte"><i class="gsw g-stip"></i>Stippolyte<small>Obscure · dimpled bathroom glass</small></button><button type="button" data-k="glass" data-v="Satin"><i class="gsw g-satin"></i>Satin<small>Obscure · smooth frosted glass</small></button></div>
    <div class="bars-opt"><h3>Georgian bars</h3><div class="opts"><button type="button" data-k="bars" data-v="No">No bars</button><button type="button" data-k="bars" data-v="Yes">Georgian bars</button></div><div class="q-grid"></div></div>
    <p class="note">Doors and low windows need safety glass. We check this at the survey and include it in your quote.</p>
    <div class="handle-opt"><h3>Handle colour</h3><div class="opts">{"".join(f'<button type="button" class="hsw" data-k="handle" data-v="{n}" style="--c:{v}"><i></i>{n}</button>' for v, n in CFG_HANDLES)}</div></div>
   </div>
   <div class="wz-pane" data-step="5"><h2>Panel layout &amp; opening</h2>
    <div class="q-lay"></div><p class="wz-note" role="status" hidden></p>
    <p class="note tt-note" hidden>Tilt and turn windows open inwards: they tilt in at the top and turn in like a door.</p>
    <div class="dir-opt"><h3>Opening direction</h3><div class="opts"><button type="button" data-k="dir" data-v="Outward">Outward</button><button type="button" data-k="dir" data-v="Inward">Inward</button></div></div>
   </div>
   <div class="wz-pane" data-step="7"><h2>Review your design</h2><p class="hint">Check your selections, then send them to us for a free quote.</p>
    <table class="spec"></table>
    <label class="cfg-pc-lbl" for="cfg-pc">Your postcode <small>(so we can quote you)</small></label>
    <input id="cfg-pc" class="cfg-pc" type="text" autocomplete="postal-code" autocapitalize="characters" placeholder="e.g. IG1 2ER" maxlength="9">
    <p class="cfg-pc-msg" hidden>Please enter a valid UK postcode, e.g. IG1 2ER.</p>
    <div class="wz-acts"><a class="btn btn-wa go-wa" href="https://wa.me/{WHATSAPP}" rel="noopener">{ic("wa")}Send this design on WhatsApp</a><button class="btn btn-outline go-dl" type="button">{ic("dl")}Download design image</button></div>
    <div class="nextbox">{ic("shield")}<div><b>What happens next?</b><p>We review your design, confirm the measurements at a free survey and send you a clear, no-obligation quote. No prices are shown online because everything is made to measure.</p></div></div>
   </div>
   <div class="wz-pane" data-step="8"><h2>Your details</h2><p class="hint">Your design, its reference and a picture of it are sent with this enquiry automatically.</p>{quote_form(R, "Get a quote for this design", "Add your details and any photos of the existing window or door.", design=True)}</div>
   <div class="wz-nav"><button type="button" class="btn btn-back">{ic("chevl")}Back</button><span class="wz-mid"></span><button type="button" class="btn btn-next">Next {ic("chevr")}</button></div>
   <button type="button" class="again" hidden>Start again with a new design</button>
  </div>
 </div>
</div>
</div></section>'''
    page("design-your-window/", f"3D Window & Door Designer | {BRAND}",
         "Design your uPVC or aluminium window, French, bi-fold or sliding door: choose the size, panel layout, colours, glass and handles, then get a free quote.",
         body, schema=[crumbs_schema(cr)], priority="0.7", scripts=("configurator.js?v=3d-20261226e",))

def build_services():
    R = "../"
    groups = {}
    for s_ in SERVICES: groups.setdefault(s_["group"], []).append(s_)
    secs = ""
    for g, items in groups.items():
        gid = g.lower().split()[0]
        secs += f'''<div class="slist rv" id="{gid}"><h2>{g}</h2>''' + "".join(f'<a href="{R}services/{x["slug"]}/"><span class="sli">{ic(x["icon"])}</span><span><b>{esc(x["name"])}</b><small>{esc(x["tag"])}</small></span>{ic("arrow")}</a>' for x in items) + (f'<a href="{R}sofa-wont-fit-through-door/"><span class="sli">{ic("window")}</span><span><b>Sofa Won\'t Fit Through the Door?</b><small>Window glass removed for the delivery, then refitted</small></span>{ic("arrow")}</a><a href="{R}conservatory-glass-door-repairs/"><span class="sli">{ic("home")}</span><span><b>Conservatory Glass &amp; Door Repairs</b><small>Misted panes, broken glass and doors that won\'t lock</small></span>{ic("arrow")}</a><a href="{R}leaking-window-door-repair/"><span class="sli">{ic("alert")}</span><span><b>Leaking Window &amp; Door Repair</b><small>Find where the rain gets in, and fix that part</small></span>{ic("arrow")}</a><a href="{R}window-restrictor-fitting/"><span class="sli">{ic("key")}</span><span><b>Window Restrictor Fitting</b><small>Child safety for upstairs windows</small></span>{ic("arrow")}</a><a href="{R}block-management-window-repairs/"><span class="sli">{ic("users")}</span><span><b>Repairs for Blocks of Flats</b><small>For block managers, freeholders and residents\' companies</small></span>{ic("arrow")}</a><a href="{R}care-home-window-repairs/"><span class="sli">{ic("shield")}</span><span><b>Window Repairs for Care Homes</b><small>Restrictors, hinges, handles, locks and glass</small></span>{ic("arrow")}</a><a href="{R}trickle-vent-fitting/"><span class="sli">{ic("window")}</span><span><b>Trickle Vent Fitting</b><small>Fresh air vents added to the windows you already have</small></span>{ic("arrow")}</a>' if g == "Glass & repairs" else "") + "</div>"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Services", "services/")])}
 <h1>Our services</h1><p class="lead">uPVC and aluminium windows, doors, conservatories, roof lanterns, glass replacement and repairs — supplied, installed and repaired across London.</p></div></section>
<section><div class="wrap"><div class="slists">{secs}</div></div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>Four simple steps</h2></div></div>{steps_html()}</div></section>
{cta_band(R)}'''
    page("services/", f"Double Glazing Services London | {BRAND}",
         "uPVC and aluminium windows, French, patio, bi-fold and sliding doors, conservatories, roof lanterns, misted glass replacement and repairs across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Services", "services/")])], priority="0.9")
    for s in SERVICES:
        build_service(s)

def energy_block():
    return '''<div class="box energy" style="margin-top:2rem">
<h3>How much warmer will my home be?</h3>
<p style="color:var(--ink-2);margin-bottom:1.2rem">Heat escapes through glass. The bars show how fast — shorter is warmer.</p>
<div class="ebar"><span>Single glazing</span><div class="tr"><div class="fl" style="--w:100%">4.8</div></div></div>
<div class="ebar"><span>Older double glazing</span><div class="tr"><div class="fl" style="--w:58%">2.8</div></div></div>
<div class="ebar best"><span>New windows today</span><div class="tr"><div class="fl" style="--w:29%">1.4</div></div></div>
<p style="color:var(--ink-2);font-size:.93rem;margin-top:1rem">In plain English: a new window built to today's Building Regulations lets heat escape about <strong>three times more slowly</strong> than single glazing. The Energy Saving Trust estimates that replacing single glazing with A-rated double glazing in a typical semi-detached home in Great Britain saves around <strong>£85 a year</strong> on energy bills.</p>
<p style="font-size:.8rem;color:var(--mute);margin-top:.6rem">Figures are typical U-values in W/m²K (lower is better). Sources: <a href="https://energysavingtrust.org.uk/advice/windows-and-doors/" rel="noopener">Energy Saving Trust</a>; Approved Document L (England, 2021).</p>
</div>'''

def rating_badges(extra_cls=""):
    _g = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "google"), "")
    _mjq = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "myjobquote"), "")
    _gd = next((p for p in REVIEW_PLATFORMS if p["key"] == "google"), {})
    _gt = f'{esc(str(_gd["score"]))} on Google · {_gd["count"]} reviews' if _gd.get("score") and _gd.get("count") else "5-star reviews on Google"
    _gp = f'{GOOGLE_G}<span class="st" aria-hidden="true">★★★★★</span><b>{_gt}</b>'
    _mp = '<span class="st" aria-hidden="true">★★★★★</span><b>5-star reviews on MyJobQuote</b>'
    return (f'<div class="g-ratings{extra_cls}">'
            + (f'<a class="g-rating" href="{_g}" target="_blank" rel="noopener">{_gp}</a>' if _g else f'<span class="g-rating">{_gp}</span>')
            + (f'<a class="g-rating" href="{_mjq}" target="_blank" rel="noopener">{_mp}</a>' if _mjq else f'<span class="g-rating">{_mp}</span>')
            + '</div>')

# Short pointer to the sofa page on related service pages: (heading, text, link text). Each one is worded differently.
SOFA_NOTES = {
 "french-doors": ("Sofa won't fit through the French doors?", "If one of the door panels can come out safely, that may give your movers the room they need. We remove it, they bring the sofa in, and we refit it.", "See how it works"),
 "patio-doors": ("Large sofa on its way?", "A sliding panel or a nearby window can sometimes be taken out for the delivery and put back on the same visit.", "Sofa delivery help"),
 "patio-door-repair": ("Moving a sofa in through the garden?", "Send us a photo of the doors and the sofa's size. We will tell you if taking a door panel out would give enough space.", "Ask about sofa access"),
 "window-door-repairs": ("Sofa stuck outside?", "We can take the glass out of a suitable ground-floor window so your movers can bring it in, then refit the glass. From £150.", "Sofa won't fit through the door"),
 "double-glazed-glass-replacement": ("Need the glass out for a delivery?", "When a sofa will not go through the front door, we can remove and refit the glass in one ground-floor window.", "Window glass removal for sofas"),
}

# Keyword-bearing H2s per service: (what we offer, why, questions)
SVC_H2 = {
 "new-windows-doors": ("New windows and doors we install", "Why replace your windows and doors?", "New window and door questions"),
 "upvc-windows": ("uPVC windows we supply and fit", "Why choose uPVC windows?", "uPVC window questions"),
 "tilt-and-turn-windows": ("Tilt and turn windows we supply and fit", "Why choose tilt and turn windows?", "Tilt and turn window questions"),
 "aluminium-windows": ("Aluminium windows we supply and fit", "Why choose aluminium windows?", "Aluminium window questions"),
 "french-doors": ("French doors we supply and fit", "Why choose French doors?", "French door questions"),
 "patio-doors": ("uPVC patio doors we supply and fit", "Why choose sliding patio doors?", "Patio door questions"),
 "bifold-doors": ("Aluminium bifold doors we supply and fit", "Why choose bifold doors?", "Bifold door questions"),
 "aluminium-sliding-doors": ("Aluminium sliding doors we supply and fit", "Why choose aluminium sliding doors?", "Aluminium sliding door questions"),
 "conservatories": ("Conservatories and conservatory glass we supply and fit", "Why add a conservatory?", "Conservatory questions"),
 "roof-lanterns": ("Roof lanterns we supply and fit", "Why choose a roof lantern?", "Roof lantern questions"),
 "flat-rooflights": ("Flat rooflights we supply and fit", "Why choose a flat rooflight?", "Flat rooflight questions"),
 "misted-glass-replacement": ("Misted and blown double glazing repairs we carry out", "Why replace the glass unit and keep the frame?", "Misted double glazing questions"),
 "double-glazed-glass-replacement": ("Double glazed glass replacement we carry out", "Why replace the glass and not the window?", "Glass replacement questions"),
 "window-door-repairs": ("Double glazing repairs we carry out", "Why repair instead of replace?", "Double glazing repair questions"),
 "upvc-window-repairs": ("uPVC window repairs we carry out", "Why repair instead of replacing the window?", "Window repair questions"),
 "window-hinge-repair": ("uPVC window hinge repairs we carry out", "Why replace worn window hinges?", "Window hinge repair questions"),
 "door-lock-repair": ("uPVC door lock repairs and replacements we carry out", "Why repair the lock and keep the door?", "Door lock repair questions"),
 "emergency-glass-replacement": ("Emergency glazing we carry out", "Why call our emergency glaziers?", "Emergency glazier questions"),
 "front-doors": ("uPVC and composite front doors we supply and fit", "Why fit a new front door?", "Front door questions"),
 "patio-door-repair": ("Patio and French door repairs we carry out", "Why repair instead of replace?", "Patio and French door questions"),
 "window-handle-lock-repair": ("Window handle and lock repairs we carry out", "Why repair the handle or lock?", "Window handle and lock questions"),
 "draughty-window-seal-replacement": ("Draughty window and seal repairs we carry out", "Why replace worn window seals?", "Draughty window questions"),
 "toughened-safety-glass": ("Toughened and safety glass we supply and fit", "Why toughened safety glass?", "Toughened glass questions"),
 "door-glass-replacement": ("Door glass we replace", "Why change the glass and keep the door?", "Door glass replacement questions"),
 "cat-flap-in-glass": ("Cat flaps in glass doors and windows we fit", "Why have a glazier fit your cat flap?", "Cat flap in glass questions"),
 "door-panel-replacement": ("uPVC door panel replacements we carry out", "Why replace the panel and keep the door?", "Door panel replacement questions"),
 "upvc-door-repairs": ("uPVC door repairs we carry out", "Why repair your uPVC door?", "uPVC door repair questions"),
}

# One line under each service heading. Prices are copied from the repair price list in build_prices(): change both together.
PRICE_LINES = {
 "misted-glass-replacement": "Window units <b>£100 – £250 fitted</b>, depending on size. No call-out charge.",
 "double-glazed-glass-replacement": "Window units <b>£100 – £250 fitted</b>, depending on size. No call-out charge.",
 "emergency-glass-replacement": "<b>Same-day board-up.</b> Window units £100 – £250 fitted. No call-out charge.",
 "toughened-safety-glass": "Small toughened window unit <b>from £140 fitted</b>. No call-out charge.",
 "door-glass-replacement": "Toughened glass for a uPVC door <b>£250 – £350 fitted</b>. No call-out charge.",
 "window-hinge-repair": "One pair of window hinges <b>£150 – £250 fitted</b>. No call-out charge.",
 "window-handle-lock-repair": "New handle <b>from £60</b>, new locking mechanism <b>from £150</b>, fitted. No call-out charge.",
 "upvc-window-repairs": "Handles <b>from £60</b>, hinges <b>from £150 a pair</b>, fitted. No call-out charge.",
 "door-lock-repair": "New door gearbox <b>from £190 fitted</b>. No call-out charge.",
 "upvc-door-repairs": "New door gearbox <b>from £190 fitted</b>. No call-out charge.",
 "patio-door-repair": "Sliding door glass <b>£250 – £450</b>, bifold door glass <b>£250 – £350 a panel</b>, fitted. No call-out charge.",
 "window-door-repairs": "Handles <b>from £60</b>, hinges <b>from £150 a pair</b>, fitted. No call-out charge.",
}
FENSA_PAGES = {"new-windows-doors", "upvc-windows", "tilt-and-turn-windows", "aluminium-windows", "front-doors", "french-doors", "patio-doors", "bifold-doors", "aluminium-sliding-doors"}

def holiday_note(glass=False):
    """Holiday line: site.js shows it only until HOLIDAY_UNTIL, then it disappears by itself."""
    return (f'<p class="holiday" data-until="{HOLIDAY_UNTIL}" hidden><b>Open over Christmas and New Year, 7am to 10pm.</b>'
            + (" We can still board up broken glass the same day. New glass can take longer while suppliers are closed, so we confirm the fitting date with your quote." if glass else "") + '</p>')

def related_services(s, n=6):
    """A short list of related services, so the page does not end in 26 choices."""
    glass = "glass" if need_for(s) == "other" else need_for(s)
    same = [o for o in SERVICES if o is not s and o["slug"] != "patio-door-repair" and need_for(o) == glass]
    return ([o for o in same if o["group"] == s["group"]] + [o for o in same if o["group"] != s["group"]])[:n]

V3D_ATTR = 'data-v3d="{R}3d/misted-glass/" data-video="{R}videos/misted-glass-3d.mp4" data-poster="{R}images/misted-glass-3d-poster.webp"'
def view3d_box(R):
    """The 3D explainer (src/3d/misted-glass) at the top of the misted glass page. The picture shows at once; the 3D starts after the page has loaded. Slow phones get the video."""
    return (f'<div class="v3d-top"><div class="v3d" {V3D_ATTR.replace("{R}", R)}><button type="button" aria-label="Play the 3D view of a misted window">'
            f'{img(R, "misted-glass-3d-poster", "3D view of a misted double glazed window beside a clear one", eager=True)}<span>See it in 3D</span></button></div>'
            '<p class="v3d-note">Why glass mists up, and how we change it without changing the frame.</p></div>')
def view3d_after(R, s):
    """Straight after the 3D: his own job photo, then the same story in words."""
    return (f'<h2 style="margin-top:0">One of our own jobs, before and after</h2><figure class="svc-fig rv">{img(R, s["img"], s["alt"])}</figure>'
            '<h2>Why has my double glazing misted up?</h2><p>The edge seal around the glass wears out, damp air gets in and the drying granules inside the spacer bar fill up. The mist is then trapped between the panes, so wiping will not clear it. '
            'We unclip the beads, lift out the failed unit and fit a new one made to measure. Your frame stays in place.</p>')
def view3d_card(R, title="See what happens inside misted glass", text="A short 3D view: why it mists up, how we measure, and how the glass is changed without changing the frame."):
    """Button that opens the same 3D over the page, so the page itself stays light."""
    return (f'<div class="v3d-card rv">{img(R, "misted-glass-3d-poster", "3D view of a misted double glazed window beside a clear one")}<div><h3>{title}</h3><p>{text}</p>'
            f'<button type="button" class="btn btn-light" data-dialog {V3D_ATTR.replace("{R}", R)}>See it in 3D</button></div></div>')

def build_service(s):
    path = f"services/{s['slug']}/"
    R = "../../"
    cr = [("Home", ""), ("Services", "services/"), (s["short"], path)]
    faqs = [(q, a) for q, a in s["faqs"]]
    if s["slug"] == "door-lock-repair":
        faqs.append(("Can you repair the lock in one visit?", "An alignment issue can often be resolved on the first visit. If the gearbox needs replacing, timing depends on the make and availability of the part."))
    h2_offer, h2_why, h2_faq = SVC_H2.get(s["slug"]) or (f'{s["short"]}: what we offer', f'Why choose us for {s["short"].lower()}?', f'{s["short"]} questions')
    offer = "".join(f"<li>{fill(o, R)}</li>" for o in s["offer"])
    ben = "".join(f"<li>{b}</li>" for b in s["benefits"])
    ba = ""
    if s["slug"] == "misted-glass-replacement" and all(os.path.exists(os.path.join(SRC, "images", f"misted-{x}.webp")) for x in ("before", "after")):
        ba = f'''<h2>Misted glass — before and after</h2><div class="ba rv">{img(R, "misted-before", "Misted double glazed unit before repair")}<div class="after">{img(R, "misted-after", "Clear new sealed glass unit after repair")}</div><span class="tag" style="left:.8rem">Before</span><span class="tag" style="right:.8rem">After</span><span class="handle"></span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after"></div>'''
    emerg = ""
    if s.get("emergency"):
        emerg = f'''<div class="box navy rv" style="margin-top:2rem"><h3>{ic("alert")} Emergency glass replacement</h3><p>Broken window or door glass? We're available <strong style="color:#fff">7 days a week, 7am – 10pm</strong>. Call now and we'll make it safe and secure, and arrange the replacement glass.</p><a class="btn btn-light" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>'''
    # Misted glass is the Google Ads landing page: Google rating, speed promise, real glass reviews, late-hours note.
    rating_bar = speed_box = glass_reviews = ""
    if s["slug"] in ("misted-glass-replacement", "emergency-glass-replacement"):
        g_url = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "google"), "")
        pass
        if s["slug"] == "emergency-glass-replacement":
            speed_box = ('<ul class="speed">'
                         f'<li>{ic("check")}<span><b>Same-day board-up</b> – we make your home safe and secure today</span></li>'
                         f'<li>{ic("check")}<span><b>Measured the same day</b>, new glass fitted the next day</span></li>'
                         f'<li>{ic("check")}<span><b>WhatsApp a photo for a price</b> – {PHONE_DISPLAY}</span></li></ul>')
        else:
            speed_box = ('<ul class="speed">'
                     f'<li>{ic("check")}<span><b>Free survey, usually the next day</b> – or a price from your photos</span></li>'
                     f'<li>{ic("check")}<span><b>New units made to measure</b>, fitted in a single visit</span></li>'
                     f'<li>{ic("check")}<span><b>WhatsApp photos any time</b> – late messages answered by 8am</span></li></ul>')
        gr = [r for r in GOOGLE_GLASS_REVIEWS if r.get("text")]
        if gr:
            cards = "".join(f'<figure class="quote-card rv">{stars(5)}<blockquote>“{esc(r["text"])}”</blockquote><footer><b>{esc(r["name"])}</b><span>Google review</span></footer></figure>' for r in gr)
            glass_reviews = f'<h2>What customers say about our glass work</h2><div class="quotes">{cards}</div><p><a class="link" href="{g_url}" target="_blank" rel="noopener">Read all our Google reviews {ic("arrow")}</a></p>'
    rating_bar = ""
    repair_slugs = {"misted-glass-replacement", "double-glazed-glass-replacement", "window-door-repairs", "window-hinge-repair", "door-lock-repair", "emergency-glass-replacement"}
    glass_slugs = {"misted-glass-replacement", "double-glazed-glass-replacement", "emergency-glass-replacement"}
    repair = s["slug"] in repair_slugs or bool(s.get("repair"))
    prices_link = f'<p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p>' if repair else ""
    guarantee_heading = "Repair Guarantee" if repair else "10-Year Frame Guarantee"
    guarantee_text = ("Replacement glass – 10 years" if (s["slug"] in glass_slugs or s.get("glass")) else "Replacement parts fitted during repairs – 5 years. Replacement glass – 10 years.") if repair else "Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years."
    guarantee_items = (f"<li>{guarantee_text}</li>" if repair else "<li>Frames – 10 years</li><li>Glass – 10 years</li><li>Locking mechanisms – 5 years</li>")
    service_steps = steps_html()
    if repair:
        service_steps = service_steps.replace("Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years.", guarantee_text)
    fensa_note = f'<p>FENSA certification available through our registered partner, where applicable. <a href="{R}blog/do-i-need-a-fensa-certificate/">Learn more about certification.</a></p>' if s["slug"] in FENSA_PAGES else ""
    video_html = ""
    fg = s.get("figure")
    if fg:
        video_html += (f'<h2>{esc(fg["title"])}</h2><figure class="svc-fig rv">{img(R, fg["img"], fg["alt"])}'
                       f'<figcaption>{esc(fg["caption"])}</figcaption></figure>' if fg.get("img")
                       else f'<h2>{esc(fg["title"])}</h2><p>{esc(fg["caption"])}</p>')
    v = s.get("video")
    if v and v.get("voice"):  # spoken video: sound on, no loop, words written out below it
        words = "".join(f"<p>{esc(p)}</p>" for p in v.get("transcript", []))
        video_html += (f'<h2>{esc(v["title"])}</h2><figure class="svc-video rv"><video controls playsinline preload="none" '
                       f'poster="{R}images/{v["poster"]}.webp" width="540" height="960"><source src="{R}{v["src"]}" type="video/mp4"></video>'
                       f'<figcaption>{esc(v["caption"])}</figcaption></figure>'
                       + (f'<details class="svc-words"><summary>Read what is said in the video</summary>{words}</details>' if words else ""))
    elif v:
        video_html = (f'<h2>{esc(v["title"])}</h2><figure class="svc-video rv"><video controls muted loop playsinline preload="none" '
                      f'poster="{R}images/{v["poster"]}.webp" width="540" height="960"><source src="{R}{v["src"]}" type="video/mp4"></video>'
                      f'<figcaption>{esc(v["caption"])}</figcaption></figure>')
    side = f'''<aside class="side">
 <div class="box navy"><h3>Free, no-obligation quote</h3><p>Send photos and rough sizes and we'll get back to you.</p><a class="btn btn-light" href="{R}contact/?service={s['slug']}">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>{guarantee_heading}</h3><ul class="ticks prose" style="margin:0">{guarantee_items}<li>Fully insured</li><li>Free, no-obligation quotes</li></ul></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p>{'<p style="color:var(--ink-2);margin-top:.4rem">WhatsApp photos any time – late messages are answered by 8am.</p>' if speed_box else ""}<a class="link" href="tel:{PHONE_TEL}" style="margin-top:.6rem">{ic("phone")}{PHONE_DISPLAY}</a></div>
</aside>'''
    if v and v.get("hero"):
        video_html = video_html.replace(video_html, "") if False else ""
        hero_media = (f'<div class="phero-img tall"><video autoplay muted loop playsinline preload="metadata" '
                      f'poster="{R}images/{v["poster"]}.webp" width="540" height="960" aria-label="{esc(v["title"])}">'
                      f'<source src="{R}{v["src"]}" type="video/mp4"></video></div>')
    else:
        hero_media = f'<div class="{phero_cls(s["img"])}">{img(R, s["img"], s["alt"], eager=True)}</div>'
        if s.get("img_caption"):
            hero_media = f'<div>{hero_media}<p style="font-size:.86rem;color:var(--ink-2);margin-top:.5rem;text-align:center">{esc(s["img_caption"])}</p></div>'
    if s["slug"] == "misted-glass-replacement": hero_media = view3d_box(R)
    styles_html = panel_styles_section(R) if s.get("panel_styles") else ""
    sofa_html = ""
    if s["slug"] in SOFA_NOTES:
        sh, st, sl = SOFA_NOTES[s["slug"]]
        sofa_html = f'<h2>{esc(sh)}</h2><p>{esc(st)} <a href="{R}sofa-wont-fit-through-door/">{esc(sl)}</a>.</p>'
    body = f'''<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>{esc(s.get("h1") or s["name"])}</h1><p class="price-line">{PRICE_LINES.get(s["slug"], "Free quote and no call-out charge.")}</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo for a price</a><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
  <p class="phero-form"><a href="{R}contact/?service={s['slug']}">Or use our quote form {ic("arrow")}</a></p>{holiday_note(need_for(s) == "glass")}{speed_box}<p class="lead">{s["intro"]}</p></div>
 {hero_media}
</div></section>
<section><div class="wrap two">
 <div class="prose">
  {view3d_after(R, s) if s['slug'] == 'misted-glass-replacement' else ''}{repair_estimate(s["slug"], R) or prices_link}{video_html}<h2>{h2_offer}</h2><ul class="ticks">{offer}</ul>
  <h2>{h2_why}</h2><ul class="ticks">{ben}</ul>{view3d_card(R, 'Misted glass? See what has happened') if s['slug'] == 'window-door-repairs' else ''}{fensa_note}{s.get("extra", "")}
  {energy_block() if s.get("energy") else ""}{before_after(R, s["slug"], "Before &amp; After", wrap=False)}{glass_reviews}{emerg}{sofa_html}
  <h2>{h2_faq}</h2>{faq_html(faqs, R)}
 </div>
 {side}
</div></section>{styles_html}
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>From photo to fitted</h2></div></div>{service_steps}</div></section>
<section><div class="wrap"><p class="kicker">Related services</p><div class="pills">{"".join(f'<a href="{R}services/{o["slug"]}/">{esc(o["name"])} {ic("arrow")}</a>' for o in related_services(s))}<a href="{R}services/">All services {ic("arrow")}</a></div></div></section>
{cta_band(R, s["slug"])}'''
    schema = [crumbs_schema(cr), faq_schema(faqs),
              {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
               "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}]
    if v:
        schema.append({"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["caption"],
                       "thumbnailUrl": DOMAIN + "/images/" + v["poster"] + ".webp", "contentUrl": DOMAIN + "/" + v["src"],
                       "uploadDate": v.get("date", "2026-12-20"), "duration": v.get("duration", "PT13S"),
                       **({"transcript": " ".join(v["transcript"])} if v.get("transcript") else {})})
    if s["slug"] == "misted-glass-replacement":
        schema.append({"@context": "https://schema.org", "@type": "VideoObject", "name": "Why double glazing mists up and how the glass is replaced (3D)",
                       "description": "A 3D view of a misted double glazed window: what is inside the glass, how the edge seal fails, how the glass is measured, and how a new sealed unit is fitted in the same frame.",
                       "thumbnailUrl": DOMAIN + "/images/misted-glass-3d-poster.webp", "contentUrl": DOMAIN + "/videos/misted-glass-3d.mp4", "uploadDate": "2026-12-25T20:00:00+00:00", "duration": "PT55S"})
    page(path, s["title"], s["desc"], body, schema=schema, og=s["img"], priority="0.9", scripts=("view3d.js?v=3",) if s["slug"] in ("misted-glass-replacement", "window-door-repairs") else ())

def build_areas():
    R = "../"
    chips = ""
    for r in REGIONS:
        chips += f'<h3 style="margin:1.6rem 0 .7rem"><a href="{R}areas/{r["slug"]}/" class="link">{r["name"]} {ic("arrow")}</a></h3><div class="chips">' + "".join(f'<a href="{R}areas/{r["slug"]}/">{p}</a>' for p in r["postcodes"]) + "</div>"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Areas we cover", "areas/")])}
 <h1>Areas we cover</h1><p class="lead">We supply, fit and repair windows and doors across <strong>all of London</strong> — North, East, South, West and Central — from our base in <a href="{R}double-glazing-ilford/">Ilford</a>.</p></div></section>
<section><div class="wrap areas-grid"><div>{region_cards(R)}</div><div>{london_map(R)}</div></div></section>
<section><div class="wrap"><h2>Surrounding areas</h2><p class="lead" style="margin-top:.8rem">We also cover nearby Essex and Kent: {", ".join(SURROUNDING)}.</p></div></section>
<section><div class="wrap"><h2>Windows and doors in Havering</h2><div class="chips"><a href="{R}double-glazing-romford/">Romford</a><a href="{R}double-glazing-hornchurch/">Hornchurch</a><a href="{R}double-glazing-upminster/">Upminster</a></div><h2 style="margin-top:1.6rem">Local double glazing pages</h2><div class="chips"><a href="{R}double-glazing-ilford/">Ilford</a>{"".join(f'<a href="{R}double-glazing-{t["slug"]}/">{t["name"]}</a>' for t in TOWNS)}</div><h2 style="margin-top:1.6rem">Local window repair services</h2><p>{" · ".join(f'<a href="{R}{p}">{n}</a>' for n, p in LOCAL_LINKS)}</p></div></section>
<section class="tint"><div class="wrap"><p class="kicker">Postcodes</p><h2>Find your postcode</h2><p class="lead" style="margin-top:.8rem">Not listed? We very likely still cover you — just <a href="{R}contact/">ask</a>.</p>{chips}</div></section>
{cta_band(R)}'''
    page("areas/", f"Areas We Cover — All of London | {BRAND}",
         "Windows, doors and glazing across all of London: North, East, South, West and Central London, including E, IG and RM postcodes. Based in Ilford.",
         body, schema=[crumbs_schema([("Home", ""), ("Areas we cover", "areas/")])], priority="0.8")
    for r in REGIONS:
        path = f"areas/{r['slug']}/"; R2 = "../../"
        cr = [("Home", ""), ("Areas", "areas/"), (r["name"], path)]
        pcs = "".join(f'<a href="{R2}contact/?postcode={p}">{p}</a>' for p in r["postcodes"])
        svc = "".join(f'<li><a href="{R2}services/{s["slug"]}/">{esc(s["name"])}</a> in {r["name"]}</li>' for s in SERVICES)
        others = " · ".join(f'<a href="{R2}areas/{o["slug"]}/">{o["name"]}</a>' for o in REGIONS if o is not r)
        body = f'''<section class="phero"><div class="wrap">{crumbs_html(R2, cr)}
 <h1>Windows, doors &amp; double glazing in {r["name"]}</h1><p class="lead">{r["intro"]}</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R2}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Our services in {r["name"]}</h2><ul class="ticks">{svc}</ul>
  <h2>Places we cover</h2><p>{", ".join(place_link(R2, p) for p in r["places"])} — and everywhere in between.</p>
  <h2>Postcodes</h2><p>Tap your postcode to start a quote.</p><div class="chips">{pcs}</div>
  <h2>Other areas</h2><p>{others}</p>
 </div>
 <aside class="side"><div class="box navy"><h3>Free quote in {r["name"]}</h3><p>Send photos and rough sizes — we'll reply during opening hours.</p><a class="btn btn-light" href="{R2}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><p style="color:var(--ink-2);margin-top:.6rem">Glass replacement and repairs 7 days a week, 7am – 10pm.</p></div></aside>
</div></section>
{cta_band(R2)}'''
        page(path, f"Double Glazing {r['name']} | {BRAND}",
             f"Double glazing, windows, doors, glass replacement and repairs in {r['name']}: {', '.join(r['places'][:3])} and nearby. Free quotes: {PHONE_DISPLAY}.",
             body, schema=[crumbs_schema(cr), {"@context": "https://schema.org", "@type": "Service", "name": f"Windows and doors in {r['name']}", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": r["name"]}}], priority="0.8")

def build_ilford():
    path = "double-glazing-ilford/"; R = "../"
    cr = [("Home", ""), ("Areas", "areas/"), ("Double glazing Ilford", path)]
    places = ["Ilford town centre", "Seven Kings", "Goodmayes", "Newbury Park", "Gants Hill", "Barkingside", "Cranbrook", "Loxford", "Clementswood", "Redbridge", "Clayhall", "Hainault", "Chadwell Heath", "Wanstead"]
    pcs = ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6", "IG7", "IG8", "IG11", "RM6", "E11", "E12"]
    chips = "".join(f'<a href="{R}contact/?postcode={p}">{p}</a>' for p in pcs)
    install = [("uPVC windows", "upvc-windows", "casement and bay windows in white, anthracite grey, black and woodgrain finishes. <a href=\"../upvc-windows-ilford/\">New uPVC windows in Ilford</a>"),
               ("Aluminium windows", "aluminium-windows", "slim frames with more glass"),
               ("Tilt and turn windows", "tilt-and-turn-windows", "tilt in for air, turn in to clean, useful in flats"),
               ("French doors", "french-doors", "with side panels where the opening is wide"),
               ("Patio doors", "patio-doors", "uPVC sliding doors"),
               ("Aluminium bifold doors", "bifold-doors", "2 to 6 panels"),
               ("Aluminium sliding doors", "aluminium-sliding-doors", "large panes for extensions"),
               ("uPVC and composite front doors", "front-doors", "with multi-point locking"),
               ("Roof lanterns", "roof-lanterns", "for flat-roof extensions"),
               ("Flat rooflights", "flat-rooflights", "frameless glass on a flat roof"),
               ("Conservatories", "conservatories", "new uPVC conservatories and replacement glass")]
    inst = "".join(f'<li><a href="{R}services/{sl}/">{n}</a>: {d}</li>' for n, sl, d in install)
    faqs = [("How much does double glazing cost in Ilford?", "Every window and door is made to measure, so the price depends on the sizes, the style, the colour and the glass. The survey and the written quote are free, and you can send photos and rough sizes on WhatsApp for an estimate first."),
            ("Is it worth replacing 20 or 25-year-old double glazing?", "Not always. If the frames are still straight and solid, new glass units, hinges and locks often make more sense than new windows, and we will tell you if that is the case. If the frames are warped, discoloured or leaking, replacement is the better long-term buy. See <a href=\"{R}double-glazing-repairs-ilford/\">double glazing repairs in Ilford</a>."),
            ("How long does it take to fit new windows?", "As a guide, a single window takes a few hours and a typical house is often done in one to two days. We confirm the timing with your quote."),
            ("Do I need planning permission for new windows in Ilford?", "Replacing windows like for like in a house does not normally need planning permission. Flats, listed buildings and homes in a conservation area can be different, so check with Redbridge Council or your freeholder first. New windows also have to meet Building Regulations: see our <a href=\"{R}blog/do-i-need-a-fensa-certificate/\">FENSA guide</a>."),
            ("uPVC or aluminium windows?", "uPVC is warm, low-maintenance and usually costs less, which is why most Ilford homes have it. Aluminium has slimmer frames and suits large openings and modern extensions. We fit both and will price both if you are undecided."),
            ("Can you replace just the misted glass?", "Yes. If the frame is sound we replace only the sealed glass unit. See <a href=\"{R}misted-double-glazing-repairs-ilford/\">misted double glazing repairs in Ilford</a>.")]
    ba = before_after(R, "new-windows-doors", "Before and after: new windows and doors", wrap=False, limit=3)
    if ba: ba += f'<p style="font-size:.9rem;color:var(--ink-2)">Examples of our installations. We do not publish customers\' addresses. See more <a href="{R}our-work/">recent work</a>.</p>'
    g_url = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "google"), "")
    body = f'''<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}
 <h1>Double glazing in Ilford</h1><p class="lead">We are a local double glazing company based on {ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]}. We supply and fit uPVC and aluminium windows and doors, replace misted and broken glass, and repair windows and doors across Ilford, Seven Kings, Goodmayes, Gants Hill and Newbury Park.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp</a></div></div>
 <div class="{phero_cls("upvc-green-bay-windows-french-doors")}">{img(R, "upvc-green-bay-windows-french-doors", "Green uPVC bay windows and French doors fitted by Sam Double Glazing Ltd", eager=True)}</div>
</div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Local double glazing, from people who live and work here</h2>
  <p>Ilford has every kind of home, from Victorian and Edwardian terraces around Seven Kings and Goodmayes to 1930s semis in Gants Hill and Newbury Park, and newer flats near the town centre. We supply, fit and repair uPVC and aluminium windows and doors to suit each of them, and we often just replace the sealed glass unit when the frame is still in good condition.</p>
  <p>Terraced houses here usually have a ground-floor bay and tall, narrow openings upstairs, so the windows have to be made to those sizes rather than picked from a standard range. Many 1930s semis have curved or square bays and a glazed front door with side panels. In flats, tilt and turn windows are often the practical choice because they can be cleaned from inside. Whatever the house, we measure every opening ourselves before anything is ordered.</p>
  <h2>New windows and doors we fit in Ilford</h2><ul class="ticks">{inst}</ul>
  <p>Not sure what you want yet? Try the <a href="{R}design-your-window/">3D configurator</a> to see styles and colours, or browse our <a href="{R}door-styles/">uPVC door styles</a> and <a href="{R}composite-door-styles/">composite door styles</a>.</p>
  <h2>How a new installation works</h2>
  <ol><li><strong>Free survey.</strong> We visit, usually the next day, measure every opening and talk through styles, colours and glass.</li>
  <li><strong>Written quote.</strong> A clear price with no obligation.</li>
  <li><strong>Made to measure.</strong> Your windows and doors are manufactured to the survey sizes. We confirm the lead time with the quote.</li>
  <li><strong>Fitted by us.</strong> Old frames are taken out and removed, the new ones are fitted and sealed, and we clear up before we leave.</li></ol>
  <h2>FENSA, guarantee and insurance</h2>
  <p>Replacement windows have to comply with Building Regulations. FENSA certification is available through our registered partner on supply-and-install window replacements, where applicable. <a href="{R}blog/do-i-need-a-fensa-certificate/">Learn more about certification.</a></p>
  <p>New windows and doors carry our guarantee: frames 10 years, glass 10 years and locking mechanisms 5 years. We are fully insured, and every quote is free with no obligation.</p>
  <h2>Double glazing repairs and glass replacement in Ilford</h2>
  <p>You may not need new windows at all. Misted double glazing means the seal on the glass unit has failed, and in most cases we make a new unit to size and fit it into your existing frame, which costs far less than a new window. Hinges, handles, locks and dropped doors can be repaired too.</p>
  <ul class="ticks"><li><a href="{R}double-glazing-repairs-ilford/">Double glazing repairs in Ilford</a>: hinges, handles, locks and dropped doors</li>
  <li><a href="{R}misted-double-glazing-repairs-ilford/">Misted double glazing repairs in Ilford</a>: blown units replaced, frame kept</li>
  <li><a href="{R}broken-glass-replacement-ilford/">Broken glass replacement in Ilford</a>: new glass in your existing frame</li>
  <li><a href="{R}emergency-glazier-east-london/">Emergency glazier</a>: broken glass boarded up the same day</li>
  <li><a href="{R}cat-flap-fitter-east-london/">Cat flap fitter</a>: cat flaps in glass doors and windows</li></ul>
  <p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p>
  {ba}
  <h2>What customers say</h2><div class="quotes">{review_cards([0, 1])}</div><p><a class="link" href="{g_url}" target="_blank" rel="noopener">Read all our Google reviews {ic("arrow")}</a></p>
  <h2>Places we cover around Ilford</h2><p>{", ".join(places)} — and the rest of <a href="{R}areas/east-london/">East London</a> and <a href="{R}areas/">all of London</a>.</p>
  <h2>Postcodes</h2><p>Tap your postcode to start a quote.</p><div class="chips">{chips}</div>
  <h2>Double glazing questions from Ilford customers</h2>{faq_html(faqs, R)}
 </div>
 <aside class="side"><div class="box navy"><h3>Free quote in Ilford</h3><p>Send a few photos and rough sizes — we'll reply during opening hours.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Find us</h3><p style="color:var(--ink-2)">{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</p><p style="color:var(--ink-2);margin-top:.6rem">{HOURS_TEXT}</p></div>
 <div class="box"><h3>Our guarantee</h3><ul class="ticks prose" style="margin:0"><li>Frames – 10 years</li><li>Glass – 10 years</li><li>Locking mechanisms – 5 years</li><li>Fully insured</li></ul></div></aside>
</div></section>
{cta_band(R)}'''
    page(path, f"Double Glazing Ilford | uPVC & Aluminium Windows & Doors | {BRAND}",
         f"Double glazing in Ilford from a local firm on Thornton Road: uPVC and aluminium windows and doors, misted glass and repairs. Free quotes: {PHONE_DISPLAY}.",
         body, schema=[business_schema(), crumbs_schema(cr), faq_schema(faqs), {"@context": "https://schema.org", "@type": "Service", "name": "Double glazing in Ilford", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "Ilford"}, "url": DOMAIN + "/" + path}], priority="0.9")

TOWN_PLACE = {"Ilford": "double-glazing-ilford/", "Romford": "double-glazing-romford/", "Barking": "double-glazing-barking-dagenham/",
              "Dagenham": "double-glazing-barking-dagenham/", "Walthamstow": "double-glazing-walthamstow/",
              "Woodford": "double-glazing-woodford-wanstead/", "Wanstead": "double-glazing-woodford-wanstead/",
              "Stratford": "double-glazing-stratford-newham/", "Bethnal Green": "double-glazing-bethnal-green-tower-hamlets/",
              "East Ham": "double-glazing-east-ham-manor-park/", "Manor Park": "double-glazing-east-ham-manor-park/",
              "Leyton": "double-glazing-leyton-leytonstone/", "Leytonstone": "double-glazing-leyton-leytonstone/",
              "Chadwell Heath": "double-glazing-chadwell-heath-goodmayes/", "Goodmayes": "double-glazing-chadwell-heath-goodmayes/", "Seven Kings": "double-glazing-chadwell-heath-goodmayes/",
              "Gants Hill": "double-glazing-gants-hill-barkingside/", "Barkingside": "double-glazing-gants-hill-barkingside/",
              "Chingford": "double-glazing-chingford/", "Enfield": "double-glazing-enfield/", "Bexleyheath": "double-glazing-dartford-bexleyheath/",
              "Hornchurch": "double-glazing-hornchurch/", "Elm Park": "double-glazing-repairs-elm-park/", "Upminster": "double-glazing-upminster/", "Lewisham": "double-glazing-lewisham/"}
def place_link(R, p):
    return f'<a href="{R}{TOWN_PLACE[p]}">{p}</a>' if p in TOWN_PLACE else p

def build_towns():
    R = "../"
    for t in TOWNS:
        path = f"double-glazing-{t['slug']}/"
        region = next((r for r in REGIONS if r["slug"] == t.get("region")), None)
        region_tail = f' — and the rest of <a href="{R}areas/{region["slug"]}/">{region["name"]}</a>.' if region else f' — and the surrounding area. See <a href="{R}areas/">all the areas we cover</a>.'
        homes_html = t["homes"] if t.get("homes_html") else esc(t["homes"])
        cr = [("Home", ""), ("Areas", "areas/"), (f"Double glazing {t['name']}", path)]
        chips = "".join(f'<a href="{R}contact/?postcode={p}">{p}</a>' for p in t["postcodes"])
        svc = "".join(f'<li><a href="{R}services/{x["slug"]}/">{esc(x["name"])}</a></li>' for x in SERVICES)
        romford = t["slug"] == "romford"
        title = t["title"] if t.get("title") else f"Double Glazing Romford | Windows, Doors & Repairs | {BRAND}" if romford else f"Double Glazing {t['name']} | Windows & Doors | {BRAND}"
        heading = f"Double glazing in {t['name']}"
        near = set(t["near"]) if t.get("near") else None
        links = [f'<a href="{R}double-glazing-ilford/">Ilford</a>'] + [f'<a href="{R}double-glazing-{o["slug"]}/">{o["name"]}</a>' for o in TOWNS if o is not t and ((o["slug"] in near) if near else (not romford or o["slug"] in {"hornchurch", "upminster", "barking-dagenham"}))]
        if romford:
            links.append("Chadwell Heath")
        nearby = " · ".join(links)
        faqs = [(f"Do you cover {t['name']}?", f"Yes. We are based in Ilford and cover {t['name']} and nearby areas including {', '.join(t['places'][:5])}, plus postcodes {', '.join(t['postcodes'])}."),
                (f"Can you replace misted glass in {t['name']} without a new window?", "Usually, yes. If the frame is in good condition we make a new sealed glass unit to size and fit it into your existing frame, which costs far less than a new window."),
                ("Do you charge for quotes or call-outs?", "No. Quotes are free with no obligation. Send a few photos and rough sizes on WhatsApp or through the quote form and we will price the job."),
                ("What guarantee do you give?", "New windows and doors: frames 10 years, glass 10 years, locking mechanisms 5 years. We are fully insured.")] + t.get("extra_faqs", [])
        town_ba = ""
        if t.get("ba_titles"):
            jobs = {it["title"]: it for it in ba_items()}
            town_ba = (f'<h2>A job we did in {esc(t["name"])}</h2>' + ba_cards(R, [jobs[x] for x in t["ba_titles"]])
                       + f'<p style="margin-top:1rem">See more <a href="{R}services/french-doors/">French doors</a> and <a href="{R}our-work/">recent work</a>.</p>')
        body = f"""<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>{esc(heading)}</h1><p class="lead">{esc(t["lead"])}</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Windows and doors for {esc(t["name"])} homes</h2><p>{homes_html}</p>{town_ba}{fill(t.get("extra", ""), R)}{'<p>Live in Elm Park? See <a href="../double-glazing-repairs-elm-park/">double glazing repairs in Elm Park</a>.</p>' if t["slug"] == "hornchurch" else ""}
  <h2>What we do in {esc(t["name"])}</h2><ul class="ticks">{svc}</ul>
  <p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p><h2>Misted or broken glass?</h2><p>Misted double glazing means the seal on the glass unit has failed. In most cases we fit a new sealed unit into your existing frame. See <a href="{R}services/misted-glass-replacement/">misted glass replacement</a>.</p>
  {'<p>Need a repair rather than new windows? See our <a href="../window-repairs-dagenham/">window repairs in Dagenham</a> page.</p>' if t["slug"] == "barking-dagenham" else ""}{'<h2>Window and door repairs in Romford</h2><p>Dropped door, faulty lock, worn hinge or misted unit? Repairs now have their own page: <a href="../double-glazing-repairs-romford/">double glazing repairs in Romford</a>. If glass has been broken, see our <a href="../emergency-glazier-east-london/">emergency glazier</a> page.</p>' if romford else ""}
  <h2>Landlords and letting agents</h2><p>We price from photos with no call-out charge, can deal with tenants directly, and send before and after photos when the job is done. Read <a href="{R}blog/landlords-epc-c-2030-windows/">EPC C by 2030: what landlords need to know</a>.</p>
  <h2>Places we cover</h2><p>{", ".join(t["places"])}{region_tail}</p>
  <h2>Postcodes</h2><p>Tap your postcode to start a quote.</p><div class="chips">{chips}</div>
  <h2>Double glazing questions in {esc(t["name"])}</h2>{faq_html(faqs, R)}
  <h2>Nearby</h2><p>{nearby}</p>
 </div>
 <aside class="side"><div class="box navy"><h3>Free quote in {esc(t["name"])}</h3><p>Send a few photos and rough sizes — we'll reply during opening hours.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Based nearby</h3><p style="color:var(--ink-2)">{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</p><p style="color:var(--ink-2);margin-top:.6rem">{HOURS_TEXT}</p></div></aside>
</div></section>
{cta_band(R)}"""
        page(path, title,
             f"Double glazing, windows, doors and misted glass replacement in {t['name']} ({', '.join(t['postcodes'][:3])}). Ilford-based. Free quotes: {PHONE_DISPLAY}.",
             body, schema=[crumbs_schema(cr), faq_schema(faqs),
                           {"@context": "https://schema.org", "@type": "Service", "name": f"Double glazing in {t['name']}", "provider": {"@id": BIZ_ID},
                            "areaServed": [{"@type": "Place", "name": p} for p in t["places"]]}], priority="0.8")

def review_cards(idx):
    gr = [GOOGLE_GLASS_REVIEWS[i] for i in idx if i < len(GOOGLE_GLASS_REVIEWS)]
    return "".join(f'<figure class="quote-card rv">{stars(5)}<blockquote>“{esc(r["text"])}”</blockquote><footer><b>{esc(r["name"])}</b><span>Google review</span></footer></figure>' for r in gr)

def build_landings():
    """Local landing pages defined in landing.py."""
    from urllib.parse import quote
    R = "../"
    g_url = next((p["url"] for p in REVIEW_PLATFORMS if p["key"] == "google"), "")
    for L in LANDINGS:
        path = L["path"]
        cr = [("Home", "")] + [(n, p or path) for n, p in L["crumbs"]]
        wa = f"https://wa.me/{WHATSAPP}?text={quote(L['wa'])}"
        speed = '<ul class="speed">' + "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in L["speed"]) + "</ul>"
        call = f'<a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a>'
        wab = f'<a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a>'
        cap = f'<p style="font-size:.86rem;color:var(--ink-2);margin-top:.5rem;text-align:center">{esc(L["img_caption"])}</p>' if L.get("img_caption") else ""
        ba = ""
        if L.get("ba_titles"):
            jobs = {it["title"]: it for it in ba_items()}
            ba = (f'<div class="ctitle"><h2>{esc(L["ba_h2"])}</h2><p>{esc(L["ba_note"])} Tap a photo to enlarge it.</p></div>' + ba_cards(R, [jobs[t] for t in L["ba_titles"]])
                  + (f'<h2>More windows and doors we have fitted</h2>{work_grid(R, L["gallery"])}' if L.get("gallery") else "")
                  + f'<p style="margin-top:1.2rem"><a class="link" href="{R}our-work/">See more recent work {ic("arrow")}</a></p>')
        if L.get("ba"):
            inner = before_after(R, L["ba"], esc(L.get("ba_h2") or "Before and after: our repair work"), wrap=False, limit=3)
            if inner: ba = inner + f'<p style="font-size:.9rem;color:var(--ink-2)">{esc(L["ba_note"])} See more <a href="{R}our-work/">recent work</a>.</p>'
        revs = ""
        if L.get("reviews"):
            revs = f'<h2>What customers say</h2><div class="quotes">{review_cards(L["reviews"])}</div><p><a class="link" href="{g_url}" target="_blank" rel="noopener">Read all our Google reviews {ic("arrow")}</a> · <a href="{R}reviews/">Reviews page</a></p>'
        chips = "".join(f'<a href="{R}contact/?postcode={p}">{p}</a>' for p in L["postcodes"])
        v = L.get("video"); vid = ""
        if v:
            vid = (f'<h2>{esc(v["title"])}</h2><figure class="svc-video rv"><video controls muted loop playsinline preload="none" '
                   f'poster="{R}images/{v["poster"]}.webp" width="540" height="960"><source src="{R}{v["src"]}" type="video/mp4"></video>'
                   f'<figcaption>{esc(v["caption"])}</figcaption></figure>')
        related = "".join(f'<li><a href="{R}{p}">{esc(n)}</a></li>' for n, p in L["related"])
        side = L.get("side") or {"title": "Repair guarantee", "items": ["Replacement glass – 10 years", "Parts fitted during repairs – 5 years", "Public liability insured", "Free, no-obligation quotes"]}
        body = f"""<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>{esc(L["h1"])}</h1>
  <div class="btn-row phero-cta">{call + wab if L.get("call_first") else wab + call}</div>
  <p class="phero-form"><a href="{R}contact/{"?need=" + L["need"] if L.get("need") else ""}">Or use our quote form {ic("arrow")}</a></p>{holiday_note(L.get("need") == "glass")}{speed}<p class="lead">{esc(L["lead"])}</p></div>
 <div><div class="{"phero-img tall" if L.get("tall") else phero_cls(L["img"])}">{img(R, L["img"], L["alt"], eager=True)}</div>{cap}</div>
</div></section>
<section><div class="wrap two">
 <div class="prose">
  {vid}{L["sections"]}
  {ba}{revs}
  <h2>{esc(L["area_h2"])}</h2><p>{L["area_text"]}</p><p>Tap your postcode to start a quote.</p><div class="chips">{chips}</div>
  <h2>{esc(L["faq_h2"])}</h2>{faq_html(L["faqs"], R)}
  <h2>Related pages</h2><ul>{related}</ul>
 </div>
 <aside class="side">
  <div class="box navy"><h3>Free quote, no call-out charge</h3><p>Send a photo and your postcode and we will come back with a price.</p><a class="btn btn-light" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a></div>
  <div class="box"><h3>{side["title"]}</h3><ul class="ticks prose" style="margin:0">{"".join(f"<li>{x}</li>" for x in side["items"])}</ul></div>
  <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><p style="color:var(--ink-2);margin-top:.4rem">WhatsApp photos any time – late messages are answered by 8am.</p><p style="color:var(--ink-2);margin-top:.4rem">{SHORT_LEGAL}, {ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</p></div>
 </aside>
</div></section>
{cta_band(R)}"""
        svc = {"@context": "https://schema.org", "@type": "Service", "name": L["service_name"], "serviceType": L["service_type"], "description": L["desc"],
               "provider": {"@id": BIZ_ID}, "areaServed": [{"@type": "Place", "name": a} for a in L["areas"]], "url": DOMAIN + "/" + path}
        page(path, L["title"], L["desc"], body, schema=[business_schema(), crumbs_schema(cr), faq_schema(L["faqs"]), svc] + ([{"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["caption"],
             "thumbnailUrl": DOMAIN + "/images/" + v["poster"] + ".webp", "contentUrl": DOMAIN + "/" + v["src"], "uploadDate": "2026-12-20", "duration": v["duration"]}] if v else []), og=L["img"], priority="0.9")

def build_sofa():
    '''Sofa will not fit through the door: glass taken out of a ground-floor window and refitted in one visit.'''
    from urllib.parse import quote
    path = "sofa-wont-fit-through-door/"; R = "../"
    cr = [("Home", ""), ("Services", "services/"), ("Sofa won't fit through the door", path)]
    wa = f"https://wa.me/{WHATSAPP}?text=" + quote("Hi Sam, my sofa won't fit through the door. Can you check the access and quote for a ground-floor window or door?\nPostcode: ____\nSofa size (W x H x D): ____\nDelivery slot: ____\nI'll attach photos of the opening.")
    steps = [("Show us the opening", "Send photos from inside and outside, your postcode and the sofa's width, height and depth. Include the packaging in your measurements."),
             ("Agree a delivery slot", "We check the access and quote for the work. Once your movers confirm they can use the opening, we agree a time together."),
             ("We take the glass out and refit it", "We remove the agreed glass unit or door panel when your movers are ready. Once the sofa is in, we refit it and check the seals and operation.")]
    faqs = [("What does the £150 starting price cover?", "Removal and refitting of one suitable, easily accessible ground-floor glass unit in a single visit. Large or heavy units, door panels, full frame removal and extra visits need a separate quote."),
            ("What if my old glass breaks while you take it out?", "Older units can be brittle or stuck in the frame, and now and then one cracks as it comes out. We look for signs of this in your photos and again before we start, and we tell you if we see a risk. If an old unit does crack, new glass is not part of the starting price. We agree the cost of a replacement with you first and make the opening safe until it is fitted."),
            ("Are you insured?", "Yes. Sam Double Glazing Ltd holds public liability insurance."),
            ("Will you carry my sofa?", "No. Your delivery team or removals company is responsible for lifting and moving the sofa. Some delivery firms will not bring furniture in through a window, so check that yours agrees before you book us."),
            ("Can you help if the van is outside now?", "Call us with your postcode and tell us how long the driver can wait. We will check whether we can get there in time. If the van has left, we can plan around your next delivery slot."),
            ("Do you work on upper floors?", "No. This service covers ground-floor access only. We do not offer hoisting or lifting through upper-storey windows."),
            ("Will my sofa fit through the window?", "We review your measurements and photos first. The clear opening, the approach outside and the space to turn inside all matter. We may need a site visit to confirm.")]
    steps_h = "".join(f'<li class="rv"><b>{esc(a)}</b><p>{esc(b)}</p></li>' for a, b in steps)
    speed = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in ["<b>Price confirmed</b> before you book", "<b>Fully insured</b>, with public liability cover", "<b>Glass out and back in</b> on the same visit"])
    body = f'''<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>Sofa won't fit through the door?</h1>
  <p class="price-line"><b>From £150</b> to remove and refit one ground-floor glass unit.</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
  <ul class="speed">{speed}</ul>
  <p class="lead">We take the glass out of a suitable ground-floor window. Your movers bring the sofa in, then we refit the glass on the same visit.</p>
  <p class="sofa-small">Furniture lifting is not included. If an old glass unit cracks as it comes out, new glass is priced separately.</p></div>
 <div><div class="phero-img">{img(R, "illus-sofa-through-window", "Illustration of two movers guiding a sofa through a ground-floor window after the glass has been taken out", eager=True)}</div><p class="sofa-cap">Illustration</p></div>
</div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>Plan your sofa delivery</h2></div></div><ol class="steps sofa-steps">{steps_h}</ol>
 <p class="sofa-door"><b>Have French or patio doors?</b> Send a photo. If removing a door panel gives you enough space, we will quote for that option too.</p></div></section>
<section id="sofa-quote"><div class="wrap sofa-enq"><div><p class="kicker">Free photo assessment</p><h2>When is your sofa coming?</h2>
 <div class="sofa-modes" role="group" aria-label="Delivery status"><button type="button" aria-pressed="true" data-s="Delivery is booked">Booked</button><button type="button" aria-pressed="false" data-s="The van is here now">Van is here</button><button type="button" aria-pressed="false" data-s="The van has left, re-delivery needed">Van has left</button></div>
 <p id="sofa-hint" aria-live="polite">Share the delivery slot so we can check our availability before you book.</p>
 <p>Prefer to talk? <a href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></p></div>
 <form class="sofa-form" id="sofa-form"><div class="fld"><label for="sf-pc">Postcode</label><input type="text" id="sf-pc" name="postcode" autocomplete="postal-code" maxlength="12" placeholder="e.g. IG1 1AA"></div>
  <div class="fld"><label for="sf-slot">Delivery date or time</label><input type="text" id="sf-slot" name="slot" maxlength="100" placeholder="e.g. Friday, 10am to 12pm"></div>
  <div class="fld wide"><label for="sf-size">Sofa size in cm (width × height × depth)</label><input type="text" id="sf-size" name="size" maxlength="60" placeholder="e.g. 210 × 85 × 95"></div>
  <p class="wide sofa-small">Attach your photos of the window or door in WhatsApp. You can check your message before you send it.</p>
  <button type="submit" class="btn btn-wa wide">{ic("wa")}Continue to WhatsApp</button></form></div></section>
<section><div class="wrap"><div class="prose"><h2>Common questions</h2>{faq_html(faqs, R)}
 <h2>Related pages</h2><ul><li><a href="{R}services/window-door-repairs/">Window and door repairs</a></li><li><a href="{R}services/door-glass-replacement/">Door glass replacement</a></li><li><a href="{R}glazier-london/">Glazier in London</a></li></ul></div></div></section>
{cta_band(R)}
<script>(function(){{var f=document.getElementById('sofa-form'),h=document.getElementById('sofa-hint'),m=[].slice.call(document.querySelectorAll('.sofa-modes button')),t=['Share the delivery slot so we can check our availability before you book.','Call us now on {PHONE_DISPLAY} to check availability. Please tell us how long the van can wait.','Ask for a new delivery slot, then check it with us so we can plan both visits together.'];
m.forEach(function(b,i){{b.onclick=function(){{m.forEach(function(x){{x.setAttribute('aria-pressed',String(x===b))}});h.textContent=t[i]}}}});
f.onsubmit=function(e){{e.preventDefault();var v=function(n){{return f.elements[n].value.trim()||'To confirm'}},s=m.filter(function(b){{return b.getAttribute('aria-pressed')==='true'}})[0].dataset.s;
window.open('https://wa.me/{WHATSAPP}?text='+encodeURIComponent(["Hi Sam, could you check whether my sofa can go through a ground-floor window or door?",s,'Postcode: '+v('postcode'),'Delivery: '+v('slot'),'Sofa size (W x H x D in cm): '+v('size'),"I'll attach photos of the opening. Could you confirm the price and availability?"].join('\\n')),'_blank','noopener')}}}})();</script>'''
    title = "Sofa Won't Fit Through the Door? Ilford & East London"
    desc = "Sofa stuck outside? We take the glass out of a ground-floor window in Ilford and East London and refit it the same visit. From £150. Call 07399 331633."
    page(path, title, desc, body, schema=[crumbs_schema(cr), faq_schema(faqs),
         {"@context": "https://schema.org", "@type": "Service", "name": "Window glass removal and refitting for sofa delivery", "serviceType": "Window removal and refitting", "description": desc,
          "provider": {"@id": BIZ_ID}, "areaServed": [{"@type": "Place", "name": a} for a in ("Ilford", "East London")], "url": DOMAIN + "/" + path}], og="illus-sofa-through-window", priority="0.8")

def build_dagenham_repairs():
    path = "window-repairs-dagenham/"; R = "../"
    cr = [("Home", ""), ("Areas", "areas/"), ("Barking & Dagenham", "double-glazing-barking-dagenham/"), ("Window repairs Dagenham", path)]
    faqs = [
        ("Can you replace misted glass without replacing the window?", "Yes, if the existing frame is sound, we can measure and replace just the sealed glass unit."),
        ("Can you repair a uPVC window that will not close?", "We inspect the hinges, locking mechanism and alignment to identify the fault before recommending replacement parts."),
        ("Do you charge a call-out fee in Dagenham?", "No. There is no call-out charge for Dagenham, Becontree or Chadwell Heath, and the quote is free."),
        ("Can you board up a broken window in Dagenham today?", "Yes. If the glass cannot be replaced straight away, we board the opening up the same day so the house is secure, then fit the new glass unit."),
        ("How do I get a repair quote in Dagenham?", "Send photos of the fault and your postcode by WhatsApp or use our free quote form. We will arrange a visit if measurements or further inspection are needed."),
    ]
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>Window &amp; Double Glazing Repairs in Dagenham</h1>
 <p class="lead">From misted glass and draughty windows to faulty locks and dropped uPVC doors, our Ilford-based team repairs existing windows and doors across Dagenham, including RM8, RM9 and RM10.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two"><div class="prose">
 <h2>Repair your windows and doors instead of replacing them</h2>
 <p>A window that catches on the frame, lets in a draught or has condensation between the panes may only need a replacement component. We assess the frame and hardware first so you can make an informed decision about repair or replacement.</p>
 <p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p><h2>Double glazing repair services in Dagenham</h2>
 <ul class="ticks"><li><a href="{R}services/misted-glass-replacement/">Misted and blown double glazing</a> — replace failed sealed units in sound frames.</li>
 <li><a href="{R}services/double-glazed-glass-replacement/">Broken or cracked glass replacement</a> — made-to-measure glass units.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinge repairs</a> — worn friction stays and windows that no longer close properly.</li>
 <li><a href="{R}services/door-lock-repair/">Door lock and mechanism repairs</a> — faulty handles, locks and dropped doors.</li>
 <li><a href="{R}services/window-door-repairs/">General window and door repairs</a> — alignment, seals and other hardware faults.</li></ul>
 <h2>Windows in Dagenham homes</h2>
 <p>Much of Dagenham is the Becontree estate, built in the 1920s and 1930s, so most houses here are terraced and semi-detached homes that have had their original windows replaced with uPVC double glazing at some point. Where those uPVC windows are 15 years old or more, the seals around the glass units are usually the first thing to fail, which is why misted glass is the repair we are asked about most in RM8, RM9 and RM10.</p>
 <p>Ground-floor bay windows, back doors onto the garden and upstairs bedroom windows on these houses take standard sealed units, so in most cases we can measure on the first visit and fit the new glass on the next. If a window has been forced or broken, we can board it up the same day.</p>
 <p>From our base in Ilford, Dagenham is a short drive along the A12 and A124, so a quote visit can usually be booked for the next day.</p>
 <h2>Local coverage</h2><p>We cover Dagenham Heathway, Becontree and surrounding neighbourhoods. For full installations as well as repairs, see our <a href="{R}double-glazing-barking-dagenham/">Barking and Dagenham double glazing services</a>.</p>
 <h2>Examples of our repair work</h2><p>These photos show examples of our work across London, not necessarily in Dagenham.</p>
 {before_after(R, "window-door-repairs", "Before &amp; After", wrap=False)}
 <p>See more <a href="{R}our-work/">completed jobs</a> and <a href="{R}reviews/">customer reviews</a>.</p>
 <h2>Questions about repairs</h2>{faq_html(faqs, R)}
 </div><aside class="side"><div class="box navy"><h3>Free repair quote</h3><p>Send a photo of the fault and your postcode.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Local team</h3><p>Based in Ilford. Fully insured. We guarantee replacement glass for 10 years and other parts fitted during repairs for 5 years.</p><p>{HOURS_TEXT}</p></div></aside></div></section>
{cta_band(R)}'''
    page(path, "Window & Double Glazing Repairs Dagenham | Sam Double Glazing", "Window and door repairs in Dagenham RM8, RM9 and RM10. Misted glass, broken hinges and faulty locks repaired. Free quotes from our Ilford-based team.", body, schema=[crumbs_schema(cr), faq_schema(faqs), {"@context": "https://schema.org", "@type": "Service", "name": "Window and double glazing repairs in Dagenham", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": "Dagenham"}, "url": DOMAIN + "/" + path}], priority="0.8")

def build_loughton_repairs():
    path = "window-repairs-loughton/"; R = "../"
    cr = [("Home", ""), ("Areas", "areas/"), ("Window repairs Loughton", path)]
    faqs = [
        ("Can you replace misted glass without replacing the window?", "Yes, if the existing frame is sound, we can measure and replace just the sealed glass unit."),
        ("Can you fix a draughty window in Loughton?", "We check the hinges, seals and alignment to identify where the draught comes from and whether an adjustment or replacement part is needed."),
        ("Do you repair patio doors in Loughton and Debden?", "Yes. We replace misted or broken glass in patio, French and bifold doors, and repair locks, handles and hinges on French doors."),
        ("How quickly can you repair a window in Loughton?", "We can usually visit the next day. Hinges, handles and many locks are fitted in one visit. Broken glass is measured the same day and a standard unit is normally fitted the next day."),
        ("What does double glazing repair cost in Loughton?", f'It depends on the part and size. Our <a href="{R}repair-prices/">repair price guide</a> lists typical fitted prices, and they are the same in Loughton as in Ilford.'),
        ("Is there a call-out charge in Loughton?", "No. There is no call-out charge for IG10 addresses and the quote is free."),
        ("How do I get a repair quote in Loughton?", "Send photos of the fault and your postcode by WhatsApp or use our free quote form. We will arrange a visit if measurements or further inspection are needed."),
    ]
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>Double glazing and window repairs in Loughton</h1>
 <p class="lead">If your double glazing has become cloudy, your window is difficult to shut or your back door no longer locks correctly, our Ilford-based repair team covers Loughton and the IG10 postcode.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two"><div class="prose">
 <h2>Keep your existing frames where possible</h2>
 <p>Replacing a failed sealed glass unit or worn window hardware can restore a serviceable window without a full installation. We check the condition of the frame, identify the fault and explain the repair options before work begins.</p>
 <p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p><h2>Double glazing repair services in Loughton</h2>
 <ul class="ticks"><li><a href="{R}services/misted-glass-replacement/">Misted and blown double glazing</a> — replace failed sealed units in sound frames.</li>
 <li><a href="{R}services/double-glazed-glass-replacement/">Broken or cracked glass replacement</a> — made-to-measure glass units.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinge repairs</a> — worn friction stays and windows that no longer close properly.</li>
 <li><a href="{R}services/door-lock-repair/">Door lock and mechanism repairs</a> — faulty handles, locks and dropped doors.</li>
 <li><a href="{R}services/window-door-repairs/">General window and door repairs</a> — alignment, seals and other hardware faults.</li></ul>
 <h2>Windows in Loughton homes</h2>
 <p>Loughton has a wide mix of housing, from Victorian and Edwardian houses near the High Road to the large Debden estate built after the war and newer flats around the town. That means we see everything from uPVC replacement windows to older aluminium frames and timber-effect casements.</p>
 <p>The most common jobs in IG10 are misted sealed units, window hinges (friction stays) that have worn and stopped the window closing tight, and patio doors with misted or broken glass. On larger detached houses, tall French and patio doors often need toughened safety glass, which takes about 3–4 days to make to size.</p>
 <p>Loughton is about 20 minutes from our Ilford base, so send your postcode and a few photos and we will tell you whether the repair can be priced from the photos or needs a quick visit first.</p>
 <h2>What is wrong with your window or door?</h2>
 <ul>
  <li><strong>Mist or water between the panes:</strong> the seal on the glass unit has failed. We replace <a href="{R}services/misted-glass-replacement/">the sealed unit</a> and keep the frame.</li>
  <li><strong>Window drops, sticks or leaves a gap:</strong> usually worn <a href="{R}services/window-hinge-repair/">hinges</a>. See <a href="{R}blog/window-wont-close/">why a window won’t close</a>.</li>
  <li><strong>Handle spins or will not turn:</strong> the <a href="{R}services/window-handle-lock-repair/">handle or the locking mechanism</a> behind it has failed.</li>
  <li><strong>Door has to be lifted to lock:</strong> the <a href="{R}services/upvc-door-repairs/">door has dropped</a> and needs realigning.</li>
  <li><strong>Patio or French door glass has misted or broken:</strong> see <a href="{R}services/patio-door-repair/">patio and French door repair</a>.</li>
  <li><strong>Cold air around a closed window:</strong> flattened <a href="{R}services/draughty-window-seal-replacement/">rubber seals</a> or hinges that no longer pull in tight.</li>
 </ul>
 <h2>Repair or replace?</h2>
 <p>If the frame is straight and solid, a repair is nearly always the better buy, because glass units, hinges, handles and locks can all be changed on their own. If the frame is warped or cracked, or parts are no longer made, we will tell you and quote for a <a href="{R}services/new-windows-doors/">new window or door</a> instead.</p>
 <h2>Local coverage</h2><p>We cover Loughton town centre, Debden and nearby areas around IG10, along with <a href="{R}double-glazing-buckhurst-hill/">Buckhurst Hill</a>, <a href="{R}window-repairs-chigwell/">Chigwell</a> and <a href="{R}double-glazing-woodford-wanstead/">Woodford</a>. Whether you have a misted bedroom window, a draughty casement or a sticking door, send us photos and your postcode for a repair quote. See our <a href="{R}areas/">service areas</a> for wider coverage.</p>
 <h2>Examples of our repair work</h2><p>These photos show examples of our work across London, not necessarily in Loughton.</p>
 {before_after(R, "window-door-repairs", "Before &amp; After", wrap=False)}
 <p>See more <a href="{R}our-work/">completed jobs</a> and <a href="{R}reviews/">customer reviews</a>.</p>
 <h2>Questions about repairs</h2>{faq_html(faqs, R)}
 </div><aside class="side"><div class="box navy"><h3>Free repair quote</h3><p>Send a photo of the fault and your postcode.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Local team</h3><p>Based in Ilford. Fully insured. We guarantee replacement glass for 10 years and other parts fitted during repairs for 5 years.</p><p>{HOURS_TEXT}</p></div></aside></div></section>
{cta_band(R)}'''
    page(path, "Double Glazing Repairs Loughton | Window & Door Repairs", "Window repairs in Loughton IG10: misted double glazing, faulty hinges, locks and door repairs. Keep sound frames and request a free quote.", body, schema=[crumbs_schema(cr), faq_schema(faqs), {"@context": "https://schema.org", "@type": "Service", "name": "Window and double glazing repairs in Loughton", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": "Loughton"}, "url": DOMAIN + "/" + path}], priority="0.8")

def build_chigwell_repairs():
    path = "window-repairs-chigwell/"; R = "../"
    cr = [("Home", ""), ("Areas", "areas/"), ("Window repairs Chigwell", path)]
    faqs = [
        ("Can you replace misted glass without replacing the window?", "Yes, if the existing frame is sound, we can measure and replace just the sealed glass unit."),
        ("Why does my uPVC door need lifting before it will lock?", "The door may have dropped out of alignment, or its hinges or locking mechanism may be worn. We check the cause before recommending an adjustment or replacement part."),
        ("Can you replace glass in bi-fold or French doors in Chigwell?", "Yes. Door glass has to be toughened safety glass, which we have made to the exact size, usually in about 3–4 days."),
        ("Is there a call-out charge in Chigwell?", "No. There is no call-out charge for Chigwell, Grange Hill or Chigwell Row, and the quote is free."),
        ("How do I get a repair quote in Chigwell?", "Send photos of the fault and your postcode by WhatsApp or use our free quote form. We will arrange a visit if measurements or further inspection are needed."),
    ]
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>Window &amp; Double Glazing Repairs in Chigwell</h1>
 <p class="lead">Cloudy glass, a loose window handle or a door that needs lifting to lock? Our Ilford-based team provides window and double glazing repairs in Chigwell and the IG7 area, for both uPVC and aluminium frames.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap two"><div class="prose">
 <h2>Repair failed glass and hardware without unnecessary replacement</h2>
 <p>A misted sealed unit does not automatically mean the frame needs replacing. Equally, a stiff handle may be caused by a faulty mechanism or poor alignment. We assess the condition of the window or door and explain which parts need attention before you commit to the repair.</p>
 <p><a class="link" href="{R}repair-prices/">View window and door repair prices {ic("arrow")}</a></p><h2>Double glazing repair services in Chigwell</h2>
 <ul class="ticks"><li><a href="{R}services/misted-glass-replacement/">Misted and blown double glazing</a> — replace failed sealed units in sound frames.</li>
 <li><a href="{R}services/double-glazed-glass-replacement/">Broken or cracked glass replacement</a> — made-to-measure glass units.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinge repairs</a> — worn friction stays and windows that no longer close properly.</li>
 <li><a href="{R}services/door-lock-repair/">Door lock and mechanism repairs</a> — faulty handles, locks and dropped doors.</li>
 <li><a href="{R}services/window-door-repairs/">General window and door repairs</a> — alignment, seals and other hardware faults.</li></ul>
 <h2>Windows in Chigwell homes</h2>
 <p>Chigwell is mostly larger detached and semi-detached houses, many with wide bay windows, French doors, bi-fold doors and conservatories. Bigger glass panels and heavier doors put more load on hinges and locking mechanisms, so dropped doors and stiff multi-point locks are common repairs here, alongside misted sealed units.</p>
 <p>Around Grange Hill and Chigwell Row there are also many 1930s and post-war semi-detached houses with standard uPVC casement windows, where a failed unit or a worn hinge can usually be replaced without touching the frame. Glass in doors and low-level panes must be toughened safety glass, and we will tell you which type you need when we measure.</p>
 <p>Chigwell is about 15 minutes from our Ilford base along Manor Road, so visits can usually be booked quickly.</p>
 <h2>Local coverage</h2><p>Our repair service covers Chigwell, Grange Hill and Chigwell Row, including IG7 addresses. Send photos showing the whole window or door and the affected part, together with your postcode, to help us assess the job. See our <a href="{R}areas/">service areas</a> for wider coverage.</p>
 <h2>Examples of our repair work</h2><p>These photos show examples of our work across London, not necessarily in Chigwell.</p>
 {before_after(R, "window-door-repairs", "Before &amp; After", wrap=False)}
 <p>See more <a href="{R}our-work/">completed jobs</a> and <a href="{R}reviews/">customer reviews</a>.</p>
 <h2>Questions about repairs</h2>{faq_html(faqs, R)}
 </div><aside class="side"><div class="box navy"><h3>Free repair quote</h3><p>Send a photo of the fault and your postcode.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div>
 <div class="box"><h3>Local team</h3><p>Based in Ilford. Fully insured. We guarantee replacement glass for 10 years and other parts fitted during repairs for 5 years.</p><p>{HOURS_TEXT}</p></div></aside></div></section>
{cta_band(R)}'''
    page(path, "Window & Double Glazing Repairs Chigwell | Sam Double Glazing", "Window and double glazing repairs in Chigwell IG7. Misted glass, hinges, handles and faulty door locks repaired. Request a free quote.", body, schema=[crumbs_schema(cr), faq_schema(faqs), {"@context": "https://schema.org", "@type": "Service", "name": "Window and double glazing repairs in Chigwell", "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": "Chigwell"}, "url": DOMAIN + "/" + path}], priority="0.8")

def build_work():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Recent work", "our-work/")])}
 <h1>Recent work</h1><p class="lead">A selection of windows, doors and roof glazing we have installed. Tap a photo to see it larger.</p></div></section>
{before_after(R, None, "Before &amp; After")}
<section><div class="wrap">{"<h2 style='margin-bottom:1.2rem'>More of our work</h2>" if ba_items() else ""}{work_grid(R, [g[0] for g in GALLERY], filters=True)}</div></section>
{cta_band(R)}'''
    page("our-work/", f"Our Work – Windows & Doors London | {BRAND}",
         "Photos of uPVC and aluminium windows, French doors, bi-folds and roof glazing installed by Sam Double Glazing Ltd across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Recent work", "our-work/")])])

def refer_box(R):
    return f'''<section class="sec-sm"><div class="wrap narrow"><div class="refer-box">
 <span class="refer-ic">{ic("users")}</span>
 <div><h2>Recommend us, get £20</h2><p>Know someone with misted glass, a dropped door or windows to replace? Tell them to mention your name when they contact us. When their job is done and paid for, we send you £20 as a thank you.</p></div>
 <a class="btn btn-wa" href="https://wa.me/{WHATSAPP}?text={__import__("urllib.parse").parse.quote("Hi Sam, I'd like to recommend a friend. Their name and number: ____")}">{ic("wa")}Send us their details</a>
</div></div></section>'''

def build_landlords():
    R = "../"
    path = "landlords-letting-agents/"
    cr = [("Home", ""), ("Landlords and letting agents", path)]
    faqs = [("Do you charge a call-out fee?", "No. Quotes and call-outs are free. Send photos of the problem and we can usually price it straight away."),
            ("Can you invoice the agency rather than the tenant?", "Yes. We invoice the landlord or agency directly. Weekly or monthly payment is fine for letting agents."),
            ("How quickly can you deal with broken glass?", "We can board up the same day, measure the same day and usually fit standard glass units the next day. Toughened glass usually takes 3–4 days."),
            ("Are you insured?", "Yes, we hold public liability insurance."),
            ("Can you provide FENSA certificates?", "For full window and door replacement that we supply and install, FENSA certification is provided through our FENSA-registered partner. Repairs and glass replacement do not need a certificate.")]
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>Window and door repairs for landlords and letting agents</h1>
 <p class="lead">Misted glass, broken panes, dropped doors, faulty locks and hinges, sorted quickly across London. Free quotes from photos, no call-out charge, and invoices sent straight to you.</p>
 <div class="btn-row"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp photos</a></div></div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Why agents use us</h2>
  <ul class="ticks">
   <li>Priced from photos, so you get a figure before anyone visits</li>
   <li>No call-out charge</li>
   <li>We can arrange access with your tenant directly</li>
   <li>Before and after photos sent when the job is done</li>
   <li>Invoices to the agency or landlord, with weekly or monthly payment for agents</li>
   <li>Open 7 days, 7am to 10pm</li>
   <li>Public liability insured</li>
  </ul>
  <h2>Typical rental jobs</h2>
  <ul class="ticks">
   <li><a href="{R}services/misted-glass-replacement/">Misted glass units</a> replaced in the existing frame</li>
   <li><a href="{R}services/emergency-glass-replacement/">Broken glass</a>: same-day board-up, standard units usually fitted next day</li>
   <li><a href="{R}services/window-door-repairs/">Hinges, handles, locks and dropped doors</a></li>
   <li><a href="{R}trickle-vent-fitting/">Trickle vents</a> added where a room has condensation</li>
   <li><a href="{R}window-restrictor-fitting/">Window restrictors</a> for upstairs rooms and flats</li>
   <li><a href="{R}awaabs-law-letting-agents/">Damp and mould reports</a>: we check the windows and send you our findings</li>
   <li><a href="{R}services/new-windows-doors/">New windows and doors</a> when a repair is not worth it</li>
  </ul>
  <p>See our <a href="{R}repair-prices/">repair prices</a>, and read <a href="{R}blog/landlords-epc-c-2030-windows/">EPC C by 2030: what landlords need to know</a>. We also look after <a href="{R}care-home-window-repairs/">care home windows and restrictors</a>, and <a href="{R}block-management-window-repairs/">blocks of flats</a>.</p>
  <h2>Window and door repair questions from landlords and agents</h2>{faq_html(faqs, R)}
 </div>
 <aside class="side"><div class="box navy"><h3>Send us a job</h3><p>WhatsApp the property postcode, a photo, the tenant's contact details, your work order number and your approval limit. We ask you before any work above that limit.</p><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp us</a><a class="btn btn-light" href="mailto:{EMAIL}">Email us</a></div>
 <div class="box"><h3>Trade and business enquiries</h3><p style="color:var(--ink-2)">You can also reach us at <a href="mailto:info@samdoubleglazingtrade.co.uk" style="display:inline-block;font-size:.93rem;letter-spacing:-.01em;overflow-wrap:anywhere;font-weight:600;text-decoration:underline">info@samdoubleglazingtrade.co.uk</a></p></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p></div></aside>
</div></section>
{cta_band(R)}'''
    page(path, f"Window & Door Repairs for Landlords and Letting Agents | {BRAND}",
         "Window, door and glass repairs for landlords and letting agents across London. Priced from photos, no call-out charge, invoices to the agency, weekly or monthly payment.",
         body, schema=[crumbs_schema(cr), faq_schema(faqs)], priority="0.8")

def restrictor_figure(R):
    """Restrictor picture with two labels drawn over it."""
    return (f'<div class="care-pic">{img(R, "illus-care-home-window-restrictor", "Illustration of a white window restrictor with a key lock and a short cable, holding a window open at a small gap in a care home room", eager=True)}'
            '<svg viewBox="0 0 1448 1086" aria-hidden="true" font-family="Poppins,system-ui,sans-serif" font-weight="700" font-size="58">'
            '<path d="M452 654 H598" stroke="#C8232C" stroke-width="9"/><circle cx="604" cy="654" r="13" fill="#C8232C"/><rect x="58" y="604" width="396" height="100" rx="50" fill="#10294B"/><text x="256" y="675" fill="#fff" text-anchor="middle">Restrictor</text>'
            '<path d="M862 928 V872" stroke="#C8232C" stroke-width="9"/><circle cx="862" cy="866" r="13" fill="#C8232C"/><rect x="592" y="926" width="540" height="100" rx="50" fill="#10294B"/><text x="862" y="997" fill="#fff" text-anchor="middle">100 mm or less</text></svg></div>')

def build_care_homes():
    """Window restrictor and repair page for care homes. Scope only: no compliance claims."""
    from urllib.parse import quote
    path = "care-home-window-repairs/"; R = "../"
    cr = [("Home", ""), ("Window repairs for care homes", path)]
    hse = "https://www.hse.gov.uk/healthservices/falls-windows.htm"
    wa = f"https://wa.me/{WHATSAPP}?text=" + quote("Hi Sam, we have a window or door repair at our care home.\nHome and postcode: ____\nWhat needs doing: ____\nNumber of windows: ____\nI'll attach photos.")
    speed = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in ["<b>Written findings</b> for each window we check", "<b>Price agreed first</b>, with no call-out charge for the quote", "<b>Fully insured</b>, with public liability cover"])
    problems = [("Loose", "The screws have pulled or the fixing moves when you push the window."), ("Damaged", "The arm is bent, the cable is frayed or the catch no longer holds."),
                ("Missing", "The restrictor has been taken off, or was never fitted."), ("Opening too far", "It is still in place, but the gap is wider than your home allows.")]
    steps = [("Tell us the problem", "Send a photo or read us the line from your maintenance book. If there are several windows, tell us how many and which floors."),
             ("We visit and check", "We agree a time with you, look at the windows you list, measure how far each one opens and see what the frame will take."),
             ("You get it in writing", "A short report, window by window: what we found, what we suggest and the price. Nothing goes ahead until you approve it."),
             ("We fix and record", "We carry out the approved work and send photos, so you have something to put in your maintenance file.")]
    rows = [("Room 4, first floor", "140 mm", "Restrictor loose, two screws pulled", "Refix with new fixings"), ("Room 7, first floor", "90 mm", "Holding firmly", "No work needed"),
            ("Landing, second floor", "Opens fully", "Restrictor missing", "Fit new key-release restrictor"), ("Room 11, second floor", "95 mm", "Window drops when opened, worn hinge", "Replace hinges, then recheck the gap")]
    faqs = [("What does the guidance say about window restrictors?", f'HSE guidance for health and social care says that where people are at risk of falling, windows large enough to fall out of should be restricted to an opening of 100 mm or less, and the restrictor should only be released with a special tool or key. <a href="{hse}" rel="noopener">Read the HSE guidance</a>.'),
            ("Will your report make our home compliant?", "No. Our report tells you what we found on the windows we looked at and what we did to them. It is not a risk assessment or a compliance certificate. Your own assessment of the building and of each resident decides which windows need restricting."),
            ("Can you check every window in the home?", "Yes. Tell us how many windows there are and on which floors, and we will agree the visit and any cost with you before we start."),
            ("What about windows used as a fire escape?", "Tell us before the visit if a window is part of your escape plan. We will not restrict it until you have confirmed what your fire risk assessment allows."),
            ("How do you work around residents?", "We agree the time and the rooms with you, sign in, keep our tools with us and do not leave an open window unattended."),
            ("Can you do other repairs on the same visit?", "Yes. Many homes save up a list: handles, hinges, locks, misted glass and doors that stick. Send us the list and we will price it together.")]
    prob_h = "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in problems)
    step_h = "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in steps)
    row_h = "".join(f'<tr><th scope="row">{a}</th><td data-l="Opens to">{o}</td><td data-l="Found">{f}</td><td data-l="Suggested">{s}</td></tr>' for a, o, f, s in rows)
    body = f"""<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>Window restrictor repairs for care homes in London</h1>
  <p class="price-line">Loose, damaged or missing restrictors put right, along with the rest of your window and door repairs.</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
  <ul class="speed">{speed}</ul>
  <p class="lead">Is there a window repair waiting in your maintenance book? Send us a photo and we will tell you what it needs.</p></div>
 <div class="care-fig">{restrictor_figure(R)}<p class="sofa-cap">Illustration: the restrictor stops the window at a small gap and is released with a key.</p></div>
</div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">Restrictors</p><h2>Problems we put right</h2></div></div><ul class="care-cards">{prob_h}</ul>
 <p class="care-note">HSE guidance for health and social care: where people are at risk of falling, the opening should be <b>100 mm or less</b>, and the restrictor should only be released with <b>a special tool or key</b>. <a href="{hse}" rel="noopener">Read it on the HSE website</a>.</p></div></section>
<section><div class="wrap"><div class="head"><div><p class="kicker">How it works</p><h2>From your list to a finished job</h2></div></div><ol class="steps">{step_h}</ol></div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">Example report</p><h2>What you get after a visit</h2></div></div>
 <div class="care-report"><p class="care-tag">Example only, not a real home</p><table><thead><tr><th scope="col">Window</th><th scope="col">Opens to</th><th scope="col">What we found</th><th scope="col">What we suggest</th></tr></thead><tbody>{row_h}</tbody></table></div>
 <p class="care-note">Your report also has a price beside each repair and photos of the windows that need work. It covers the windows we checked on the day. It is not a risk assessment or a compliance certificate.</p></div></section>
<section><div class="wrap two"><div class="prose"><h2>Other window and door repairs</h2><p>Once we are on site we can look at the rest of your list too. For homes and flats, see <a href="{R}window-restrictor-fitting/">window restrictor fitting</a>.</p>
 <ul class="ticks"><li><a href="{R}services/window-hinge-repair/">Hinges</a> that have dropped or will not hold the window</li><li><a href="{R}services/window-handle-lock-repair/">Window handles and locks</a> that are broken, loose or missing a key</li><li><a href="{R}services/draughty-window-seal-replacement/">Draughty windows</a> and worn seals</li><li><a href="{R}services/misted-glass-replacement/">Misted glass units</a> replaced in the existing frame</li><li><a href="{R}services/emergency-glass-replacement/">Broken glass</a> made safe and replaced</li><li><a href="{R}services/toughened-safety-glass/">Toughened safety glass</a> for doors and low windows</li><li><a href="{R}services/upvc-door-repairs/">uPVC doors</a> that stick, drop or will not lock</li></ul>
 <h2>Questions from care homes</h2>{faq_html(faqs, R)}</div>
 <aside class="side"><div class="box navy"><h3>Send us your list</h3><p>WhatsApp or email the home's postcode, photos and what needs doing. One repair is fine.</p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp us</a><a class="btn btn-light" href="mailto:{EMAIL}">Email us</a></div>
 <div class="box"><h3>Trade and business enquiries</h3><p style="color:var(--ink-2)">You can also reach us at <a href="mailto:info@samdoubleglazingtrade.co.uk" style="display:inline-block;font-size:.93rem;letter-spacing:-.01em;overflow-wrap:anywhere;font-weight:600;text-decoration:underline">info@samdoubleglazingtrade.co.uk</a></p></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><a class="link" href="tel:{PHONE_TEL}" style="margin-top:.6rem">{ic("phone")}{PHONE_DISPLAY}</a></div></aside></div></section>
{cta_band(R)}"""
    desc = "Loose, damaged or missing window restrictors repaired in London care homes. Written findings for each window, price agreed first. Call 07399 331633."
    page(path, "Window Restrictor Repairs for Care Homes in London", desc, body, schema=[crumbs_schema(cr), faq_schema(faqs),
         {"@context": "https://schema.org", "@type": "Service", "name": "Window restrictor and window repairs for care homes", "serviceType": "Window repair", "description": desc,
          "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}], og="illus-care-home-window-restrictor", priority="0.8")

def build_trickle_vents():
    """Trickle vents fitted to existing windows. No promise to cure mould, no price until Sam sets one."""
    from urllib.parse import quote
    path = "trickle-vent-fitting/"; R = "../"
    cr = [("Home", ""), ("Services", "services/"), ("Trickle vent fitting", path)]
    fensa = "https://www.fensa.org.uk/Approved-Document-F"; gov = "https://www.gov.uk/guidance/approved-document-f-volume-1-dwellings-frequently-asked-questions"
    guide = "https://www.gov.uk/government/publications/home-user-guide-template/existing-home-ventilation-guide"
    wa = f"https://wa.me/{WHATSAPP}?text=" + quote("Hi Sam, I'd like trickle vents fitted to my windows.\nPostcode: ____\nNumber of windows: ____\nWhich rooms: ____\nI'll attach photos of the top of each frame.")
    speed = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in ["<b>Keep your windows</b> if the frames are suitable", "<b>Price agreed first</b>, with no call-out charge for the quote", "<b>Fully insured</b>, with public liability cover"])
    signs = [("Wet glass every morning", "Water forms on the room side of the glass overnight and runs down to the sill."), ("Black spots near the frame", "Mould keeps coming back in the corners because damp air is staying in the room."),
             ("Stuffy bedrooms", "The air feels stale by morning when the window has been shut all night."), ("You can't leave a window open", "It is a ground-floor room, a busy road or a child's bedroom.")]
    steps = [("Send photos", "Show us the whole window and the top of the frame, inside and out. Tell us how many rooms need air."),
             ("We check the frame", "We look for enough space above the glass, and for steel inside the frame that would block the slot."),
             ("We fit the vent", "We cut the slot, clear out the shavings, then fix the vent inside and the cover outside."),
             ("We show you how it works", "You see how to open and close it, and how to keep it clear of dust.")]
    faqs = [("Will a trickle vent stop condensation and mould?", f'It lets damp air out, which helps, but it may not be enough on its own. Extractor fans, heating and drying clothes outdoors matter too. If water is coming through a wall, roof or pipe, that needs fixing first. Our guide to <a href="{R}blog/condensation-on-windows-inside-outside-between/">condensation on windows</a> explains how to tell the difference.'),
            ("Will the room feel cold?", f'You may notice a little cool air close to the vent. Vents sit high up so the air mixes before it reaches you. You can close them, but <a href="{guide}" rel="noopener">government guidance</a> is to leave them open, even in winter.'),
            ("Do my existing windows have to have trickle vents?", "Not just because they are there. The ventilation guidance applies when work is done, such as replacing the windows. Many people add vents to older windows because the room needs more air."),
            ("Can you add a vent to any window?", "No. Most uPVC frames with enough space at the top are suitable. Very slim frames, some reinforced frames and some shaped windows are not. Send a photo and we will tell you before you book."),
            ("Will it affect my window guarantee?", "It can. Cutting a slot changes the frame, so if your windows are still under someone else's guarantee, check with that company before we start."),
            ("What does it cost?", "It depends on the number of windows, the type of vent and how easy the outside is to reach. We give you a written price from your photos, and there is no charge for the quote.")]
    sign_h = "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in signs)
    step_h = "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in steps)
    body = f"""<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>Trickle vents fitted to your existing windows</h1>
  <p class="price-line">Let damp air out and fresh air in, with the window shut.</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a><a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a></div>
  <ul class="speed">{speed}</ul>
  <p class="lead">A trickle vent is a small opening at the top of the window. We fit them to uPVC windows across London that were made without one.</p></div>
 <div><div class="vent-pic">{img(R, "illus-trickle-vent-window", "Illustration of a slim white trickle vent on the window frame above the glass, open while the window is shut", eager=True)}</div><p class="sofa-cap">Illustration: vent open, window shut.</p></div>
</div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">Is this you?</p><h2>When a trickle vent can help</h2></div></div><ul class="care-cards">{sign_h}</ul>
 <p class="care-note">Is the mist <b>between</b> the two panes, where you can't wipe it? A vent will not clear that. The glass unit has failed and needs <a href="{R}services/misted-glass-replacement/">replacing</a>.</p></div></section>
<section><div class="wrap"><div class="head"><div><p class="kicker">How a vent works</p><h2>A slot in the frame, covered on both sides</h2></div></div>
 <ul class="care-cards vent-three"><li class="rv"><b>Outside cover</b><p>Air comes in under a cover on the outside of the frame. It helps keep rain and insects out.</p></li><li class="rv"><b>Slot through the frame</b><p>The air passes through a slot cut in the frame. The glass is not cut, and the window still opens and locks as before.</p></li><li class="rv"><b>Vent inside the room</b><p>The vent on the room side opens and closes by hand.</p></li></ul></div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">Fitting</p><h2>What happens when you book</h2></div></div><ol class="steps">{step_h}</ol></div></section>
<section><div class="wrap two"><div class="prose"><h2>When we will say no</h2><p>Cutting a frame can't be undone, so we check first. We won't fit a vent if:</p>
 <ul><li>the frame is too slim, or has steel where the slot would go</li><li>the frame is cracked, loose or already letting water in</li><li>the building is listed, or your lease needs consent, and you don't have it yet</li></ul>
 <p>If the vent can't go in the frame, we will tell you. An extractor fan or a vent through the wall may suit the room better, and that is a job for another trade.</p>
 <h2>Replacing your windows?</h2><p>In England, the guidance for replacement windows asks for enough background ventilation in each room. <a href="{fensa}" rel="noopener">FENSA lists these minimum sizes</a>:</p>
 <div class="care-report"><table><thead><tr><th scope="col">Room</th><th scope="col">Minimum vent area</th></tr></thead><tbody><tr><th scope="row">Living rooms and bedrooms</th><td data-l="Minimum">8,000 mm²</td></tr><tr><th scope="row">Kitchen</th><td data-l="Minimum">8,000 mm²</td></tr><tr><th scope="row">Bathroom</th><td data-l="Minimum">4,000 mm²</td></tr></tbody></table></div>
 <p>One vent may not reach that size, so a room can need more than one. A window locked slightly open <a href="{gov}" rel="noopener">does not count</a>. If you are having <a href="{R}services/upvc-windows/">new uPVC windows</a>, ask us to include the vents in the quote.</p>
 <h2>Landlords and letting agents</h2><p>If a tenant reports wet windows or mould, send us photos of the room and the frames. We can fit vents, change <a href="{R}services/misted-glass-replacement/">failed glass units</a> and repair <a href="{R}services/window-hinge-repair/">windows that won't close properly</a> on the same visit. See <a href="{R}landlords-letting-agents/">how we work with agents</a> and <a href="{R}awaabs-law-letting-agents/">what Awaab's Law could mean for you</a>.</p>
 <h2>Trickle vent questions</h2>{faq_html(faqs, R)}</div>
 <aside class="side"><div class="box navy"><h3>Get a price from photos</h3><p>Send your postcode, the number of windows and a photo of the top of each frame.</p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp us</a><a class="btn btn-light" href="mailto:{EMAIL}">Email us</a></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><a class="link" href="tel:{PHONE_TEL}" style="margin-top:.6rem">{ic("phone")}{PHONE_DISPLAY}</a></div></aside></div></section>
{cta_band(R)}"""
    desc = "Trickle vents fitted to existing uPVC windows in London to let damp air out. We check your frame from photos and agree the price first. Call 07399 331633."
    page(path, "Trickle Vent Fitting London | Existing Windows", desc, body, schema=[crumbs_schema(cr), faq_schema(faqs),
         {"@context": "https://schema.org", "@type": "Service", "name": "Trickle vent fitting to existing windows", "serviceType": "Window ventilation", "description": desc,
          "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}], og="illus-trickle-vent-window", priority="0.8")

def build_awaabs_law():
    """Awaab's Law page for letting agents and landlords, with the damp report planner (src/assets/damp-planner.js).
    Law checked on GOV.UK 25 Dec 2026: in force for social housing only; private renting is a consultation. Update LAW_CHECKED and the status box when that changes."""
    from urllib.parse import quote
    LAW_CHECKED = "25 December 2026"
    path = "awaabs-law-letting-agents/"; R = "../"
    cr = [("Home", ""), ("Landlords and letting agents", "landlords-letting-agents/"), ("Awaab's Law", path)]
    cons = "https://www.gov.uk/government/consultations/extending-awaabs-law-to-private-rented-tenancies-and-to-licences/extending-awaabs-law-to-private-rented-tenancies-and-to-licences"
    guid = "https://www.gov.uk/government/publications/awaabs-law-phase-2-guidance-for-social-housing-landlords/awaabs-law-phase-2-guidance-for-social-landlords"
    damp = "https://www.gov.uk/government/publications/damp-and-mould-understanding-and-addressing-the-health-risks-for-rented-housing-providers/understanding-and-addressing-the-health-risks-of-damp-and-mould-in-the-home--2"
    wa = f"https://wa.me/{WHATSAPP}?text=" + quote("Hi Sam, I'm a landlord or letting agent with a damp or condensation report.\nProperty postcode: ____\nRooms affected: ____\nI'll attach photos of the windows.")
    speed = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in ["<b>Photos first</b>, so you know quickly if the windows are part of it", "<b>Findings in writing</b>, window by window, with a price for each repair", "<b>We say so</b> when the job needs a different trade"])
    checks = [("The glass", "Is the water on the room side, or trapped between the panes? Trapped mist means the sealed unit has failed."),
              ("The seals", "Worn or missing rubbers let cold air and rain in around the opening part of the window."),
              ("The hinges and handle", "A window that will not open can't air the room. One that will not close lets the heat out."),
              ("The vents", "We look for trickle vents, whether they open, and whether the frame could take one.")]
    rows = [("Emergency hazard", "Investigate and make safe within 24 hours", "Broken outside glass, or a window or door that will not lock"),
            ("Investigate a significant hazard", "Within 10 working days", "Photos and a visit to check the windows"),
            ("Written summary to the tenant", "Within 3 working days of the investigation ending", "You can use our written findings for the window part"),
            ("Make it safe", "Within 5 working days of the investigation ending", "Glass, seal, hinge and handle repairs"),
            ("Work to stop it coming back", "Start within 5 working days, or within 12 weeks if that is not possible", "Trickle vents, new glass units or new windows")]
    row_h = "".join(f'<tr><th scope="row">{a}</th><td data-l="Time limit">{b}</td><td data-l="Window jobs">{c}</td></tr>' for a, b, c in rows)
    faqs = [("Does Awaab's Law apply to private landlords now?", f'No. It applies to social housing in England. The government is <a href="{cons}" rel="noopener">consulting on private renting</a>, and new regulations would be needed before it starts.'),
            ("When will it start for private renting?", "No date has been set. The consultation says 2027 is the earliest it could feasibly start, and asks landlords, agents and tenants whether it should come in stages."),
            ("Would the agent or the landlord be responsible?", "The consultation says the landlord would stay liable, even where an agent manages the repairs. It also says landlords may need new agreements with their agents, so it is worth checking what yours says about repairs and approval limits."),
            ("Do private landlords have to deal with damp and mould today?", f'Yes. Homes must be fit to live in and free of the most serious hazards, and councils can take action. <a href="{damp}" rel="noopener">Government guidance</a> says to find the cause and not blame how tenants live.'),
            ("Is this a full damp survey?", "No. We check windows, doors, glass, seals and vents. Damp from a roof, a pipe, a gutter or the ground needs a plumber, a roofer or a damp surveyor, and we will tell you if that is what we see."),
            ("Will new windows cure mould?", f'Not by themselves. Damp air still needs a way out, so vents, extractor fans and heating matter too. Read our guide to <a href="{R}blog/condensation-on-windows-inside-outside-between/">condensation on windows</a>.')]
    check_h = "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in checks)
    signs = [("inside", "Water on the room side of the glass"), ("between", "Mist between the two panes"), ("mould", "Black mould on the frame, seal or sill"), ("stuck", "Window won't open, close or lock"),
             ("draught", "Draught or rain coming in around the window"), ("broken", "Cracked or broken glass"), ("wall", "Damp patch on a wall or ceiling, or a leak")]
    sign_h = "".join(f'<label class="dp-opt"><input type="checkbox" name="sign" value="{k}"><span>{esc(t)}</span></label>' for k, t in signs)
    body = f"""<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>Awaab's Law: get ready for damp and mould reports</h1>
  <p class="price-line">Window checks for letting agents and landlords in London.</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp photos</a><a class="btn btn-primary" href="#planner">Plan a damp report</a></div>
  <ul class="speed">{speed}</ul></div>
 <div><div class="vent-pic">{img(R, "ba-misted-glass-6-before", "uPVC bedroom window with both glass units misted between the panes, before we replaced them", eager=True)}</div><p class="sofa-cap">One of our jobs, before the new glass went in.</p></div>
</div></section>
<section class="tint"><div class="wrap"><div class="law-box"><p class="kicker">Where the law stands</p><h2>It is not law for private renting yet</h2>
 <p>Awaab's Law gives social landlords in England fixed times to deal with dangerous hazards. It is named after Awaab Ishak, who was two when he died after living with mould in his family's flat in Rochdale.</p>
 <p>The government wants to extend it to private renting. The <a href="{cons}" rel="noopener">consultation</a> is open until 31 December 2026. No start date has been set, and the consultation says 2027 is the earliest it could feasibly begin.</p>
 <p class="sofa-small">Checked on GOV.UK on {LAW_CHECKED}. This page is general information, not legal advice.</p></div></div></section>
<section id="planner"><div class="wrap"><div class="head"><div><p class="kicker">Free planner</p><h2>Had a damp report? Start here</h2><p class="lead">Tick what the tenant told you. You will see which parts look like a window job, who to call for the rest, and dates to aim for.</p></div></div>
 <div class="dp"><form class="dp-form" id="dp-form" novalidate>
  <fieldset><legend>1. What has been reported?</legend><div class="dp-opts">{sign_h}</div></fieldset>
  <fieldset><legend>2. Is anyone in danger right now?</legend><p class="dp-hint">For example, an outside window or door that is broken and can't be secured, or water near electrics.</p>
   <div class="dp-pair"><label class="dp-opt"><input type="radio" name="risk" value="no" checked><span>No</span></label><label class="dp-opt"><input type="radio" name="risk" value="yes"><span>Yes</span></label></div></fieldset>
  <div class="dp-two"><div class="fld"><label for="dp-date">3. Date you were told</label><input type="date" id="dp-date" name="date" min="2026-01-01" max="2029-06-30"></div>
   <div class="fld"><label for="dp-pc">Property postcode <span class="opt">(optional)</span></label><input type="text" id="dp-pc" name="postcode" maxlength="10" autocomplete="off" placeholder="e.g. IG1 1AA"></div></div>
  <button type="submit" class="btn btn-primary">Show my plan</button><p class="dp-err" id="dp-err" role="alert" hidden></p>
  <p class="sofa-small">Nothing you enter is saved or sent to us unless you choose to send it on WhatsApp.</p></form>
  <div class="dp-out" id="dp-out" tabindex="-1" aria-live="polite"><p class="dp-empty">Your plan will show here.</p></div></div></div></section>
<section class="tint"><div class="wrap"><div class="head"><div><p class="kicker">Window check</p><h2>What we look at</h2></div></div><ul class="care-cards">{check_h}</ul>
 <p class="care-note">You get photos and a short written note for each window: what we found, what we would repair and the price. Send photos first and we will tell you, free of charge, whether a visit is worth it. If you need us to visit and write it up, we agree that with you first.</p></div></section>
<section><div class="wrap"><div class="head"><div><p class="kicker">Time limits</p><h2>What social landlords must do today</h2><p class="lead">The consultation uses these times as its starting point for private renting. The final rules may be different.</p></div></div>
 <div class="care-report"><table><thead><tr><th scope="col">Step</th><th scope="col">Time limit</th><th scope="col">Where windows come in</th></tr></thead><tbody>{row_h}</tbody></table></div>
 <p class="care-note">Source: <a href="{guid}" rel="noopener">GOV.UK guidance for social landlords</a>.</p></div></section>
<section class="tint"><div class="wrap two"><div class="prose"><h2>Three things worth doing now</h2>
 <ol><li><b>Write down the date of every report.</b> The time limits run from the day the landlord knew.</li><li><b>Ask for photos the same day.</b> A picture taken in the morning often shows whether it is the glass, the frame or the wall.</li><li><b>Agree approval limits with your landlords.</b> Small repairs then don't wait for a reply.</li></ol>
 <h2>Questions from agents and landlords</h2>{faq_html(faqs, R)}</div>
 <aside class="side"><div class="box navy"><h3>Send us a report</h3><p>Send the property postcode, photos of the windows and your work order number. We can arrange access with the tenant.</p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp us</a><a class="btn btn-light" href="mailto:{EMAIL}">Email us</a></div>
 <div class="box"><h3>Related pages</h3><p><a class="link" href="{R}landlords-letting-agents/">Repairs for landlords and agents</a></p><p><a class="link" href="{R}trickle-vent-fitting/">Trickle vent fitting</a></p><p><a class="link" href="{R}services/misted-glass-replacement/">Misted glass replacement</a></p><p><a class="link" href="{R}services/draughty-window-seal-replacement/">Window seal replacement</a></p></div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p></div></aside></div></section>
{cta_band(R)}"""
    desc = "Is a damp or mould report a window job? Free planner for London letting agents, plus what Awaab's Law could mean for private renting. Call 07399 331633."
    page(path, "Awaab's Law for Letting Agents: Damp & Window Checks", desc, body, schema=[crumbs_schema(cr), faq_schema(faqs),
         {"@context": "https://schema.org", "@type": "Service", "name": "Window and condensation checks for letting agents", "serviceType": "Window inspection and repair", "description": desc,
          "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}], og="ba-misted-glass-6-before", priority="0.8", scripts=("damp-planner.js",))

def topic_page(path, crumb, h1, line, lead, wa_msg, points, hero, sections, faqs, faq_title, ask, related, title, desc, service, stype, og, parent=None, second=None, scripts=()):
    """Shared frame for the topic pages below (blocks of flats, restrictors, conservatory repairs, leaks)."""
    from urllib.parse import quote
    R = "../"
    cr = [("Home", ""), parent or ("Services", "services/"), (crumb, path)]
    wa = f"https://wa.me/{WHATSAPP}?text=" + quote(wa_msg)
    speed = "".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in points)
    rel = "".join(f'<p><a class="link" href="{R}{p}">{n}</a></p>' for n, p in related)
    body = f"""<section class="phero"><div class="wrap phero-grid">
 <div>{crumbs_html(R, cr)}<h1>{h1}</h1>
  <p class="price-line">{line}</p>
  <div class="btn-row phero-cta"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp a photo</a>{second or f'<a class="btn btn-primary" href="tel:{PHONE_TEL}">{ic("phone")}Call {PHONE_DISPLAY}</a>'}</div>
  <ul class="speed">{speed}</ul>
  <p class="lead">{lead}</p></div>
 <div>{hero}</div>
</div></section>
{sections}
<section><div class="wrap two"><div class="prose"><h2 style="margin-top:0">{faq_title}</h2>{faq_html(faqs, R)}</div>
 <aside class="side"><div class="box navy"><h3>{ask[0]}</h3><p>{ask[1]}</p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic("wa")}WhatsApp us</a><a class="btn btn-light" href="mailto:{EMAIL}">Email us</a></div>
 <div class="box"><h3>Related pages</h3>{rel}</div>
 <div class="box"><h3>Opening hours</h3><p style="color:var(--ink-2)">{HOURS_TEXT}</p><a class="link" href="tel:{PHONE_TEL}" style="margin-top:.6rem">{ic("phone")}{PHONE_DISPLAY}</a></div></aside></div></section>
{cta_band(R)}"""
    page(path, title, desc, body, schema=[crumbs_schema(cr), faq_schema(faqs, R),
         {"@context": "https://schema.org", "@type": "Service", "name": service, "serviceType": stype, "description": desc,
          "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "City", "name": "London"}, "url": DOMAIN + "/" + path}], og=og, priority="0.8", scripts=scripts)

def _cards(items): return '<ul class="care-cards">' + "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in items) + "</ul>"
def _steps(items): return '<ol class="steps">' + "".join(f'<li class="rv"><b>{a}</b><p>{t}</p></li>' for a, t in items) + "</ol>"
def _table(heads, rows):
    """Table that turns into cards on a phone (data-l is the label shown there)."""
    return ('<div class="care-report"><table><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>"
            + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f'<td data-l="{h}">{c}</td>' for h, c in zip(heads[1:], r[1:])) + "</tr>" for r in rows) + "</tbody></table></div>")
def _head(kicker, h2, lead=""): return f'<div class="head"><div><p class="kicker">{kicker}</p><h2>{h2}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div></div>'
def _hero_img(R, name, alt, cap): return f'<div class="vent-pic">{img(R, name, alt, eager=True)}</div><p class="sofa-cap">{cap}</p>'

def build_blocks_of_flats():
    """Block managers, freeholders and residents' companies. No insurance amount, no fire door or compliance claims."""
    R = "../"
    jobs = [("Stairwell and landing windows", "Hinges, handles, locks and seals on windows nobody looks after until they stop closing."),
            ("Broken or misted glass", "In shared areas or inside a flat. We can board up the same day and change the unit in the existing frame."),
            ("Windows in several flats", "Send one list. We visit the flats together where we can and price each one on its own line."),
            ("uPVC and French doors", "Dropped doors, worn hinges and locks that will not catch on uPVC doors, plus new glass in most doors.")]
    steps = [("Send the job", "The block address, flat numbers, photos, your order number and any approval limit."),
             ("We arrange access", "We contact residents ourselves if you give us their details, or work through your caretaker."),
             ("One clear quote", "Each window, door or flat has its own price, so you can see what belongs to the building and what belongs to a flat."),
             ("Photos and invoice", "You get before and after photos for your records, and an invoice to the company you name.")]
    faqs = [("Who pays for a window repair, the flat owner or the building?", "It depends on the lease. In some blocks the leaseholder looks after the glass and the building looks after the frame. In others one side is responsible for both. Please check the lease before you book. Tell us who is paying for what and we will split the quote and the invoices to match."),
            ("Can you work on upper floors?", "Often, yes. Many glass units, hinges and handles can be changed from inside the flat. If a window can only be reached from outside, we tell you before you book and show any access cost separately."),
            ("How fast can you deal with broken glass?", "We can board up the same day and usually measure on the same visit. Standard glass is usually fitted the next day. Toughened glass normally takes 3 to 4 days."),
            ("Do you charge VAT or a call-out fee?", "Neither. We are not VAT registered, so no VAT is added, and quotes and call-outs are free."),
            ("Are you insured?", "Yes, we hold public liability insurance. Ask us for the details when you send the job."),
            ("Can we have an account with monthly payment?", "Ask us. We agree payment terms with you before the first job."),
            ("Can you replace all the windows in a block?", f'We can quote for <a href="{R}services/new-windows-doors/">new windows and doors</a>. FENSA certification is available through our registered partner when we supply and install them. Tell us how many floors the building has, because taller blocks can need extra approvals before work starts.')]
    sections = f"""<section class="tint"><div class="wrap">{_head("What we fix", "Jobs we do in blocks of flats")}{_cards(jobs)}
 <p class="care-note">One handle or one window is fine. You do not need to save up a big job.</p></div></section>
<section><div class="wrap">{_head("How it works", "From your email to a closed job")}{_steps(steps)}</div></section>
<section class="tint"><div class="wrap">{_head("Example quote", "Priced line by line", "Managing agents often need to know which cost sits with the service charge and which sits with a flat. This is how we lay it out.")}
 <div class="care-report"><p class="care-tag">Example layout only, not a real building</p>{_table(["Where", "What we found", "Suggested repair", "Charge to"], [("Stairwell, second floor", "Hinges worn, window will not close", "New pair of hinges", "Building"), ("Flat 6, bedroom", "Misted between the panes", "New glass unit in the same frame", "Flat 6"), ("Flat 9, kitchen", "Handle spins", "New handle", "Flat 9")]).replace('<div class="care-report">', "", 1).rsplit("</div>", 1)[0]}</div>
 <p class="care-note">Each line on your quote has a price beside it. Typical fitted prices are on our <a href="{R}repair-prices/">repair price guide</a>.</p></div></section>
<section><div class="wrap two"><div class="prose"><h2 style="margin-top:0">What we leave to other firms</h2>
 <p>It saves everyone time to say this early. We do not repair:</p><ul><li>fire doors, door closers and entry phone systems</li><li>composite front doors</li><li>sliding door rollers and tracks</li><li>skylights and pitched-roof windows</li></ul>
 <p>Many flat front doors are fire doors, so please check with your fire risk assessor or a fire door specialist before anyone changes one.</p></div>
 <aside class="side"><div>{_hero_img(R, "ba-toughened-window-after", "New toughened glass unit fitted in an upper-floor window, with a cable restrictor on the bottom opening", "One of our jobs: new toughened glass in an upper-floor window.").replace('fetchpriority="high"', 'loading="lazy" decoding="async"')}</div><div class="box"><h3>Upstairs windows and children</h3><p style="color:var(--ink-2)">We also fit <a href="{R}window-restrictor-fitting/" style="text-decoration:underline;font-weight:600">window restrictors</a>, so a window opens for air but not wide enough to climb through.</p></div></aside></div></section>"""
    topic_page("block-management-window-repairs/", "Blocks of flats", "Window and door repairs for blocks of flats in London", "For block managers, freeholders and residents' companies.",
               "A stairwell window that will not shut, a misted unit in flat 6, a broken pane by the entrance. Send us the list and get one quote back.",
               "Hi Sam, we manage a block of flats and need a window or door repair.\nBlock address and postcode: ____\nFlat or area: ____\nWhat needs doing: ____\nI'll attach photos.",
               ["<b>Priced from photos</b>, with no call-out charge", "<b>No VAT added</b>, because we are not VAT registered", "<b>Public liability insured</b>, open 7 days, 7am to 10pm"],
               _hero_img(R, "illus-block-of-flats", "Illustration of a four-storey brick block of flats in London with white uPVC windows, a glazed stairwell and a white communal entrance door", "Illustration of a typical London block."),
               sections, faqs, "Questions from block managers", ("Send us a job", "Block address, photos, your order number and your approval limit. We ask before doing any work above it."),
               [("Repairs for landlords and agents", "landlords-letting-agents/"), ("Broken glass and board-up", "services/emergency-glass-replacement/"), ("Misted glass replacement", "services/misted-glass-replacement/"), ("Repair prices", "repair-prices/")],
               "Window & Door Repairs for Blocks of Flats in London", "Window, door and glass repairs for block managers and freeholders in London. Priced flat by flat from photos. No VAT, no call-out charge. 07399 331633.",
               "Window and door repairs for blocks of flats", "Window and door repair", "illus-block-of-flats", parent=("Landlords and letting agents", "landlords-letting-agents/"))

def build_restrictors():
    """Window restrictors for homes and rented flats. No price until Sam sets one. DHS facts checked on GOV.UK Dec 2026."""
    R = "../"
    dhs = "https://www.gov.uk/government/consultations/consultation-on-a-reformed-decent-homes-standard-for-social-and-privately-rented-homes/outcome/the-new-decent-homes-standard-policy-statement"
    newham = "https://www.newham.gov.uk/keepingchildrensafearoundwindows"
    places = [("Children's bedrooms", "Above all where a bed, a cot or a toy box sits under the window."), ("Upper-floor flats", "Any window a child could reach that opens over a drop."),
              ("Landings and stairs", "Low windows at the top of the stairs are easy to forget."), ("Homes with cats", "A small gap lets air in and makes it harder for a cat to get out.")]
    types = [("Cable with a key", "A short steel cable joins the opening part to the frame. It unlocks with a key for cleaning.", "Rented homes and rooms where the window should stay restricted"),
             ("Catch with a push release", "A metal arm in the side gap stops the window at a small opening. An adult presses it to open the window fully.", "Bedrooms where you may need the window in an emergency"),
             ("Locking handle", "Not a restrictor. It keeps the window shut until you turn the key.", "Windows that never need to be open")]
    steps = [("Count the windows", "Tell us how many, which floor and what they are made of. Send one photo of each type, open and closed."),
             ("Choose the type", "We suggest what suits the frame, who lives there and whether the window is a way out in a fire."),
             ("We fit and test", "We fix it to the frame, open the window against it and measure the gap."), ("You try it", "You release and reset it yourself before we go, and keep the keys if it has them.")]
    faqs = [("How far should a restricted window open?", f'No more than 100 mm, or about 4 inches, is the usual guide where children are around. <a href="{newham}" rel="noopener">Newham Council</a> gives the same figure to parents.'),
            ("Can you fit them to my existing windows?", "Usually, yes, on uPVC and aluminium windows that open outwards. Some frames are too slim or too worn to hold the screws. Send a photo and we will tell you before you book."),
            ("What if the window is our fire escape?", "Tell us before we fit anything. A window you might need to climb out of should not depend on finding a key. We would use a type an adult can release quickly by hand, or leave that window alone."),
            ("Do landlords have to fit window restrictors?", f'The new <a href="{dhs}" rel="noopener">Decent Homes Standard</a> for rented homes in England will ask for child-resistant restrictors on windows with a fall risk. It is due to apply from 2035. Landlords already have to deal with serious hazards today, so a low window over a drop is worth sorting now.'),
            ("I am a tenant. Can I have them fitted?", "Ask your landlord or agent first, because the fixings go into the frame. We are happy to quote them directly."),
            ("Will a restrictor stop a burglar?", "It is made to stop falls, not break-ins. Close and lock ground-floor windows when you go out."),
            ("How much does it cost?", "It depends on the type and how many windows you have. We give you a price from your photos before you book, and there is no call-out charge.")]
    sections = f"""<section class="tint"><div class="wrap">{_head("Where they help", "Windows worth checking first")}{_cards(places)}
 <p class="care-note">A restrictor is a back-up. Keep beds and chairs away from windows, and do not leave young children alone in a room with a window open.</p></div></section>
<section><div class="wrap">{_head("Types", "Which restrictor suits your window?")}{_table(["Type", "How it works", "Good for"], types)}</div></section>
<section class="tint"><div class="wrap">{_head("Fitting", "What happens when you book")}{_steps(steps)}</div></section>
<section><div class="wrap two"><div class="prose"><h2 style="margin-top:0">Rented homes: what is changing</h2>
 <p>The government's new Decent Homes Standard will cover social and private rented homes in England from 2035. It says a window has a fall risk for children when all of these are true:</p>
 <ul><li>the drop from the inside floor to the outside is more than 600 mm</li><li>the window can open more than 100 mm</li><li>the guarding is less than 1,100 mm above the floor inside</li><li>there is no working restrictor</li></ul>
 <p>The restrictor also has to be one that an adult can override. You can <a href="{dhs}" rel="noopener">read the policy on GOV.UK</a>. We last checked it in December 2026. This is general information, not legal advice.</p></div>
 <aside class="side"><div class="box"><h3>Care homes</h3><p style="color:var(--ink-2)">The guidance is different for care settings. See <a href="{R}care-home-window-repairs/" style="text-decoration:underline;font-weight:600">window restrictors for care homes</a>.</p></div></aside></div></section>"""
    topic_page("window-restrictor-fitting/", "Window restrictors", "Window restrictors fitted in London homes and flats", "Fresh air in, without the window opening wide enough to climb through.",
               "A window restrictor holds the window at a small gap until an adult releases it. We supply and fit them to the windows you already have.",
               "Hi Sam, I'd like window restrictors fitted.\nPostcode: ____\nNumber of windows: ____\nWhich floor: ____\nI'll attach photos of the windows open and closed.",
               ["<b>Fitted to your existing windows</b> if the frames are sound", "<b>Price agreed first</b>, with no call-out charge", "<b>Parts guaranteed for 5 years</b>"],
               _hero_img(R, "illus-window-restrictor-home", "Illustration of a white cable window restrictor with a key lock holding an upstairs bedroom window open at a small gap", "Illustration: a cable restrictor with a key."),
               sections, faqs, "Window restrictor questions", ("Get a price from photos", "Send your postcode, the number of windows and a photo of one open and one closed."),
               [("Window handles and locks", "services/window-handle-lock-repair/"), ("Repairs for landlords and agents", "landlords-letting-agents/"), ("Blocks of flats", "block-management-window-repairs/"), ("Window hinge repair", "services/window-hinge-repair/")],
               "Window Restrictor Fitting London | Child Safety", "Window restrictors supplied and fitted to existing windows in London homes, flats and rentals. Price from photos, no call-out charge. Call 07399 331633.",
               "Window restrictor fitting", "Window restrictor installation", "illus-window-restrictor-home")

def build_conservatory_repairs():
    """Glass, windows and doors in an existing conservatory. Roofs are NOT repaired. Prices are the ones already on /repair-prices/."""
    R = "../"
    faults = [("Misted panes", "Cloudy between the two sheets of glass, where you cannot wipe it."), ("Cracked or broken glass", "One pane can be changed on its own. The frame and the rest stay as they are."),
              ("Doors that drag or won't lock", "French doors drop with age and stop lining up with the locks."), ("Windows that let in a draught", "Worn hinges and flat seals stop the small top openers closing tight.")]
    prices = [("Window glass unit", "£100 to £250", "Depends on size"), ("Small toughened window unit", "From £140", "For low windows"), ("Toughened glass for a uPVC door, standard size", "£250 to £350", "Each door"),
              ("Window hinges, one pair", "£150 to £250", "Depends on size"), ("Window handle", "From £60", "Loose, snapped or no key"), ("Door gearbox", "From £190", "If the lock has failed")]
    faqs = [("Do you repair conservatory roofs?", "No. We do not repair or replace roof panels, polycarbonate sheets, roof glass or gutters, and we do not fix roof leaks. A conservatory roof company is the right call for that. We look after the glass, windows and doors below the roof."),
            ("Can you change just one pane?", "Yes. We measure that pane, have a new unit made and fit it in the same frame."),
            ("Will the new pane match the others?", "We match clear or patterned glass as closely as we can. Older panes can have a slightly different tint, so tell us if they all sit side by side and you want them to look the same."),
            ("Does conservatory glass have to be toughened?", f'Glass in doors, beside doors and close to the floor has to be safety glass. Many conservatories have a lot of it. We check each opening when we measure. Read more about <a href="{R}services/toughened-safety-glass/">toughened and safety glass</a>.'),
            ("How long does it take?", "Once we have measured, standard units are usually quick. Toughened glass normally takes 3 to 4 days to make. Most fitting is done in one visit."),
            ("Do I need to move anything?", "Please clear about a metre in front of the glass and take down any blinds fixed to that frame before we arrive."),
            ("Is it worth repairing an old conservatory?", f'If the frames are straight and solid, new glass, hinges and seals usually make sense. If the frames or the roof have failed, we will say so. We also build <a href="{R}services/conservatories/">new conservatories</a>.')]
    sections = f"""<section class="tint"><div class="wrap">{_head("What we fix", "Common conservatory faults")}{_cards(faults)}</div></section>
<section><div class="wrap">{_head("Guide prices", "What it costs, fitted", "These are the same guide prices we use for any window or door. The final price depends on size, glass type, access and your location.")}
 {_table(["Repair", "Price", "Notes"], prices)}
 <p class="care-note">No VAT is added and there is no call-out charge. See the full <a href="{R}repair-prices/">repair price guide</a>. Got several misted panes? Send them all in one message and we will price them together.</p></div></section>
<section class="tint"><div class="wrap"><div class="law-box"><p class="kicker">Before you message us</p><h2>We do not repair conservatory roofs</h2>
 <p>Water dripping from the ceiling, slipped roof panels and blocked gutters need a conservatory roof company. If water is coming in <b>beside a window or door</b>, that may be one for us. See <a href="{R}leaking-window-door-repair/">leaking windows and doors</a>.</p></div></div></section>
<section><div class="wrap">{_head("Photos", "What to send us for a price")}{_steps([("The whole side", "Stand back so we can see every pane and door on that side."), ("The problem pane", "A close-up, with a tape measure across it if you have one."), ("The corner of the glass", "Look for a small etched stamp. It tells us if the glass is toughened."), ("Your postcode", "Add it to the message, and we will come back with a price or a question.")])}</div></section>
<section class="ba-sec"><div class="wrap"><div class="ctitle"><h2>Misted glass we have replaced</h2><p>Real jobs, photographed before and after. Tap a photo to enlarge it.</p></div>{ba_cards(R, [x for x in ba_items() if x["b"] in ("ba-misted-glass-4-before", "ba-misted-glass-6-before")])}{view3d_card(R, "See how one pane is changed", "A short 3D view of a window. Conservatory glass is changed the same way: new glass, same frame.")}</div></section>"""
    topic_page("conservatory-glass-door-repairs/", "Conservatory repairs", "Conservatory glass, window and door repairs in London", "Misted or broken panes from £100 fitted. Your frames stay.",
               "Most tired conservatories do not need replacing. We change the glass, put the doors and windows right, and leave the frame where it is.",
               "Hi Sam, I need a repair in my conservatory.\nPostcode: ____\nProblem: misted glass / broken glass / door / window\nNumber of panes: ____\nI'll attach photos.",
               ["<b>One pane or many</b>, made to measure", "<b>New glass guaranteed for 10 years</b>, other parts for 5", "<b>No call-out charge</b> and no VAT added"],
               f'<div style="border-radius:16px;overflow:hidden">{img(R, "card-misted-glass-panes", "Four misted window panes before, and the same window with clear new glass after", eager=True)}</div><p class="sofa-cap">One of our jobs, in a home window. We change conservatory glass the same way: new glass, same frame.</p>',
               sections, faqs, "Conservatory repair questions", ("Get a price from photos", "Send your postcode, one photo of the whole side and one of the pane or door."),
               [("Misted glass replacement", "services/misted-glass-replacement/"), ("French and patio door repair", "services/patio-door-repair/"), ("Toughened and safety glass", "services/toughened-safety-glass/"), ("New conservatories", "services/conservatories/")],
               "Conservatory Glass Replacement & Door Repairs London", "Misted or broken conservatory glass replaced, and doors and windows repaired, across London. Frames kept. Guide prices online. Call 07399 331633.",
               "Conservatory glass, window and door repairs", "Conservatory repair", "card-misted-glass-panes", scripts=("view3d.js?v=3",))

def build_leaks():
    """Rain coming in at a window or door. Honest about leaks that are not the window."""
    R = "../"
    rows = [("On the sill after wind and rain", "Flat or shrunken seals, or a window that no longer pulls in tight", "New seals, and hinges or locks adjusted"),
            ("Where the frame meets the wall", "The outside sealant has cracked or come away", "Old sealant cut out and the joint resealed"),
            ("From the bottom of the frame", "The drainage slots are blocked, so rain fills the frame", "Slots cleared so the rain can drain out"),
            ("Around the edge of the glass", "A loose bead or a worn glass seal", "Glass reseated with new seals"),
            ("Under or beside a door", "The door has dropped, or its seal has worn", "Door realigned and the seal renewed"),
            ("Between the two panes", "The glass unit has failed. It is not a rain leak", f'<a href="{R}services/misted-glass-replacement/">New glass unit</a> in the same frame'),
            ("On the glass on dry, cold mornings", "Condensation from the air in the room", f'<a href="{R}blog/condensation-on-windows-inside-outside-between/">More air and heat</a>, sometimes a <a href="{R}trickle-vent-fitting/">trickle vent</a>'),
            ("A stain above the window", "Often the wall, a gutter or the roof", "Usually a builder or roofer, not us")]
    now = [("Take a photo while it is wet", "Show where the water first appears, not only where it ends up."), ("Note the weather", "Does it happen in all rain, or only when the wind blows one way?"),
           ("Look at the drainage slots", "Find the small slots low down on the outside of the frame. Brush away dirt you can reach safely."), ("Keep water off electrics", "If it is near a socket or a light, stay clear of it and call an electrician.")]
    faqs = [("Do I need a new window if it leaks?", "Not usually. Most leaks come from seals, sealant or drainage, and the frame stays. If the frame has cracked or warped, we will tell you."),
            ("Can I just seal it with silicone?", "Please don't block the slots at the bottom of the frame. They are there to let rain out. Covering them can send water into the room instead."),
            ("Can you find the leak from a photo?", "Often we can narrow it down. Some leaks only show in wind and rain, so we may need to look at the window before we can price the repair."),
            ("What if it is not the window?", "We tell you what we saw and which trade to call. There is no call-out charge."),
            ("My sliding door leaks at the track. Can you help?", "We do not repair sliding door tracks or rollers. We can look at the glass, the seals and the sealant around the frame."),
            ("Do you fix leaking skylights or conservatory roofs?", f'No. For windows and doors in a conservatory, see <a href="{R}conservatory-glass-door-repairs/">conservatory repairs</a>.'),
            ("How much does it cost?", "It depends on the cause and how easy the outside is to reach. We agree the price with you before any work starts.")]
    sections = f"""<section class="tint"><div class="wrap">{_head("Find the cause", "Where does the water show up?", "Match what you see. It tells us both where to look first.")}{_table(["Where you see it", "Likely cause", "What we do"], rows)}</div></section>
<section><div class="wrap">{_head("Before we come", "Four things that help")}{_cards(now)}</div></section>
<section class="tint"><div class="wrap">{_head("How it works", "From wet sill to dry sill")}{_steps([("Send photos", "The wet area, the whole window and the outside if you can reach it."), ("We check", "We look at the seals, the glass, the slots and the joint with the wall."), ("You get a price", "One cause, one price, agreed before we start."), ("We fix it", "We check the repair, clear up and show you what we changed.")])}</div></section>"""
    topic_page("leaking-window-door-repair/", "Leaking windows and doors", "Leaking window and door repair in London", "Rain coming in? It is often a seal, a blocked slot or the outside sealant.",
               "A leak does not always mean a new window. We find where the water gets in and repair that part. If it is the wall or the roof, we say so.",
               "Hi Sam, water is coming in at my window / door.\nPostcode: ____\nWhere I see it: ____\nOnly in wind and rain: yes / no\nI'll attach photos.",
               ["<b>We look for the cause first</b>, then price the repair", "<b>No call-out charge</b>, even if it is not the window", "<b>Parts guaranteed for 5 years</b>"],
               _hero_img(R, "illus-leaking-window-sill", "Illustration of rainwater on the inside sill below a white uPVC window with a worn corner seal", "Illustration: rainwater on the inside sill."),
               sections, faqs, "Leaking window questions", ("Send us the leak", "A photo while it is wet is best. Add your postcode and which floor the window is on."),
               [("Draughty windows and seals", "services/draughty-window-seal-replacement/"), ("Window hinge repair", "services/window-hinge-repair/"), ("uPVC door repairs", "services/upvc-door-repairs/"), ("Conservatory repairs", "conservatory-glass-door-repairs/")],
               "Leaking Window & Door Repair London | uPVC", "Water coming through a window or door? We find the cause and repair seals, sealant, drainage or hinges across London. No call-out charge. 07399 331633.",
               "Leaking window and door repair", "Window and door repair", "illus-leaking-window-sill")

def build_survey_report():
    """For home buyers whose survey flags windows or doors: tick what it says, see our published guide prices, send it on WhatsApp.
    Tool: src/assets/survey-estimate.js. It reads the prices from the data-lo / data-hi set here, so keep SURVEY_ITEMS the same as build_prices()."""
    R = "../"
    # key, what the report says, what it counts, price from, price to ("" = no upper guide, both "" = priced from photos)
    SURVEY_ITEMS = [
        ("Windows", [("misted", "Misted or failed double glazing in a window", "panes", 100, 250), ("cracked", "Cracked or broken window glass", "panes", 100, 250),
                     ("safety", "Low window without safety glass (small pane)", "panes", 140, ""), ("hinges", "Window has dropped or won’t close properly", "windows", 80, 250),
                     ("handle", "Window handle broken or key missing", "handles", 60, ""), ("mech", "Window won’t open or lock", "windows", 150, ""), ("seals", "Worn seals, draughts or gaps in sealant", "windows", "", "")]),
        ("Doors", [("doorglass", "Misted or broken glass in a uPVC door", "panes", 250, 350), ("bifold", "Misted or broken glass in a bifold door", "panels", 250, 350), ("sliding", "Misted or broken glass in a sliding door", "panes", 250, 450),
                   ("lock", "Door won’t lock", "doors", 190, ""), ("rubs", "Door has dropped or rubs on the frame", "doors", "", "")])]
    def row(k, label, unit, lo, hi):
        opts = "".join(f'<option value="{n}">{n}</option>' for n in range(1, 21))
        return (f'<div class="sv-row"><label class="dp-opt"><input type="checkbox" name="item" value="{k}" data-lo="{lo}" data-hi="{hi}" data-label="{esc(label)}" data-unit="{unit}"><span>{esc(label)}</span></label>'
                f'<label class="sv-qty" hidden><span>How many {unit}?</span><select name="qty-{k}">{opts}</select></label></div>')
    form = "".join(f'<fieldset><legend>{i}. {g}</legend><div class="dp-opts">{"".join(row(*x) for x in items)}</div></fieldset>' for i, (g, items) in enumerate(SURVEY_ITEMS, 1))
    rows = [("“Failed” or “misted” double glazing", "The seal round the glass has gone, so mist sits between the panes", f'<a href="{R}services/misted-glass-replacement/">New glass unit</a>. The frame stays', "£100 to £250 a pane"),
            ("“Windows bind, drop or do not close”", "Worn hinges, or a sash that has moved", f'<a href="{R}services/window-hinge-repair/">New hinges</a> and adjustment', "£150 to £250 a pair"),
            ("“Defective handles or locks”", "A snapped handle, a lost key or a failed mechanism", f'<a href="{R}services/window-handle-lock-repair/">New handle or mechanism</a>', "Handle from £60, mechanism from £150"),
            ("“Safety glass could not be confirmed”", "No safety mark was seen on low glass or a door", "We look for the mark, and fit toughened glass if it is needed", "Small window unit from £140, uPVC door £250 to £350"),
            ("“Doors require easing or repair”", "The door has dropped, or its gearbox has worn", f'<a href="{R}services/upvc-door-repairs/">Realign the door</a> or fit a <a href="{R}services/door-lock-repair/">new gearbox</a>', "Gearbox from £190, alignment priced from photos"),
            ("“Seals or sealant have deteriorated”", "Draughts, or rain getting in round the frame", f'<a href="{R}services/draughty-window-seal-replacement/">New seals</a> or fresh sealant', "Priced from photos"),
            ("“Windows are nearing the end of their life”", "Sometimes true. Sometimes it is only the glass or the hinges", f'We tell you which can be repaired and quote for <a href="{R}services/new-windows-doors/">new ones</a> only where needed', "Priced from photos")]
    send = [("The page about windows and doors", "A screenshot is fine. Cover any names or details you don’t want to share."), ("Photos of the problem", "Use the ones in the report, or ask the estate agent for some."),
            ("A rough count", "How many panes, windows or doors. Tell us which floor they are on."), ("Your date", "Tell us if you need the figure before you exchange contracts.")]
    faqs = [("Can you quote before I own the house?", "Yes. We can price many repairs from the report and clear photos. If we need to measure or look closer, the seller or their estate agent has to agree to a visit."),
            ("Is the guide price a quote?", "No. It adds up our normal prices for what you tick. Size, type of glass, access and location change the figure. Your written quote comes after we have seen photos or visited."),
            ("Can I show your quote to the seller?", "Yes, it is yours to use. Whether the seller fixes the problem or changes the price is between you, and your solicitor or estate agent can help with that."),
            ("The report says to replace all the windows. Is that right?", f'It depends on the frames. If they are sound, new glass, hinges or seals are often enough. See <a href="{R}blog/misted-double-glazing-how-to-fix-it/">how misted glass is fixed</a>, or send us photos and we will tell you what we think.'),
            ("There is no FENSA certificate. Can you give me one?", 'Not for windows somebody else fitted. Ask the seller first. <a href="https://www.fensa.org.uk/selling-your-home" rel="noopener">FENSA</a> can help with copies of its own certificates. If there is no record, ask your solicitor or the council’s building control team.'),
            ("Do you replace the survey?", "No. We look at windows, doors and glass only. Your surveyor looks at the whole house."),
            ("I am a surveyor or an estate agent. Can I send this page to a client?", "Yes, please do. It is free to use and there is no sign-up.")]
    tool = f"""<section class="tint" id="estimate"><div class="wrap">{_head("Free guide price", "What did your survey find?", "Tick what the report mentions. You will see a guide price from our own price list, then you can send it to us.")}
 <div class="dp"><form class="dp-form" id="sv-form" novalidate>{form}
  <div class="dp-two"><div class="fld"><label for="sv-who">3. Who is asking?</label><select id="sv-who" name="who"><option value="I’m buying the property">I’m buying</option><option value="I’m selling the property">I’m selling</option><option value="I already own the property">I already own it</option><option value="I’m a surveyor or estate agent">Surveyor or estate agent</option></select></div>
   <div class="fld"><label for="sv-pc">Property postcode <span class="opt">(optional)</span></label><input type="text" id="sv-pc" name="postcode" maxlength="10" autocomplete="off" placeholder="e.g. IG1 1AA"></div></div>
  <button type="submit" class="btn btn-primary">Show my guide price</button><p class="dp-err" id="sv-err" role="alert" hidden></p>
  <p class="sofa-small">Nothing you enter here is saved. We only see it if you send it on WhatsApp.</p></form>
  <div class="dp-out" id="sv-out" tabindex="-1" aria-live="polite"><p class="dp-empty">Your guide price will show here.</p><noscript><p>Our prices are on the <a href="{R}repair-prices/">repair price list</a>.</p></noscript></div></div></div></section>"""
    ba = f"""<section class="ba-sec"><div class="wrap"><div class="ctitle"><h2>Misted glass, before and after</h2><p>Two of our own jobs. The frames stayed and only the glass was changed. Tap a photo to enlarge it.</p></div>{ba_cards(R, [x for x in ba_items() if x["b"] in ("ba-misted-glass-3-before", "ba-misted-glass-6-before")])}</div></section>"""
    sections = f"""{tool}
{ba}
<section class="tint"><div class="wrap">{_head("In plain English", "What the report says, and what it usually means")}{_table(["In the report", "What it usually means", "What we do", "Guide price"], rows)}
 <p class="care-note">Prices include supply and fitting and are a guide. See the full <a href="{R}repair-prices/">repair price list</a>.</p></div></section>
<section><div class="wrap">{_head("The numbers in your report", "What do the condition ratings mean?", "RICS home surveys give each part of the house a rating.")}{_cards([("Rating 3", "Serious, or needs repair, replacement or a closer look urgently. Get a price before you commit."), ("Rating 2", "Needs repair or replacement, but not serious or urgent."), ("Rating 1", "No repair needed now. Normal upkeep only."), ("NI", "Not inspected. Ask your surveyor why, then ask for photos.")])}
 <p class="care-note">Based on the <a href="https://www.rics.org/content/dam/ricsglobal/documents/standards/description_of_the_rics_home_survey_level_2.pdf" rel="noopener">RICS Home Survey description</a>.</p></div></section>
<section class="tint"><div class="wrap">{_head("For a written quote", "What to send us")}<div class="sv-send"><figure>{img(R, "illus-survey-report-windowsill", "Illustration of a survey report and a phone on a windowsill beside a misted window")}<figcaption class="sofa-cap">Illustration: take a photo of the page and the window.</figcaption></figure>{_cards(send)}</div></div></section>"""
    topic_page("survey-report-window-repairs/", "Survey report repairs", "Survey found window or door problems? Get a repair price", "Misted glass from £100, hinges from £150 a pair, handles from £60. Fitted.",
               "Your survey tells you what is wrong. It rarely tells you what it costs. Tick the problems below for a guide price, then send us the page for a written quote.",
               "Hi Sam, a home survey report has flagged the windows or doors.\nProperty postcode: ____\nWhat it says: ____\nI need the quote by: ____\nI'll attach the page from the report and any photos.",
               ["<b>Free guide price</b> in under a minute", "<b>Free written quote</b> within 24 hours of clear photos", "<b>No call-out charge</b>, and we say so if a repair will do"],
               _hero_img(R, "illus-survey-report-couple", "Illustration of a couple holding a home survey report and looking at a misted window", "Illustration: a home buyer’s survey has flagged a misted window."), sections, faqs, "Questions from home buyers", ("Send us the page", "Send the windows and doors page from your report, any photos and the property postcode."),
               [("Repair price list", "repair-prices/"), ("Misted glass replacement", "services/misted-glass-replacement/"), ("Window hinge repair", "services/window-hinge-repair/"), ("Leaking windows and doors", "leaking-window-door-repair/")],
               "Home Survey Window & Door Repair Costs | London", "Home survey flagged misted glass, faulty windows or doors? Tick the problems for a free guide price, then get a written quote. London. 07399 331633.",
               "Window and door repair quotes from a home survey report", "Window and door repair", "illus-survey-report-couple",
               second=f'<a class="btn btn-primary" href="#estimate">Get a guide price</a>', scripts=("survey-estimate.js",))

def build_price_index():
    """Real prices from finished glass jobs (data/price_index.json). All figures are worked out from that file. His own before/after photos only."""
    from statistics import median
    from datetime import date
    R = "../"
    D = load_json("price_index.json", {}); J = D["jobs"]
    MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    mon = lambda w: f"{MON[int(w[5:7]) - 1]} {w[:4]}"
    up = date.fromisoformat(D["updated"]); updated = f"{up.day} {MON[up.month - 1]} {up.year}"
    gbp = lambda v: f"£{v:,.0f}"
    one = sorted(j["total"] for j in J if j["units"] == 1); many = [j for j in J if j["units"] > 1]
    each = sorted(j["total"] / j["units"] for j in many)
    lon = [j for j in J if j["london"]]; lone = sorted(j["total"] for j in lon if j["units"] == 1)
    lw = [j["when"] for j in lon if j["units"] == 1]; lfirst, llast = mon(min(lw)), mon(max(lw))
    n, u = len(J), sum(j["units"] for j in J)
    first, last = mon(min(j["when"] for j in J)), mon(max(j["when"] for j in J))
    def rows(js): return [(j["work"] + (f'<br><span class="pi-size">{j["size"]} mm</span>' if j["size"] else ""), j["area"], mon(j["when"]), str(j["units"]), f'<b>{gbp(j["total"])}</b>', gbp(j["total"] / j["units"])) for j in sorted(js, key=lambda x: x["when"], reverse=True)]
    heads = ["What we replaced", "Area", "When", "Glass panels", "Total paid", "Per panel"]
    stats = [(gbp(median(one)), f"The middle price for one glass panel, on all our jobs. Half of our {len(one)} single-panel jobs cost less and half cost more."),
             (f"{gbp(one[0])} to {gbp(one[-1])}", "The lowest and highest price for one glass panel, on all our jobs."),
             (f"{gbp(each[0])} to {gbp(each[-1])}", f"Price for each panel when two or more were replaced on one job ({len(many)} jobs)."),
             (f"{n} jobs, {u} panels", f"Finished between {first} and {last}. {len(lon)} of the jobs were in London.")]
    why = [("Size", "More glass costs more. A small top pane costs less than a tall picture window."), ("Type of glass", "Toughened, frosted or patterned glass and glazing bars add to the price."),
           ("How many", "One visit and one delivery are shared, so each panel usually costs less."), ("Getting there", "Travel, parking and upper floors all count. A long drive for one panel costs more.")]
    how = [("Only finished jobs", "Every price is from work we completed. Quotes that never became a job are left out."), ("Glass only", "If a job also included a handle or a lock, we show the glass price on its own. Where we could not separate it, the job is left out."),
           ("What the customer paid", "Supply, fitting and taking the old glass away. We are not VAT registered, so no VAT was added."), ("Private", "No names, streets or postcodes. Outside London we show the county only.")]
    faqs = [("How much does it cost to replace a misted double glazed unit?", f"In London, one unit (the sealed glass panel in the frame) cost our customers {gbp(lone[0])} to {gbp(lone[-1])} fitted, with a middle price of {gbp(median(lone))}. Across all our jobs, including outside London, it was {gbp(one[0])} to {gbp(one[-1])}, with a middle price of {gbp(median(one))}. Size, type of glass and travel all change the price."),
            ("Is it cheaper to replace several glass panels together?", f"Usually, yes. On our jobs with two or more panels, the price came to between {gbp(each[0])} and {gbp(each[-1])} each. Small panes were at the lower end."),
            ("Is this a quote for my window?", 'No. These are past jobs, so use them as a guide. Send a photo with rough sizes and we will give you a free price for yours.'),
            ("Do I need a new window if the glass is misted?", f'Not if the frame is sound. We change the glass panel and keep the frame. See <a href="{R}services/misted-glass-replacement/">misted glass replacement</a>.'),
            ("How were these jobs chosen?", f"We went through our own invoices, messages and job records from {first} to {last}. We kept window glass jobs that were finished, with a clear price and a clear number of glass panels. It is not every job we have done."),
            ("Can I use these figures?", "Yes. Please say they come from Sam Double Glazing Ltd and link to this page, so people can see the date and how many jobs are behind them.")]
    sections = f"""<section class="tint" id="prices"><div class="wrap">{_head("The short answer", "What our customers paid", f"Last updated {updated}.")}{_cards(stats)}
 <p class="care-note">This is a small sample from one company, not a survey of the whole market. A glass panel here means the sealed double glazed unit: two panes joined together that sit inside the window frame.</p></div></section>
<section><div class="wrap">{_head("One panel", "Jobs with one glass panel")}{_table([h for h in heads if h not in ("Glass panels", "Per panel")], [(r[0], r[1], r[2], r[4]) for r in rows([j for j in J if j["units"] == 1])])}
 <p class="care-note">Sizes are rounded to the nearest 50 mm. We show a size only where we have one.</p></div></section>
<section class="tint"><div class="wrap">{_head("Two or more panels", "Jobs with several glass panels")}{_table(heads, rows(many))}</div></section>
<section class="ba-sec"><div class="wrap"><div class="ctitle"><h2>What the change looks like</h2><p>Our own misted glass jobs. The frames stayed and only the glass was changed. Tap a photo to enlarge it.</p></div>{ba_cards(R, [x for x in ba_items() if x["b"] in ("ba-misted-glass-4-before", "ba-misted-glass-6-before")])}
 <p class="care-note">These photos show our work. They are not matched to a price in the lists above.</p>{view3d_card(R, "See what the price pays for", "A short 3D view: how we measure, take out the old glass and fit the new unit in your frame.")}</div></section>
<section class="tint"><div class="wrap">{_head("Your price", "Why two windows can cost different amounts")}{_cards(why)}
 <p class="care-note">For our normal prices, including hinges, handles and locks, see the <a href="{R}repair-prices/">repair price list</a>.</p></div></section>
<section><div class="wrap">{_head("Doors", "Three door glass jobs", "Door glass is usually toughened safety glass, so we keep it out of the window figures.")}{_table(["What we replaced", "Area", "When", "Total paid"], [(j["work"], j["area"], mon(j["when"]), f'<b>{gbp(j["total"])}</b>') for j in sorted(D["doors"], key=lambda x: x["when"], reverse=True)])}</div></section>
<section class="tint"><div class="wrap">{_head("How we made this list", "What counts, and what we left out")}{_cards(how)}</div></section>"""
    hero = f'<div class="pi-hero">{ba_cards(R, [x for x in ba_items() if x["b"] == "ba-misted-glass-5-before"])}</div>'
    desc = f"What customers paid us for misted and broken window glass: {n} finished jobs, {len(lon)} in London. One glass panel in London {gbp(lone[0])} to {gbp(lone[-1])} fitted. Updated {MON[up.month - 1]} {up.year}."
    topic_page("glass-price-index/", "Glass price index", "Misted and broken window glass: what our customers really paid", f"In London, one double glazed panel cost {gbp(lone[0])} to {gbp(lone[-1])} fitted. Middle price: {gbp(median(lone))}.",
               f"The London figures come from {len(lone)} single-panel jobs that Sam Double Glazing Ltd finished between {lfirst} and {llast}. Below are all {n} window glass jobs on our list, including homes outside London, with the price, the area and the month.",
               "Hi Sam, I saw your glass price index. I have a misted or broken window.\nPostcode: ____\nHow many panes: ____\nRough size: ____\nI'll attach a photo.",
               [f"<b>{n} finished jobs</b>, {u} glass panels", "<b>Supply and fitting included</b>, no VAT added", f"<b>Updated</b> {updated}"],
               hero, sections, faqs, "Questions about these prices", ("Get your own price", "Send a photo of the window, the rough width and height, and your postcode."),
               [("Repair price list", "repair-prices/"), ("Misted glass replacement", "services/misted-glass-replacement/"), ("What affects the cost of misted glass", "blog/misted-glass-replacement-cost-london/"), ("Survey report repairs", "survey-report-window-repairs/")],
               "Misted Glass Replacement Prices: Real Jobs | London", desc,
               "Misted and broken window glass replacement", "Window glass replacement", "ba-misted-glass-5-after",
               second='<a class="btn btn-primary" href="#prices">See the prices</a>', scripts=("view3d.js?v=3",))

def build_reviews():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Reviews", "reviews/")])}
 <h1>Customer reviews</h1><p class="lead">See what customers across London say about {BRAND} on Google, MyBuilder and MyJobQuote.</p></div></section>
{reviews_block(R)}
{refer_box(R)}
{cta_band(R)}'''
    page("reviews/", f"Customer Reviews | {BRAND}",
         "Read customer reviews of Sam Double Glazing Ltd on Google, MyBuilder and MyJobQuote. Windows, doors and glazing across London.",
         body, schema=[crumbs_schema([("Home", ""), ("Reviews", "reviews/")])])

def build_about():
    R = "../"
    team = ""
    if os.path.exists(os.path.join(SRC, "images", "team.webp")):
        team = f'<div class="phero-img">{img(R, "team", "The " + BRAND + " team with their van")}</div>'
    body = f'''<section class="phero"><div class="wrap{" phero-grid" if team else ""}"><div>{crumbs_html(R, [("Home", ""), ("About us", "about/")])}
 <h1>About {BRAND}</h1><p class="lead">A London windows and doors company, supplying, installing and repairing uPVC and aluminium windows and doors across the capital.</p></div>{team}</div></section>
<section><div class="wrap two">
 <div class="prose">
  <h2>Who you deal with</h2>
  <p>Hi, I’m Sam. I run {BRAND} from {ADDRESS["street"]} in {ADDRESS["town"]}. When you call or send a photo, you speak to me, not a call centre. I give you the price, measure the job and see it through to the end.</p>
  <p>I have replaced more than 300 glass units across London and Essex. I repair windows and doors when a repair makes sense, and I fit new ones when it does not. If your job needs a FENSA certificate, it is provided through my FENSA-registered partner.</p>
  <p>I speak English, Punjabi and Hindi. I am a mobile business, so I come to you and there is no showroom to visit.</p>
  <h2>How we work</h2>
  <ul class="ticks"><li>Free, no-obligation quotes — send photos for a fast quote</li><li>Everything measured and made to order</li><li>Tidy installation, with the old windows and doors taken away</li><li>Repairs where a repair makes more sense than a replacement</li><li>Open 7 days, 7am – 10pm</li></ul>
  <h2>Our guarantees</h2>
  <ul class="ticks"><li><strong>Frames</strong> – 10 years</li><li><strong>Glass</strong> – 10 years</li><li><strong>Locking mechanisms</strong> – 5 years</li><li>Fully insured</li></ul>
 </div>
 <aside class="side"><div class="box navy"><h3>Talk to us</h3><p>Call or WhatsApp {PHONE_DISPLAY} — open 7 days, 7am – 10pm.</p><a class="btn btn-light" href="{R}contact/">Get a free quote</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp us</a></div></aside>
</div></section>
{cta_band(R)}'''
    page("about/", f"About Us | {BRAND} — Windows & Doors London",
         f"{BRAND} supplies, installs and repairs uPVC and aluminium windows and doors across London from Ilford. Fully insured, open 7 days.",
         body, schema=[crumbs_schema([("Home", ""), ("About us", "about/")]), business_schema()])

def build_contact():
    R = "../"
    q = "+".join(f'{ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]}'.split())
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Get a quote", "contact/")])}
 <h1>Get a free quote</h1><p class="lead"><strong>Send a photo on WhatsApp and get an estimate within 1 hour</strong>, 7am – 10pm, 7 days a week. Messages sent later are answered by 8am.</p>{holiday_note()}
 <div class="btn-row contact-wa"><a class="btn btn-wa btn-lg" href="{QUOTE_WA}" target="_blank" rel="noopener">{ic("wa")}Get a Free Quote</a><a class="btn btn-wa btn-lg" href="{REPAIR_WA}" target="_blank" rel="noopener">{ic("wa")}Send a Repair Photo on WhatsApp</a></div>
 <p style="margin-top:1rem;color:var(--ink-2)">Prefer to talk or fill in the form? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the quote form below.</p></div></section>
{quote_section(R, "Tell us about your job", sid="quote").replace('<p class="kicker">Free quote</p>', "")}
<section><div class="wrap areas-grid" style="align-items:start">
 <div><p class="kicker">Find us</p><h2>Contact details</h2>
  <table class="hours" style="margin-top:1.4rem"><tr><td>Phone / WhatsApp</td><td><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></td></tr><tr><td>Email</td><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr><tr><td>Address</td><td>{ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}</td></tr></table>
  <h3 style="margin:2rem 0 .6rem">Opening hours</h3>
  <table class="hours">{"".join(f"<tr><td>{d}</td><td>7am – 10pm</td></tr>" for d in ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])}</table>
</div>
 <div class="map-embed"><iframe src="https://www.google.com/maps?q={q}&output=embed" title="Map showing {ADDRESS["street"]}, {ADDRESS["town"]} {ADDRESS["postcode"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>
<section class="tint"><div class="wrap two"><div><p class="kicker">FAQ</p><h2>Common questions</h2></div>{faq_html(HOME_FAQS, R)}</div></section>'''
    page("contact/", f"Get a Free Quote & Contact | {BRAND} London",
         f"Free quotes for windows, doors, double glazing and repairs across London. Call or WhatsApp {PHONE_DISPLAY}, email {EMAIL}. Open 7 days, 7am–10pm.",
         body, schema=[crumbs_schema([("Home", ""), ("Get a quote", "contact/")]), business_schema(), faq_schema(HOME_FAQS)], priority="0.9")

def build_thanks():
    R = "../"
    body = f'''<section><div class="wrap narrow" style="text-align:center;padding-block:2rem">
 <div style="width:4.5rem;height:4.5rem;border-radius:50%;background:var(--ok);color:#fff;display:grid;place-items:center;margin:0 auto 1.5rem">{ic("check").replace('stroke-width="1.9"', 'stroke-width="3" width="34" height="34"')}</div>
 <h1 style="font-size:clamp(2rem,4vw,3rem)">Thank you — we've got your enquiry</h1>
 <p class="lead" style="margin:1.2rem auto">We'll look at your details and photos and get back to you with a quote. We reply during opening hours: {HOURS_TEXT}.</p>
 <p class="lead" style="margin:0 auto 2rem">If it's urgent — for example broken glass — please call us on <a href="tel:{PHONE_TEL}"><strong>{PHONE_DISPLAY}</strong></a>.</p>
 <div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{R}">Back to the homepage</a><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}">{ic("wa")}WhatsApp us</a></div>
</div></section>
{refer_box(R)}'''
    page("thank-you/", f"Thank you | {BRAND}", "Thanks for your enquiry.", body, noindex=True, body_class="thanks")

def build_privacy():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Privacy policy", "privacy-policy/")])}<h1>Privacy policy</h1><p class="lead">How {LEGAL_NAME} collects and uses your personal information. Last updated: {datetime.date.today().strftime("%-d %B %Y")}.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>Who we are</h2>
<p>{LEGAL_NAME} ("{SHORT_LEGAL}", "we", "us"), company number {COMPANY_NO}, {ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}, is the data controller for personal information collected through this website. Contact us about anything in this policy at <a href="mailto:{EMAIL}">{EMAIL}</a> or {PHONE_DISPLAY}.</p>
<h2>What we collect</h2>
<p>When you use our quote form we collect your name, phone number, postcode, email address (if you give it), the service you're interested in, your message and any photos you upload. If you call, WhatsApp or email us, we receive the details you send.</p>
<h2>How we use it</h2>
<ul><li>To reply to your enquiry and prepare a quote</li><li>To arrange surveys, fitting and repairs, and to provide aftercare and guarantees</li><li>To keep records we need for accounting, tax and legal purposes</li></ul>
<p>We do not sell your information or use it for marketing without your permission.</p>
<h2>Our legal basis</h2>
<p>We use your information to take steps at your request before entering into a contract (giving you a quote) and to perform that contract. We rely on your consent, given on the quote form, to reply to your enquiry, and on legitimate interests for keeping business records. Where the law requires us to keep records (for example for tax), we rely on legal obligation.</p>
<h2>Who we share it with</h2>
<ul>
<li><strong>Vercel</strong> — hosts this website.</li>
<li><strong>FormSubmit</strong> — passes quote-form enquiries and photos to our business email so we can reply to you.</li>
<li><strong>Google</strong> — if you accept cookies, Google Analytics and Google Ads measure visits and enquiries. The contact page also shows an embedded Google Map, which Google may use to set cookies when it loads.</li>
<li><strong>Render</strong> — hosts the system where we keep a record of quote-form enquiries.</li>
<li><strong>Website hosting</strong> — our website host processes basic technical data (such as IP addresses) to deliver the site.</li>
<li>Suppliers and manufacturers only where needed to make or fit your windows or doors (for example, delivery address).</li>
</ul>
<p>Some of these providers may process data outside the UK; where they do, they use legal safeguards such as standard contractual clauses.</p>
<h2>How long we keep it</h2>
<p>Enquiries that don't go ahead are deleted within 12 months. If you become a customer, we keep job records for the length of the guarantee plus 6 years, so we can honour the guarantee and meet legal requirements.</p>
<h2 id="cookies">Cookies</h2>
<p>We only use analytics or marketing cookies if you allow them. See our <a href="{R}cookie-policy/">cookie policy</a> for details and how to change your choice. The embedded Google Map on the contact page may set Google cookies.</p>
<h2>Your rights</h2>
<p>You have the right to ask for a copy of your information, to have it corrected or deleted, to object to or restrict how we use it, and to withdraw consent at any time. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll respond within one month.</p>
<p>If you're unhappy with how we've handled your information, you can complain to the Information Commissioner's Office (ICO) at <a href="https://ico.org.uk/make-a-complaint/" rel="noopener">ico.org.uk</a> or on 0303 123 1113.</p>
</div></div></section>'''
    page("privacy-policy/", f"Privacy Policy | {BRAND}", f"How {LEGAL_NAME} collects, uses and protects your personal information under UK GDPR.", body,
         schema=[crumbs_schema([("Home", ""), ("Privacy policy", "privacy-policy/")])], priority="0.3")

def build_cookies():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Cookie policy", "cookie-policy/")])}<h1>Cookie policy</h1><p class="lead">How this website uses cookies and how you can control them.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>What cookies are</h2><p>Cookies are small files saved on your device when you visit a website. Some are needed for the site to work; others help us understand how the site is used or measure our advertising.</p>
<h2>Cookies we use</h2>
<ul>
<li><strong>Strictly necessary</strong> — remember your cookie choice. These are always on.</li>
<li><strong>Analytics</strong> (Google Analytics 4) — show us which pages are visited and how people find the site. Only set if you accept analytics cookies.</li>
<li><strong>Marketing</strong> (Google Ads) — show us when a call, WhatsApp message or quote form came from one of our Google adverts. Only set if you accept marketing cookies.</li>
<li><strong>Visitor counts without cookies</strong> (Vercel Web Analytics) — count page visits and button clicks. This does not use cookies.</li>
<li><strong>Google Maps</strong> — the map on our contact page is provided by Google, which may set its own cookies when the map loads.</li>
</ul>
<h2>Your choices</h2><p>When you first visit, you can accept all cookies, reject non-essential cookies, or choose which types to allow. You can change your mind at any time: select “Cookie settings” at the bottom of any page.</p>
<h2>More information</h2><p>See our <a href="{R}privacy-policy/">privacy policy</a> for how we handle personal information, or contact us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></div></section>'''
    page("cookie-policy/", f"Cookie Policy | {BRAND}", f"How the {BRAND} website uses cookies, and how to accept, reject or manage them.", body,
         schema=[crumbs_schema([("Home", ""), ("Cookie policy", "cookie-policy/")])], priority="0.2")

REPAIR_PAYMENTS = """<p>Free quotations. No call-out charge. The final price depends on size, glass type, parts and access.</p>
<p><strong>Repairs up to and including £250:</strong> No deposit. Pay in full on completion.</p>
<p><strong>Repairs over £250:</strong> A 50% deposit is required upfront. The remaining 50% is due on completion.</p>
<p>The threshold applies to the total repair quote, including all windows and doors in the job.</p>"""

def door_style_cards(R, items):
    import urllib.parse as _u
    cards = []
    for d in items:
        wa = "https://wa.me/" + WHATSAPP + "?text=" + _u.quote(f"Hi Sam, I'd like a quote for door panel style {d['name']}. My postcode is ____.")
        alt = f"uPVC door panel style {d['name']}" + (f" ({d['detail']})" if d['detail'] else "")
        cards.append(f'<figure class="dstyle rv"><div class="dsi">{img(R, d["img"], alt)}</div><figcaption><b>{esc(d["name"])}</b>'
                  f'{("<span>" + esc(d["detail"]) + "</span>") if d["detail"] else ""}'
                  f'<a class="btn btn-wa btn-sm" href="{wa}" target="_blank" rel="noopener">{ic("wa")}Quote this style</a></figcaption></figure>')
    return cards

def panel_styles_section(R, first=12):
    """The full door panel range on a service page: a first dozen, the rest behind one button."""
    items = load_json("door_styles.json", {}).get("items") or []
    cards = door_style_cards(R, items)
    return f'''
<section id="panel-styles"><div class="wrap"><p class="kicker">Door panel designs</p><h2>Choose your new door panel</h2>
<p class="lead" style="margin:.8rem 0 1.4rem">All {len(items)} of our uPVC door panel designs, each with a model code. Tap <b>Quote this style</b> to send it to us on WhatsApp and we will price it for your door.</p>
<div class="dstyles">{"".join(cards[:first])}</div>
<details class="more-styles"><summary class="btn btn-primary">Show all {len(items)} designs {ic("arrow")}</summary><div class="dstyles">{"".join(cards[first:])}</div></details>
</div></section>'''

def build_door_styles():
    path = "door-styles/"; R = "../"
    cr = [("Home", ""), ("Door styles", path)]
    items = load_json("door_styles.json", {}).get("items") or []
    cards = "".join(door_style_cards(R, items))
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>uPVC Front Door &amp; Door Panel Styles</h1>
 <p class="lead">Browse {len(items)} uPVC front door and door panel designs we supply and fit across London — classic white panel doors, half-glazed and arched designs, decorative leaded and bevelled glass, and woodgrain, black and grey finishes. Every style comes with a model code: tap <b>Quote this style</b> to send it to us on WhatsApp and we'll price it for your door.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/?service=front-doors">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div></div></section>
<section><div class="wrap"><div class="dstyles">{cards}</div>
<div class="prose" style="margin-top:2rem"><h2>Choosing a door panel</h2>
<p>We fit new uPVC front and back doors complete, or replace just the door panel in your existing door frame. Standard panels are 28mm thick and foam-filled for warmth. Sizes vary from door to door, so we always measure before ordering and confirm the model code with you.</p>
<p>Prefer a composite door? Browse our <a href="{R}composite-door-styles/">composite front door styles and colours</a>.</p>
<p>See also our <a href="{R}services/front-doors/">uPVC &amp; composite front doors</a> and <a href="{R}services/door-panel-replacement/">door panel replacement</a> pages.</p></div></div></section>
{cta_band(R, "front-doors")}'''
    page(path, f"uPVC Front Door & Door Panel Styles London | {BRAND}",
         f"Browse {len(items)} uPVC front door and door panel designs supplied and fitted across London. White, woodgrain, black and grey, with decorative glass. Quote any style on WhatsApp.",
         body, schema=[crumbs_schema(cr)], priority="0.8")

def build_composite_styles():
    import urllib.parse as _u
    path = "composite-door-styles/"; R = "../"
    cr = [("Home", ""), ("Composite door styles", path)]
    data = load_json("composite_styles.json", {})
    items = data.get("items") or []; colours = data.get("colours") or []; examples = data.get("examples") or []
    groups = [
        ("traditional", "Traditional composite doors", "Panelled doors that suit Victorian, Edwardian and 1930s homes, solid or with decorative glass."),
        ("cottage", "Cottage and glazed composite doors", "Vertical grooved doors, from a plain solid cottage door to slim, square and staggered glass."),
        ("modern", "Modern composite doors", "Flat and grooved faces, framed glass and long bar handles for a contemporary entrance."),
    ]
    def card(d):
        wa = "https://wa.me/" + WHATSAPP + "?text=" + _u.quote(f"Hi Sam, I'd like a quote for composite door style {d['name']} ({d['detail'].lower()}). Colour: ____. My postcode is ____.")
        alt = f"{d['colour']} composite front door, style {d['name']}: {d['detail'].lower()}"
        return (f'<figure class="dstyle rv"><div class="dsi">{img(R, d["img"], alt)}</div><figcaption><b>{esc(d["name"])}</b>'
                f'<span>{esc(d["detail"])}</span><span>Shown in {esc(d["colour"])}</span>'
                f'<a class="btn btn-wa btn-sm" href="{wa}" target="_blank" rel="noopener">{ic("wa")}Quote this style</a></figcaption></figure>')
    sections = ""
    for key, title, intro in groups:
        cards = "".join(card(d) for d in items if d["group"] == key)
        sections += f'<h2 class="dst-h" id="{key}">{esc(title)}</h2><p class="dst-p">{esc(intro)}</p><div class="dstyles">{cards}</div>'
    sw = "".join(f'<figure class="cswatch">{img(R, c["img"], c["name"] + " composite door colour")}<figcaption>{esc(c["name"])}</figcaption></figure>' for c in colours)
    ex = "".join(f'<figure class="dphoto rv">{img(R, e["img"], e["colour"] + " composite front door, style " + e["code"])}<figcaption>Style {esc(e["code"])} in {esc(e["colour"])}</figcaption></figure>' for e in examples)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
 <h1>Composite Front Doors: Styles &amp; Colours</h1>
 <p class="lead">Browse {len(items)} composite front door styles and {len(colours)} colours, supplied and fitted across London. Every style can be ordered in a choice of colours and glass. Tap <b>Quote this style</b> to send the code to us on WhatsApp and we'll price it for your home.</p>
 <div class="btn-row"><a class="btn btn-primary" href="{R}contact/?service=front-doors">Get a free quote {ic("arrow")}</a><a class="btn btn-outline" href="tel:{PHONE_TEL}">{ic("phone")}{PHONE_DISPLAY}</a></div>
 <p class="dst-jump"><a href="#traditional">Traditional</a><a href="#cottage">Cottage &amp; glazed</a><a href="#modern">Modern</a><a href="#colours">Colours</a></p></div></section>
<section><div class="wrap">{sections}
<h2 class="dst-h" id="colours">Composite door colours</h2><p class="dst-p">Colours on screen are a guide, so ask us about a sample before you order. Teak Effect is for the framed-glass modern styles only, and Duck Egg Blue is a door colour only, not a frame colour.</p><div class="cswatches">{sw}</div>
<h2 class="dst-h">How the styles look on a house</h2><p class="dst-p">Example photos to help you picture a style. These are product photos, not our own installations. See <a href="{R}our-work/">our work</a> for jobs we have fitted.</p><div class="dphotos">{ex}</div>
<div class="prose" style="margin-top:2rem"><h2>Choosing a composite door</h2>
<p>A composite door has a thick, solid core and a timber-look skin, so it feels heavier and more like a wooden door than uPVC does. Each one is made to measure and fitted with multi-point locking. Side panels and top lights can be made to match.</p>
<p>Pick the style first, then the colour, then the glass: clear, obscure or decorative. On many styles the long or square glass can sit in the centre or to one side. We measure the opening ourselves and confirm the style, colour and glass with you before ordering.</p>
<p>Looking for a lighter, lower-cost door? See our <a href="{R}door-styles/">uPVC front door and panel styles</a>, or read about our <a href="{R}services/front-doors/">front door fitting service</a>.</p></div></div></section>
{cta_band(R, "front-doors")}'''
    page(path, f"Composite Front Doors London: Styles & Colours | {BRAND}",
         f"Browse {len(items)} composite front door styles in {len(colours)} colours, supplied and fitted across London. Traditional, cottage and modern designs. Quote any style on WhatsApp.",
         body, schema=[crumbs_schema(cr)], priority="0.8")

def build_prices():
    path = "repair-prices/"
    R = "../"
    cr = [("Home", ""), ("Repair prices", path)]
    rates = [
        ("Misted or broken window glass unit (double glazed)", "£100 – £250"),
        ("Small toughened window unit", "From £140"),
        ("Toughened glass for a uPVC door (standard size)", "£250 – £350"),
        ("Bi-fold door glass (per panel)", "£250 – £350"),
        ("Sliding door glass", "£250 – £450"),
        ("Window hinges (one pair)", "£150 – £250"),
        ("Window handle", "From £60"),
        ("Window locking mechanism", "From £150"),
        ("Door gearbox", "From £190"),
    ]
    rows = "".join(f'<tr><th scope="row" style="padding:1rem 0;text-align:left;font-weight:500;border-bottom:1px solid #dbe3eb">{label}</th><td style="padding:1rem 0 1rem .3rem;text-align:right;white-space:nowrap;font-weight:700;border-bottom:1px solid #dbe3eb">{price}</td></tr>' for label, price in rates)
    title = "Window & Door Repair Prices in London"
    body = f"""<section class="phero"><div class="wrap">{crumbs_html(R, cr)}
<h1>{esc(title)}</h1><p class="lead">Supply and fitting prices for homes across London. Free quotes and no call-out charge.</p></div></section>
<section><div class="wrap two"><div class="prose">
<h2>How much will my repair cost?</h2>
<p>All prices include supply and fitting and are a guide only. The final price depends on the size, the type of glass, access (for example upstairs windows or parking) and your location. Send a photo for an exact quote, with no call-out charge.</p>
<table style="width:100%;border-collapse:collapse" aria-label="Repair prices including supply and fitting"><tbody>{rows}</tbody></table>
<p style="margin-top:1rem"><strong>We are not VAT registered, so no VAT is added to these prices.</strong></p>
<h2>Georgian bars, leaded or patterned glass</h2>
<p>We quote these designs individually. Send a photo of the whole window and a close-up of the pattern so we can match it.</p>
<h2>Repair guarantees</h2><p>We guarantee replacement glass for 10 years and other parts fitted during repairs for 5 years, including handles, hinges, locks and gearboxes.</p>
<h2>Quotes and payment</h2>{REPAIR_PAYMENTS}
<a class="link" href="../terms/">Read our terms and conditions</a>
</div><aside class="side"><div class="box navy"><h3>Get a free repair quote</h3>
<p>Send your postcode, a photo and any rough measurements you have. Tell us which floor the window is on.</p>
<a class="btn btn-wa" href="https://wa.me/{WHATSAPP}?text=Hi%20Sam%2C%20please%20quote%20for%20a%20repair.%20My%20postcode%20is%20____.%20I%27ll%20attach%20a%20photo.">Send a photo on WhatsApp</a>
<a class="btn btn-light" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
<div class="box"><h3>Repair services</h3><ul class="ticks prose"><li><a href="../services/misted-glass-replacement/">Misted glass replacement</a></li><li><a href="../services/upvc-window-repairs/">uPVC window repairs</a></li><li><a href="../services/window-hinge-repair/">Window hinge repair</a></li><li><a href="../services/window-handle-lock-repair/">Window handles and locks</a></li><li><a href="../services/upvc-door-repairs/">uPVC door repairs</a></li><li><a href="../services/door-lock-repair/">Door lock repairs</a></li><li><a href="../survey-report-window-repairs/">Buying a home? Price up your survey report</a></li></ul></div></aside></div></section>"""
    page(path, f"{title} | {BRAND}", "London window and door repair prices including fitting: window glass units £100–£250, door glass £250–£350, sliding door glass £250–£450, hinge pairs £150–£250. Guide prices, no call-out charge.", body, schema=[crumbs_schema(cr)])

def build_terms():
    R = "../"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Terms & conditions", "terms/")])}<h1>Terms &amp; conditions</h1><p class="lead">The terms that apply to quotes and work carried out by {LEGAL_NAME}.</p></div></section>
<section><div class="wrap"><div class="prose">
<h2>About us</h2><p>{LEGAL_NAME} ("{SHORT_LEGAL}") is registered in England and Wales, company number {COMPANY_NO}, {ADDRESS["street"]}, {ADDRESS["town"]}, {ADDRESS["postcode"]}.</p>
<h2>Quotes</h2><p>Quotes are free and without obligation. A quote is based on the information and measurements available at the time and is confirmed after a survey. Designs created with our online configurator are a guide only; the final design is confirmed at your free survey.</p>
<h2>Orders and payment</h2>{REPAIR_PAYMENTS}<p><strong>Other orders:</strong> Your order is confirmed when you accept our written quote and pay the deposit stated on it. The balance is due on completion of the work. Products are made to measure for your property.</p>
<h2>Cancellation</h2><p>If you entered the contract at your home or away from our premises, you may have a legal right to cancel within 14 days. Because products are made to measure, if you cancel after manufacture has started at your request we may charge for costs already incurred, as allowed by law.</p>
<h2>Installation</h2><p>We'll agree a date for installation. Please make sure we have clear access to the work areas. We'll remove the old windows or doors and leave the site tidy.</p>
<h2>Guarantees</h2><ul><li>Frames – 10 years</li><li>Glass – 10 years</li><li>Locking mechanisms (locks, handles and hinges) – 5 years</li></ul>
<p>We guarantee replacement glass for 10 years and other parts fitted during repairs for 5 years, including handles, hinges, locks and gearboxes.</p>
<p>Guarantees cover faults in materials and workmanship and don't cover accidental damage, misuse or normal wear. They are in addition to your statutory rights.</p>
<h2>Website</h2><p>We aim to keep the information on this website accurate but it may change without notice. Photos show examples of our work.</p>
<h2>Contact</h2><p>Questions about these terms? Contact <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE_DISPLAY}.</p>
</div></div></section>'''
    page("terms/", f"Terms & Conditions | {BRAND}", f"Terms and conditions for quotes, orders, installation and guarantees from {LEGAL_NAME}.", body,
         schema=[crumbs_schema([("Home", ""), ("Terms & conditions", "terms/")])], priority="0.2")

def build_blog():
    R = "../"
    cards = "".join(f'<a class="post-card rv" href="{R}blog/{p["slug"]}/"><div class="im">{img(R, p["img"], p["alt"])}</div><div class="bd"><small>{p["cat"]} · {p["mins"]} min read</small><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="link">Read article {ic("arrow")}</span></div></a>' for p in POSTS)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html(R, [("Home", ""), ("Blog", "blog/")])}<h1>Advice &amp; guides</h1><p class="lead">Plain-English advice on windows, doors, glass and repairs from the {BRAND} team.</p></div></section>
<section><div class="wrap"><div class="posts">{cards}</div></div></section>{cta_band(R)}'''
    page("blog/", f"Window & Door Advice Blog | {BRAND}", "Practical advice on misted double glazing, dropped doors, FENSA certificates, EPC C rules for landlords, and garden doors.",
         body, schema=[crumbs_schema([("Home", ""), ("Blog", "blog/")])])
    for p in POSTS:
        path = f"blog/{p['slug']}/"; R2 = "../../"
        cr = [("Home", ""), ("Blog", "blog/"), (p["title"], path)]
        more = "".join(f'<a class="post-card rv" href="{R2}blog/{o["slug"]}/"><div class="bd"><small>{o["cat"]}</small><h3>{esc(o["title"])}</h3><span class="link">Read {ic("arrow")}</span></div></a>' for o in POSTS if o is not p)
        body = f'''<section class="phero"><div class="wrap phero-grid"><div>{crumbs_html(R2, cr)}<h1>{esc(p["h1"])}</h1><p class="lead">{esc(p["desc"])}</p>
 <div class="article-meta"><span>{p["cat"]}</span><span>{p["mins"]} min read</span><span>By {BRAND}</span></div></div><div class="{phero_cls(p["img"])}">{img(R2, p["img"], p["alt"], eager=True)}</div></div></section>
<section><div class="wrap two"><article class="prose">{repair_estimate(p["slug"], R2)}{fill(p["body"], R2)}{guide_questions(p["slug"], R2)}
 <p><a class="btn btn-primary" href="{R2}contact/" style="margin-top:1rem;color:#fff">Get a free quote {ic("arrow")}</a></p></article>
 <aside class="side"><div class="box navy"><h3>Need a hand?</h3><p>Send photos on WhatsApp or call {PHONE_DISPLAY}. {HOURS_SHORT}.</p><a class="btn btn-light" href="{R2}contact/">Get a free quote</a></div>
 <div style="display:grid;gap:1rem">{more}</div></aside></div></section>'''
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["h1"], "description": p["desc"], "image": f'{DOMAIN}/images/{p["img"]}.webp',
               "datePublished": TODAY, "dateModified": TODAY, "author": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"},
               "publisher": {"@id": BIZ_ID}, "mainEntityOfPage": DOMAIN + "/" + path}
        page(path, p.get("seo_title") or f'{p["title"]} | {BRAND}', p["desc"], body, schema=[crumbs_schema(cr), art], og=p["img"], priority="0.6")

def build_404():
    body = f'''<section><div class="wrap narrow" style="text-align:center;padding-block:3rem"><h1>Page not found</h1><p class="lead" style="margin:1rem auto 2rem">Sorry, that page doesn't exist. Try one of these instead:</p>
<div class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="/">Homepage</a><a class="btn btn-outline" href="/services/">Our services</a><a class="btn btn-outline" href="/contact/">Get a quote</a></div></div></section>'''
    # 404 is served from any URL depth, so it uses root-relative links
    page("404-tmp/", f"Page not found | {BRAND}", "Page not found.", body, noindex=True)
    s = open(os.path.join(OUT, "404-tmp", "index.html")).read()
    s = re.sub(r'(="|, )\.\./', r'\1/', s)  # root-relative paths (src, href, srcset)
    s = re.sub(r'<link rel="canonical"[^>]*>', '', s).replace(DOMAIN + "/404-tmp/", DOMAIN + "/")
    open(os.path.join(OUT, "404.html"), "w").write(s); shutil.rmtree(os.path.join(OUT, "404-tmp"))

def build_redirects():
    for old, new in REDIRECTS.items():
        target = DOMAIN + "/" + new
        p = os.path.join(OUT, old) if old.endswith(".html") else os.path.join(OUT, old.strip("/"), "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{target}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}"></head><body><p>This page has moved to <a href="{target}">{target}</a>.</p></body></html>')

def build_seo_files():
    # every video on a page is also listed in the sitemap and in llms.txt (taken from the page's own VideoObject data)
    vids = {}
    for p, _ in PAGES:
        f = os.path.join(OUT, p, "index.html")
        if not os.path.exists(f): continue
        for t in re.findall(r'<script type="application/ld\+json">(.*?)</script>', open(f).read(), re.S):
            if '"VideoObject"' not in t: continue
            d = json.loads(t)
            if d.get("@type") == "VideoObject": vids.setdefault(p, []).append(d)
    def video_xml(d):
        m = re.fullmatch(r"PT(?:(\d+)M)?(?:(\d+)S)?", d.get("duration", "")); sec = int(m.group(1) or 0) * 60 + int(m.group(2) or 0) if m else 0
        return ("<video:video>" + f'<video:thumbnail_loc>{esc(d["thumbnailUrl"])}</video:thumbnail_loc><video:title>{esc(d["name"])}</video:title><video:description>{esc(d["description"])}</video:description><video:content_loc>{esc(d["contentUrl"])}</video:content_loc>'
                + (f"<video:duration>{sec}</video:duration>" if sec else "") + f'<video:publication_date>{d["uploadDate"]}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>')
    sm = "".join(f"<url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{''.join(video_xml(d) for d in vids.get(p, []))}</url>" for p, pr in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">{sm}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\nDisallow: /admin/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN.split("//")[1] + "\n")
    llms = [f"# {BRAND}", "",
            f"> {BRAND} (Companies House {COMPANY_NO}) is a window, door and glazing company based in Ilford, East London. "
            "It supplies, installs and repairs uPVC and aluminium windows and doors, French, patio, bifold and sliding doors, "
            "conservatories and roof lanterns, and replaces misted and broken double glazed glass units across all of London, plus nearby Essex and Kent.", "",
            f"- Phone and WhatsApp: {PHONE_DISPLAY}", f"- Email: {EMAIL}", f"- Address: {ADDRESS['street']}, {ADDRESS['town']} {ADDRESS['postcode']}",
            f"- Opening hours: {HOURS_TEXT}", "- Free quotes, priced from photos; no call-out charge",
            "- Guarantee on new windows and doors: frames 10 years, glass 10 years, locking mechanisms 5 years", "- Fully insured; FENSA certification on full window replacements through a FENSA-registered partner", "",
            "## Services"] + [f"- [{x['name']}]({DOMAIN}/services/{x['slug']}/): {x['desc']}" for x in SERVICES] + ["", "## Areas",
            f"- [Ilford]({DOMAIN}/double-glazing-ilford/)"] + [f"- [{t['name']}]({DOMAIN}/double-glazing-{t['slug']}/)" for t in TOWNS] + [f"- [{r['name']}]({DOMAIN}/areas/{r['slug']}/)" for r in REGIONS] + ["", "## Local repair pages"] + [f"- [{n}]({DOMAIN}/{p})" for n, p in LOCAL_LINKS] + ["", "## Landlords and letting agents", f"- [Repairs for landlords and letting agents]({DOMAIN}/landlords-letting-agents/)", f"- [Awaab's Law, damp reports and window checks]({DOMAIN}/awaabs-law-letting-agents/)", "", "## More services", f"- [Window and door repairs for blocks of flats]({DOMAIN}/block-management-window-repairs/)", f"- [Window restrictor fitting for homes, flats and rentals]({DOMAIN}/window-restrictor-fitting/)", f"- [Conservatory glass, window and door repairs (not roofs)]({DOMAIN}/conservatory-glass-door-repairs/)", f"- [Leaking window and door repair]({DOMAIN}/leaking-window-door-repair/)", f"- [Window and door repair costs from a home survey report]({DOMAIN}/survey-report-window-repairs/)", f"- [Glass price index: what customers paid for misted and broken window glass, from finished jobs]({DOMAIN}/glass-price-index/)", f"- [Window restrictor repairs for care homes]({DOMAIN}/care-home-window-repairs/)", f"- [Trickle vent fitting]({DOMAIN}/trickle-vent-fitting/)", "", "## Advice"] + [f"- [{x['title']}]({DOMAIN}/blog/{x['slug']}/)" for x in POSTS] + ["", "## Videos"] + [f"- [{d['name']}]({DOMAIN}/{p}): {d['description']}" for p, l in vids.items() for d in l] + ["", "## Contact", f"- [Get a free quote]({DOMAIN}/contact/)", f"- [Reviews]({DOMAIN}/reviews/)", ""]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(llms))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")

# ---------------------------------------------------------------- admin data (edited in /admin)
import re as _re
def slugify(t): return _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def process_uploads():
    """Photos uploaded in the admin panel: resize to max 1600px and save as WebP under 200 KB."""
    from PIL import Image, ImageOps
    src = os.path.join(SRC, "images", "uploads"); out = os.path.join(OUT, "images", "uploads")
    if not os.path.isdir(src): return
    for f in os.listdir(src):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp"): continue
        try:
            im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
        except Exception as e:
            print("WARNING: skipped photo", f, e); continue
        if max(im.size) > 1600: im.thumbnail((1600, 1600), Image.LANCZOS)
        q = 80
        dst = os.path.join(out, slugify(stem) + ".webp")
        while True:
            im.save(dst, "WEBP", quality=q, method=6)
            if os.path.getsize(dst) < 195_000 or q <= 40: break
            q -= 8
        if ext.lower() != ".webp" or slugify(stem) != stem:
            try: os.remove(os.path.join(out, f))
            except FileNotFoundError: pass

def image_stem(path):
    stem = os.path.splitext(path.split("/images/", 1)[-1])[0]
    if stem.startswith("uploads/"): stem = "uploads/" + slugify(stem[8:])
    return stem

HERO_SLIDES = [("hero-french-doors", "Anthracite grey French doors fitted by Sam Double Glazing Ltd")]

def apply_admin_data():
    global GALLERY, HOME_WORK, FEATURED_REVIEWS, REVIEW_PLATFORMS, HERO_SLIDES
    hs = []
    for sld in load_json("hero.json", {}).get("slides") or []:
        stem = image_stem(sld.get("image", ""))
        if os.path.exists(os.path.join(SRC, "images", stem + ".webp")) or os.path.exists(os.path.join(OUT, "images", stem + ".webp")):
            hs.append((stem, sld.get("alt") or "Windows and doors installed by " + BRAND))
        else: print("WARNING: homepage photo not found:", sld.get("image"))
    if hs: HERO_SLIDES = hs
    plats = load_json("platforms.json", {})
    for p in REVIEW_PLATFORMS:
        d = plats.get(p["key"], {})
        for k in ("url", "score", "widget", "live_id"):
            if d.get(k) is not None: p[k] = d[k]
        p["stars"] = d.get("stars") or p["stars"]; p["count"] = d.get("count") or p["count"]
    revs = load_json("reviews.json", {}).get("reviews") or []
    if revs:
        FEATURED_REVIEWS = [{"text": r.get("text", ""), "name": (r.get("name", "") + (", " + r["area"] if r.get("area") else "")),
                             "platform": r.get("platform", "Google"), "stars": r.get("stars") or 5,
                             "title": r.get("title", ""), "date": r.get("date", "")} for r in revs if r.get("text")]
    # Best Google reviews first, the MyBuilder ones stay after them
    goog = [{"text": r["text"], "name": r["name"], "platform": "Google", "stars": 5, "title": "", "date": ""} for r in sorted(GOOGLE_GLASS_REVIEWS, key=lambda r: r["name"] != "Tashan D.")]
    FEATURED_REVIEWS = goog + [r for r in FEATURED_REVIEWS if r["platform"] != "Google"]
    photos = load_json("gallery.json", {}).get("photos") or []
    gal = []
    for ph in photos:
        stem = image_stem(ph.get("image", ""))
        if not (os.path.exists(os.path.join(SRC, "images", stem + ".webp")) or os.path.exists(os.path.join(OUT, "images", stem + ".webp"))):
            print("WARNING: gallery photo not found:", ph.get("image")); continue
        cat = ph.get("category") or "Windows"
        title = ph.get("title") or cat
        if ph.get("area"): title += ", " + ph["area"]
        gal.append((stem, title, cat, slugify(cat), ph.get("alt") or title))
    if gal:
        GALLERY = gal
        HOME_WORK = [g[0] for g in gal[:6]]

def build_admin():
    d = os.path.join(OUT, "admin"); os.makedirs(d, exist_ok=True)
    cats = ["Windows", "Doors", "French doors", "Patio doors", "Bi-fold doors", "Sliding doors", "Conservatories", "Roof lanterns", "Glass & repairs"]
    plat_fields = "".join(f"""
          - label: "{p['name']}"
            name: "{p['key']}"
            widget: object
            fields:
              - {{label: "Profile link (Read all reviews)", name: url, widget: string, required: false}}
              - {{label: "Score shown (e.g. 4.9 or 100%)", name: score, widget: string, required: false}}
              - {{label: "Stars to show (0-5)", name: stars, widget: number, value_type: int, min: 0, max: 5, required: false}}
              - {{label: "Number of reviews", name: count, widget: number, value_type: int, required: false}}
              - {{label: "Official badge / widget code (optional)", name: widget, widget: text, required: false}}
              - {{label: "Live reviews ID (MyJobQuote userId from the badge code)", name: live_id, widget: string, required: false}}""" for p in REVIEW_PLATFORMS)
    open(os.path.join(d, "config.yml"), "w").write(f"""# Admin panel settings (Decap CMS). Sign in with the GitHub account that owns the repository.
backend:
  name: github
  repo: {GITHUB_REPO}
  branch: main
  commit_messages:
    update: "Update {{{{collection}}}} via admin"
media_folder: "src/images/uploads"
public_folder: "/images/uploads"
site_url: {DOMAIN}
locale: en
collections:
  - name: content
    label: "Website content"
    editor: {{preview: false}}
    files:
      - label: "Reviews (shown on the site)"
        name: reviews
        file: data/reviews.json
        fields:
          - label: Reviews
            name: reviews
            widget: list
            summary: "{{{{fields.name}}}} — {{{{fields.platform}}}}"
            fields:
              - {{label: "Customer name (e.g. Sarah K.)", name: name, widget: string}}
              - {{label: "Area (optional, e.g. Croydon)", name: area, widget: string, required: false}}
              - {{label: Platform, name: platform, widget: select, options: ["Google", "MyBuilder", "MyJobQuote"]}}
              - {{label: Stars, name: stars, widget: number, value_type: int, min: 1, max: 5, default: 5}}
              - {{label: "Job title (optional)", name: title, widget: string, required: false}}
              - {{label: "Review text (copy it exactly)", name: text, widget: text}}
              - {{label: "Date (optional)", name: date, widget: string, required: false}}
      - label: "Homepage slideshow (house photos)"
        name: hero
        file: data/hero.json
        fields:
          - label: "Slides (change every 2 seconds)"
            name: slides
            widget: list
            summary: "{{{{fields.alt}}}}"
            fields:
              - {{label: "Photo (landscape works best)", name: image, widget: image, choose_url: false}}
              - {{label: "Short description for Google (e.g. Grey bi-fold doors, Croydon)", name: alt, widget: string}}
      - label: "Real results (before & after)"
        name: before_after
        file: data/before_after.json
        fields:
          - label: "Before & after pairs (up to 3 shown)"
            name: items
            widget: list
            summary: "{{{{fields.title}}}}"
            fields:
              - {{label: "Title (e.g. Misted glass replaced in the same frame)", name: title, widget: string}}
              - {{label: "Area (e.g. Ilford)", name: area, widget: string}}
              - {{label: "One-line description of the job", name: description, widget: string}}
              - {{label: "Show on service page", name: service, widget: select, options: {json.dumps([x["slug"] for x in SERVICES])}, required: false}}
              - {{label: "Before photo", name: before, widget: image, choose_url: false}}
              - {{label: "After photo (same angle if possible)", name: after, widget: image, choose_url: false}}
      - label: "Configurator size rules (mm)"
        name: configurator
        file: data/configurator.json
        fields:
          - label: Windows
            name: windows
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
              - {{label: "Widest window with 2 panels", name: two_panel_max, widget: number, value_type: int}}
              - {{label: "Widest window with 3 panels", name: three_panel_max, widget: number, value_type: int}}
              - {{label: "Top lights offered from height", name: fanlight_from, widget: number, value_type: int}}
              - {{label: "Top light height", name: fanlight_height, widget: number, value_type: int}}
              - {{label: "Lowest side-hung sash height", name: side_hung_min_height, widget: number, value_type: int}}
          - label: French doors
            name: french
            widget: object
            fields:
              - {{label: "Smallest pair of doors (total width)", name: door_min, widget: number, value_type: int}}
              - {{label: "Largest pair of doors (total width)", name: door_max, widget: number, value_type: int}}
              - {{label: "Smallest side panel", name: side_min, widget: number, value_type: int}}
          - label: Bi-fold doors
            name: bifold
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
          - label: Sliding doors
            name: sliding
            widget: object
            fields:
              - {{label: "Smallest panel width", name: min_panel, widget: number, value_type: int}}
              - {{label: "Largest panel width", name: max_panel, widget: number, value_type: int}}
              - {{label: "Most panels", name: max_panels, widget: number, value_type: int}}
      - label: "Recent work photos"
        name: gallery
        file: data/gallery.json
        fields:
          - label: Photos
            name: photos
            widget: list
            summary: "{{{{fields.title}}}}"
            fields:
              - {{label: Photo, name: image, widget: image, choose_url: false}}
              - {{label: "Title (e.g. Bi-fold doors)", name: title, widget: string}}
              - {{label: Category, name: category, widget: select, options: {json.dumps(cats)}}}
              - {{label: "Area (e.g. Croydon)", name: area, widget: string, required: false}}
              - {{label: "Short description for Google (alt text)", name: alt, widget: string, required: false}}
      - label: "Review sites (ratings and links)"
        name: platforms
        file: data/platforms.json
        fields:{plat_fields}
""")
    open(os.path.join(d, "index.html"), "w").write(f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Admin | {BRAND}</title><link rel="icon" href="../favicon.png"></head>
<body><script src="https://unpkg.com/decap-cms@^3.0.0/dist/decap-cms.js"></script></body></html>""")

def build_netlify_files():
    open(os.path.join(ROOT, "netlify.toml"), "w").write("""# Netlify builds the site from this repository on every change (including edits made in /admin).
[build]
  command = "python3 build.py"
  publish = "dist"

[build.environment]
  PYTHON_VERSION = "3.11"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=604800"
[[headers]]
  for = "/images/*"
  [headers.values]
    Cache-Control = "public, max-age=2592000"
[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
""")
    open(os.path.join(ROOT, "requirements.txt"), "w").write("Pillow>=10\n")
    lines = [f"/{old.lstrip('/')}  /{new}  301!" for old, new in REDIRECTS.items()]
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(lines) + ("\n" if lines else ""))

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    process_uploads(); apply_admin_data()
    prepare_repair_guides()
    build_home(); build_door_styles(); build_composite_styles(); build_prices(); build_design(); build_services(); build_areas(); build_ilford(); build_towns(); build_landings(); build_sofa(); build_dagenham_repairs(); build_loughton_repairs(); build_chigwell_repairs(); build_work(); build_landlords(); build_care_homes(); build_trickle_vents(); build_awaabs_law(); build_blocks_of_flats(); build_restrictors(); build_conservatory_repairs(); build_leaks(); build_survey_report(); build_price_index(); build_reviews(); build_about()
    build_contact(); build_thanks(); build_privacy(); build_cookies(); build_terms(); build_blog(); build_404(); build_redirects(); build_seo_files(); build_admin(); build_netlify_files()
    print(f"Built {len(PAGES)} indexable pages into {OUT}")
