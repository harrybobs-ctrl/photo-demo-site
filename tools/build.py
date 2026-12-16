# -*- coding: utf-8 -*-
"""Static page generator (optional, developer-only).

The generated HTML is committed, so GitHub Pages needs no build step.
Re-run only if you change page templates or content.py:

    python3 tools/build.py
"""
import json, os, re, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import IMAGES, SERVICES, CORPORATE, GALLERY_TABS, HOME_FAQS, PACKAGES, FORM_SERVICES, by_cat, U

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE_URL = "https://harrybobs-ctrl.github.io/photographydemo2/"

# No-JS fallback values (the default tenant). JS replaces them per customer.
DEFAULTS = {
    "city": "Chennai", "state": "Tamil Nadu", "biz": "Little Lotus Studios",
    "photographer": "Karthik Raman", "phone": "+91 98765 43210", "years": "8",
    "reviews": "1,200+", "rating": "4.9", "families": "1800+", "shoots": "2000+",
    "founded": "2018", "tagline": "Where little moments become lifelong memories.",
    "email": "hello@littlelotusstudios.in",
    "address": "2nd Floor, Lotus Arcade, 14 Usman Road, T. Nagar, Chennai, Tamil Nadu 600017",
}
TOK = re.compile(r"\{(\w+)\}")

def t(s):
    """Text with live tokens -> HTML with data-cfg spans."""
    s = html.escape(s, quote=False)
    return TOK.sub(lambda m: f'<span data-cfg="{m.group(1)}">{html.escape(DEFAULTS[m.group(1)])}</span>', s)

def plain(s):
    return TOK.sub(lambda m: DEFAULTS[m.group(1)], s)

def esc(s):
    return html.escape(s, quote=True)

def src(i, w):
    return f"{U}{i}?auto=format&fit=crop&w={w}&q=80"

def img(i, sizes="(max-width: 768px) 100vw, 50vw", cls="", eager=False, ratio=None, alt=None):
    a = alt or IMAGES[i][0]
    srcset = ", ".join(f"{src(i, w)} {w}w" for w in (480, 800, 1200, 1600, 2000))
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{src(i, 1200)}" srcset="{srcset}" sizes="{sizes}" '
            f'alt="{esc(a)}" {load} decoding="async" width="1200" height="800">')

ICON = {
 "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
 "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 100 10 5 5 0 000-10zm0 8.2a3.2 3.2 0 110-6.4 3.2 3.2 0 010 6.4zM17.3 5.4a1.2 1.2 0 100 2.4 1.2 1.2 0 000-2.4zM12 2.2c-2.7 0-3 0-4 .1-3.6.2-5.6 2.2-5.8 5.8-.1 1-.1 1.3-.1 4s0 3 .1 4c.2 3.6 2.2 5.6 5.8 5.8 1 .1 1.3.1 4 .1s3 0 4-.1c3.6-.2 5.6-2.2 5.8-5.8.1-1 .1-1.3.1-4s0-3-.1-4c-.2-3.6-2.2-5.6-5.8-5.8-1-.1-1.3-.1-4-.1zm0 1.8c2.6 0 2.9 0 4 .1 2.6.1 3.8 1.3 3.9 3.9.1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.6-1.3 3.8-3.9 3.9-1 .1-1.4.1-4 .1s-3 0-4-.1c-2.6-.1-3.8-1.3-3.9-3.9-.1-1-.1-1.3-.1-4s0-3 .1-4C4.2 5.4 5.4 4.2 8 4.1c1-.1 1.4-.1 4-.1z"/></svg>',
 "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 00-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 001 7.2 31 31 0 00.5 12a31 31 0 00.5 4.8 3 3 0 002.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 002.1-2.1 31 31 0 00.5-4.8 31 31 0 00-.5-4.8zM9.7 15V9l5.8 3-5.8 3z"/></svg>',
 "pinterest": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.5A10.5 10.5 0 008.2 21.8c-.1-.9-.2-2.2 0-3.2l1.3-5.4s-.3-.7-.3-1.7c0-1.6.9-2.8 2.1-2.8 1 0 1.5.7 1.5 1.6 0 1-.6 2.5-1 3.9-.3 1.2.6 2.1 1.7 2.1 2.1 0 3.7-2.2 3.7-5.4 0-2.8-2-4.8-4.9-4.8-3.4 0-5.3 2.5-5.3 5.1 0 1 .4 2.1.9 2.7.1.1.1.2.1.4l-.3 1.4c-.1.2-.2.3-.4.2-1.5-.7-2.4-2.9-2.4-4.6 0-3.8 2.7-7.2 7.9-7.2 4.1 0 7.3 2.9 7.3 6.9 0 4.1-2.6 7.4-6.2 7.4-1.2 0-2.3-.6-2.7-1.4l-.7 2.8c-.3 1-1 2.3-1.5 3.1A10.5 10.5 0 1012 1.5z"/></svg>',
 "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 3.5A11.8 11.8 0 002 17.7L.4 23.6l6-1.6a11.8 11.8 0 005.6 1.4h.1A11.8 11.8 0 0020.5 3.5zM12 21.4a9.8 9.8 0 01-5-1.4l-.4-.2-3.6.9 1-3.5-.2-.4a9.8 9.8 0 1118.1-5.2A9.8 9.8 0 0112 21.4zm5.4-7.3c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.2l-.9 1.1c-.2.2-.3.2-.6.1a8 8 0 01-4-3.5c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 00-.8.4 3.4 3.4 0 00-1 2.5 5.9 5.9 0 001.2 3.1 13.5 13.5 0 005.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 002-1.4 2.5 2.5 0 00.2-1.4c-.1-.2-.3-.3-.6-.4z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 006.6 6.6l2.2-2.2a1 1 0 011-.2 11.4 11.4 0 003.6.6 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1 11.4 11.4 0 00.6 3.6 1 1 0 01-.3 1z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 00-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1010 10A10 10 0 0012 2zm0 18a8 8 0 118-8 8 8 0 01-8 8zm.5-13H11v6l5.2 3.2.8-1.3-4.5-2.7z"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2L3 14h7l-1 8 10-12h-7z"/></svg>',
 "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.2 5.3l-1.4 1.4 4.3 4.3H4v2h12.1l-4.3 4.3 1.4 1.4L20 12z"/></svg>',
}

def social(cls="social"):
    return f'<div class="{cls}" data-social>' + "".join(
        f'<a href="#" data-link="{n}" target="_blank" rel="noopener" aria-label="{n.title()}">{ICON[n]}</a>'
        for n in ("facebook", "instagram", "youtube", "pinterest")) + "</div>"

# ----------------------------------------------------------------- chrome
def header(r, active):
    def li(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<li><a href="{r}{href}"{cur}>{label}</a></li>'
    dd = "".join(f'<li><a href="{r}services/{s["slug"]}/"{" aria-current=\"page\"" if active==s["slug"] else ""}>{esc(s["name"])}</a></li>' for s in SERVICES)
    svc_cur = ' aria-current="page"' if active == "services" else ""
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" id="top">
  <div class="container header-inner">
    <a class="brand" href="{r or './'}" aria-label="Home">
      <span class="brand-mark" data-cfg-initials aria-hidden="true">LL</span>
      <span class="brand-text"><span class="brand-name" data-cfg="biz">{DEFAULTS["biz"]}</span><span class="brand-sub">Photography Studio</span></span>
    </a>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <ul class="nav-list">
        {li("./" if not r else "", "Home", "home")}
        {li("about/", "About Us", "about")}
        <li class="has-dropdown">
          <a href="{r}services/"{svc_cur}>Services</a>
          <button class="dd-toggle" type="button" aria-expanded="false" aria-label="Show service pages"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10l5 5 5-5z"/></svg></button>
          <ul class="dropdown">{dd}</ul>
        </li>
        {li("contact/", "Contact Us", "contact")}
        {li("gallery/", "Gallery", "gallery")}
      </ul>
      <div class="nav-mobile-extra">
        <a class="btn btn-primary btn-block" href="{r}contact/">Book Now</a>
        {social("social social-dark")}
      </div>
    </nav>
    <div class="header-actions">
      {social("social header-social")}
      <a class="btn btn-primary header-cta" href="{r}contact/">Book Now</a>
      <button class="nav-toggle" type="button" aria-controls="main-nav" aria-expanded="false" aria-label="Toggle Menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>'''

def cta_band(r):
    return f'''<section class="cta-band" aria-labelledby="cta-h">
  <div class="cta-bg">{img("1773243086577-5a98bc868a2f", sizes="100vw")}</div>
  <div class="container cta-inner reveal">
    <h2 id="cta-h">Let's capture your <em>story.</em></h2>
    <p>Tell us what you're planning, a newborn shoot, a wedding or a milestone, and we'll take it from there.</p>
    <div class="btn-row center">
      <a class="btn btn-primary btn-lg" href="{r}contact/">Book Your Session</a>
      <a class="btn btn-outline-light btn-lg" href="#" data-link="tel">{ICON["phone"]}<span>Call: <span data-cfg="phone">{DEFAULTS["phone"]}</span></span></a>
    </div>
  </div>
</section>'''

def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in SERVICES)
    svc += f'<li><a href="{r}contact/">Half Saree/Dhoti Shoot</a></li><li><a href="{r}contact/">Corporate shoots</a></li>'
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a class="brand brand-light" href="{r or './'}"><span class="brand-mark" data-cfg-initials aria-hidden="true">LL</span><span class="brand-text"><span class="brand-name" data-cfg="biz">{DEFAULTS["biz"]}</span><span class="brand-sub">Photography Studio</span></span></a>
      <p><span data-cfg="tagline">{DEFAULTS["tagline"]}</span> Premium photography studio in <span data-cfg="city">{DEFAULTS["city"]}</span>.</p>
      {social("social social-light")}
    </div>
    <div class="footer-col">
      <h3>Quick Links</h3>
      <ul><li><a href="{r or './'}">Home</a></li><li><a href="{r}about/">About</a></li><li><a href="{r}services/">Services</a></li><li><a href="{r}gallery/">Gallery</a></li><li><a href="{r}contact/">Contact</a></li></ul>
    </div>
    <div class="footer-col footer-col-wide">
      <h3>Quick Links</h3>
      <ul class="cols-2">{svc}</ul>
    </div>
    <div class="footer-col">
      <h3>Get in Touch</h3>
      <ul class="contact-list">
        <li>{ICON["pin"]}<a href="#" data-link="maps" target="_blank" rel="noopener"><span data-cfg="address">{DEFAULTS["address"]}</span></a></li>
        <li>{ICON["phone"]}<a href="#" data-link="tel"><span data-cfg="phone">{DEFAULTS["phone"]}</span></a></li>
        <li>{ICON["mail"]}<a href="#" data-link="mailto"><span data-cfg="email">{DEFAULTS["email"]}</span></a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <p>&copy; <span data-year>2026</span> <span data-cfg="biz">{DEFAULTS["biz"]}</span>. All rights reserved.</p>
      <a href="#" data-link="whatsapp" data-wa-msg="Hi! I'd like to know your photoshoot pricing." target="_blank" rel="noopener">Ask about photoshoot pricing on WhatsApp</a>
    </div>
  </div>
</footer>
<a class="wa-float" href="#" data-link="whatsapp" target="_blank" rel="noopener" aria-label="WhatsApp us">{ICON["whatsapp"]}<span class="wa-label">WhatsApp us</span><span class="wa-badge" aria-hidden="true">1</span></a>
<div class="lightbox" id="lightbox" hidden role="dialog" aria-modal="true" aria-label="Image viewer">
  <button class="lb-close" type="button" aria-label="Close">&times;</button>
  <button class="lb-prev" type="button" aria-label="Previous image">&#8249;</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" type="button" aria-label="Next image">&#8250;</button>
</div>'''

def head(r, page):
    og = src(page["image"], 1200).replace("w=1200", "w=1200&h=630")
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(plain(page["title"]))}</title>
<meta name="description" content="{esc(plain(page["desc"]))}">
<link rel="canonical" href="{SITE_URL}{page["path"]}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#2a1d1a">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{esc(DEFAULTS["biz"])}">
<meta property="og:title" content="{esc(plain(page["title"]))}">
<meta property="og:description" content="{esc(plain(page["desc"]))}">
<meta property="og:url" content="{SITE_URL}{page["path"]}">
<meta property="og:image" content="{esc(og)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(plain(page["title"]))}">
<meta name="twitter:description" content="{esc(plain(page["desc"]))}">
<meta name="twitter:image" content="{esc(og)}">
<link rel="icon" href="{r}assets/images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://images.unsplash.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="{r}assets/css/styles.css">
<link rel="stylesheet" href="{r}assets/css/responsive.css">
<script>document.documentElement.className+=" js";setTimeout(function(){{document.documentElement.classList.add("cfg-ready")}},1500);
window.PAGE={json.dumps({k: page[k] for k in ("title","desc","path","image","crumbs","faq","type") if k in page}, ensure_ascii=False)};
window.SITE_ROOT={json.dumps(r)};</script>
<script src="{r}assets/js/site-config.js"></script>
<script src="{r}assets/js/main.js" defer></script>
<script src="{r}assets/js/navigation.js" defer></script>
<script src="{r}assets/js/gallery.js" defer></script>
</head>
<body class="page-{page["type"]}">'''

def breadcrumbs(r, crumbs):
    items = []
    for i, (name, path) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{t(name)}</li>')
        else:
            items.append(f'<li><a href="{(r + path) or './'}">{t(name)}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'

def page_hero(r, crumbs, eyebrow, h1, text, image, extra=""):
    return f'''<section class="page-hero">
  <div class="page-hero-bg">{img(image, sizes="100vw", eager=True)}</div>
  <div class="container page-hero-inner">
    {breadcrumbs(r, crumbs)}
    <p class="eyebrow eyebrow-light">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{text}</p>
    {extra}
  </div>
</section>'''

# ----------------------------------------------------------------- blocks
def service_cards(r, heading_tag="h3"):
    cards = []
    for s in SERVICES:
        cards.append(f'''<article class="svc-card reveal">
  <a class="svc-media" href="{r}services/{s["slug"]}/" tabindex="-1" aria-hidden="true">{img(s["cover"], sizes="(max-width: 600px) 100vw, (max-width: 1024px) 50vw, 33vw")}</a>
  <div class="svc-body">
    <{heading_tag}><a href="{r}services/{s["slug"]}/">{esc(s["name"])}</a></{heading_tag}>
    <p>{t(s["card"])}</p>
    <a class="link-arrow" href="{r}services/{s["slug"]}/">Learn More {ICON["arrow"]}</a>
  </div>
</article>''')
    c = CORPORATE
    cards.append(f'''<article class="svc-card reveal">
  <a class="svc-media" href="{r}contact/" tabindex="-1" aria-hidden="true">{img(c["cover"], sizes="(max-width: 600px) 100vw, (max-width: 1024px) 50vw, 33vw")}</a>
  <div class="svc-body">
    <{heading_tag}><a href="{r}contact/">{c["name"]}</a></{heading_tag}>
    <p>{t(c["card"])}</p>
    <a class="link-arrow" href="{r}contact/">Enquire about corporate photography {ICON["arrow"]}</a>
  </div>
</article>''')
    return '<div class="svc-grid">' + "\n".join(cards) + "</div>"

def stats_section():
    items = [("shoots", "Shoots Completed"), ("families", "Happy Families"), ("rating", "Average Rating"), ("years", "Years Of Experience")]
    cells = "".join(f'<div class="stat reveal"><span class="stat-num" data-count data-cfg="{k}">{DEFAULTS[k]}</span><span class="stat-label">{l}</span></div>' for k, l in items)
    return f'''<section class="stats-section" aria-labelledby="stats-h">
  <div class="container">
    <div class="section-head center reveal">
      <h2 id="stats-h">Trusted by <span data-cfg="families">{DEFAULTS["families"]}</span> <span data-cfg="city">{DEFAULTS["city"]}</span> Families and Counting.</h2>
      <p>Every number below is a family who trusted us with a moment they can never repeat, and walked away with photos they'll keep forever.</p>
    </div>
    <div class="stats-grid">{cells}</div>
  </div>
</section>'''

def about_cards():
    cards = [("Newborn & Baby Specialists", "Gentle, unhurried sessions designed around feeds, naps and your baby's comfort."),
             ("Maternity & Family Storytellers", "From the bump to Half Saree and Cake Smash, every family milestone in one place."),
             ("Wedding & Couple Experts", "Pre-wedding, post-wedding and couple shoots with a cinematic, candid eye.")]
    return '<div class="feature-cards">' + "".join(
        f'<div class="feature-card reveal"><span class="feature-icon">{ICON["star"]}</span><h4>{a}</h4><p>{b}</p></div>' for a, b in cards) + "</div>"

def gallery_block(limit=None, show_all_link=None, r=""):
    tabs = "".join(f'<button type="button" role="tab" class="tab{" is-active" if i==0 else ""}" aria-selected="{"true" if i==0 else "false"}" data-filter="{k}">{v}</button>' for i, (k, v) in enumerate(GALLERY_TABS))
    items = []
    for k, _ in GALLERY_TABS:
        ids = by_cat(k)
        if k == "baby-themed":
            ids = ids[:12]
        if limit:
            ids = ids[:limit]
        for i in ids:
            items.append(f'<a class="g-item" href="{src(i, 2000)}" data-cat="{k}" data-caption="{esc(IMAGES[i][0])}">{img(i, sizes="(max-width: 600px) 50vw, (max-width: 1024px) 33vw, 25vw")}</a>')
    more = f'<div class="btn-row center"><a class="btn btn-dark" href="{r}gallery/">View Full Gallery</a></div>' if show_all_link else ""
    return f'''<div class="tabs" role="tablist" aria-label="Gallery categories">{tabs}</div>
<div class="gallery-grid" data-gallery>{"".join(items)}</div>{more}'''

def faq_block(faqs):
    return '<div class="faq-list">' + "".join(
        f'<details class="faq-item reveal"{" open" if i==0 else ""}><summary><h3>{t(q)}</h3><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-a"><p>{t(a)}</p></div></details>'
        for i, (q, a) in enumerate(faqs)) + "</div>"

def booking_block(r, heading, eyebrow="Book a Session", preselect=""):
    opts = "".join(f'<option{" selected" if o==preselect else ""}>{esc(o)}</option>' for o in FORM_SERVICES)
    return f'''<section class="booking" id="book" aria-labelledby="book-h">
  <div class="container booking-grid">
    <div class="booking-info reveal">
      <p class="eyebrow">{eyebrow}</p>
      <h2 id="book-h">{heading}</h2>
      <p>Send us a message on WhatsApp or fill in the form, and we'll reply within 2 hours during studio hours.</p>
      <ul class="info-list">
        <li>{ICON["pin"]}<div><strong>Studio Location</strong><a href="#" data-link="maps" target="_blank" rel="noopener"><span data-cfg="address">{DEFAULTS["address"]}</span></a></div></li>
        <li>{ICON["clock"]}<div><strong>Studio Hours</strong><dl class="hours" data-hours></dl><small>Holiday hours may vary.</small></div></li>
        <li>{ICON["bolt"]}<div><strong>Quick Response</strong><span>We reply within 2 hours during business hours.</span></div></li>
      </ul>
    </div>
    <form class="booking-form reveal" data-booking novalidate>
      <div class="field"><label for="f-name">Your Name*</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field-row">
        <div class="field"><label for="f-phone">Your Phone*</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
        <div class="field"><label for="f-email">Your Email*</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field-row">
        <div class="field"><label for="f-service">Select Service</label><select id="f-service" name="service"><option value="">Select Service</option>{opts}</select></div>
        <div class="field"><label for="f-date">Preferred Date</label><input id="f-date" name="date" type="date"></div>
      </div>
      <div class="field"><label for="f-msg">Message*</label><textarea id="f-msg" name="message" rows="4" required></textarea></div>
      <p class="form-note" role="status" aria-live="polite"></p>
      <button class="btn btn-primary btn-lg btn-block" type="submit">Book Now</button>
      <p class="form-small">Submitting opens WhatsApp with your details filled in.</p>
    </form>
  </div>
</section>'''

def related_links(r, current):
    others = [s for s in SERVICES if s["slug"] != current][:4]
    return '<div class="related-grid">' + "".join(
        f'<a class="related-card" href="{r}services/{s["slug"]}/">{img(s["cover"], sizes="(max-width: 600px) 50vw, 25vw")}<span>{esc(s["name"])}</span></a>' for s in others) + "</div>"

def wrap(r, page, active, body):
    return head(r, page) + "\n" + header(r, active) + f'\n<main id="main">\n{body}\n{cta_band(r)}\n</main>\n' + footer(r) + "\n</body>\n</html>\n"

# ----------------------------------------------------------------- pages
def home():
    r = ""
    slides = ["1791013908525-774ca6447202", "1630526720753-aa4e71acf67d", "1568043625493-2b0633c7c491", "1780329935489-b7b4d5d834e4"]
    slide_html = "".join(f'<div class="hero-slide{" is-active" if i==0 else ""}">{img(s, sizes="100vw", eager=(i==0))}</div>' for i, s in enumerate(slides))
    pk = "".join(f'''<article class="pkg-card{" is-featured" if i==1 else ""} reveal">
  {'<span class="pkg-flag">Most Loved</span>' if i==1 else ''}
  <h3>{n}</h3><p class="pkg-sub">{sub}</p><p class="pkg-desc">{d}</p>
  <p class="pkg-inc">Included</p>
  <ul class="check-list">{"".join(f"<li>{ICON['check']}{b}</li>" for b in bl)}</ul>
  <a class="btn {"btn-primary" if i==1 else "btn-dark"} btn-block" href="#" data-link="whatsapp" data-wa-msg="Hi! Please share {n} package pricing." target="_blank" rel="noopener">{n} pricing on WhatsApp</a>
</article>''' for i, (n, sub, d, bl) in enumerate(PACKAGES))
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-slides" aria-hidden="true">{slide_html}</div>
  <div class="container hero-inner">
    <p class="hero-biz"><strong data-cfg="biz">{DEFAULTS["biz"]}</strong></p>
    <h1 id="hero-h"><span data-cfg="city">{DEFAULTS["city"]}</span>'s Most-Loved Photography Studio for <em>Life's Biggest Moments</em></h1>
    <p class="lead">Newborns, maternity, first birthdays and pre-weddings, captured with patience, warmth and an eye for the moments you'll want to relive.</p>
    <div class="btn-row">
      <a class="btn btn-primary btn-lg" href="contact/">Book Your Session</a>
      <a class="btn btn-outline-light btn-lg" href="gallery/">View Gallery</a>
    </div>
    <p class="hero-rating"><span class="stars" aria-hidden="true">{ICON["star"]*5}</span><span><span data-cfg="rating">{DEFAULTS["rating"]}</span> rating from <span data-cfg="reviews">{DEFAULTS["reviews"]}</span> Google Reviews</span></p>
  </div>
  <a class="scroll-cue" href="#services" aria-label="Scroll to services"><span></span></a>
</section>

<section class="section" id="services" aria-labelledby="svc-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">What We Shoot</p>
      <h2 id="svc-h">Every Moment. Artfully Captured.</h2>
      <p>Ten specialised services, each with its own sets, props and pace, so your session fits the milestone, not the other way round.</p>
    </div>
    {service_cards(r)}
  </div>
</section>

{stats_section()}

<section class="section about-split" aria-labelledby="about-h">
  <div class="container split">
    <div class="split-media reveal">
      <div class="media-stack">
        {img("1773243086564-a444f7d8a61b", cls="m-main", sizes="(max-width: 900px) 90vw, 45vw")}
        {img("1780329941563-866557aca9f7", cls="m-float", sizes="(max-width: 900px) 45vw, 22vw")}
      </div>
    </div>
    <div class="split-text reveal">
      <p class="eyebrow">Our Story</p>
      <h2 id="about-h">About Us</h2>
      <p>We're a <span data-cfg="city">{DEFAULTS["city"]}</span> studio of storytellers led by <strong data-cfg="photographer">{DEFAULTS["photographer"]}</strong>. Since <span data-cfg="founded">{DEFAULTS["founded"]}</span> we've photographed over <span data-cfg="shoots">{DEFAULTS["shoots"]}</span> sessions, from first breaths to first dances, for walls, albums and family WhatsApp groups.</p>
      {about_cards()}
      <a class="btn btn-dark" href="contact/">Contact Us</a>
    </div>
  </div>
</section>

<section class="section section-tint" aria-labelledby="pkg-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Packages</p>
      <h2 id="pkg-h">No Hidden Fees. No Awkward Quotes. Just Clear Packages.</h2>
      <p>Three simple packages for every shoot type. Message us on WhatsApp for current prices and available dates.</p>
    </div>
    <div class="pkg-grid">{pk}</div>
  </div>
</section>

<section class="section" aria-labelledby="gal-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Portfolio / Gallery</p>
      <h2 id="gal-h">A Glimpse Into Our World</h2>
    </div>
    {gallery_block(limit=8, show_all_link=True, r=r)}
  </div>
</section>

<section class="section section-tint" aria-labelledby="faq-h">
  <div class="container narrow">
    <div class="section-head center reveal">
      <p class="eyebrow">Good to Know</p>
      <h2 id="faq-h">Frequently Asked Questions</h2>
    </div>
    {faq_block(HOME_FAQS)}
  </div>
</section>

{booking_block(r, "Let's Create Something Beautiful")}'''
    page = {"title": "{biz} | Newborn, Maternity & Wedding Photographer in {city}",
            "desc": "{biz} is a {city} photography studio for newborn, maternity, baby, cake smash, pre-wedding and couple shoots. {rating}★ rated. Book on WhatsApp.",
            "path": "", "image": slides[0], "crumbs": [["Home", ""]], "faq": HOME_FAQS, "type": "home"}
    return wrap(r, page, "home", body)

def about():
    r = "../"
    crumbs = [("Home", ""), ("About Us", "about/")]
    body = page_hero(r, crumbs, "Our Story", 'About <span data-cfg="biz">' + DEFAULTS["biz"] + '</span>',
        t("We're a {city} studio of storytellers. We photograph the moments meant for walls, wallets and the family fridge, from newborns to pre-wedding couples."),
        "1773243086577-5a98bc868a2f") + f'''
<section class="section" aria-labelledby="spec-h">
  <div class="container">
    <h2 class="sr-only" id="spec-h">What we specialise in</h2>
    {about_cards()}
  </div>
</section>
<section class="section section-tint" aria-labelledby="story-h">
  <div class="container split">
    <div class="split-media reveal"><div class="media-stack">{img("1768818928341-3b31b8965c6d", cls="m-main", sizes="(max-width: 900px) 90vw, 45vw")}{img("1604917621956-10dfa7cce2e7", cls="m-float", sizes="(max-width: 900px) 45vw, 22vw")}</div></div>
    <div class="split-text reveal">
      <p class="eyebrow">Since <span data-cfg="founded">{DEFAULTS["founded"]}</span></p>
      <h2 id="story-h">How It Started</h2>
      <p>{t("{biz} began in {founded} with weekend newborn sessions in a small rented room. Led by {photographer}, we've since served families across {city} and {state}, and earned a {rating}-star Google rating from {reviews} reviews.")}</p>
      <p>Today our studio has heated newborn sets, a maternity gown wardrobe, handcrafted themed sets and a team that knows how to make toddlers laugh on cue.</p>
      <a class="btn btn-dark" href="{r}contact/">Contact Us</a>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="phil-h">
  <div class="container narrow center reveal">
    <p class="eyebrow">Our Philosophy</p>
    <h2 id="phil-h">Small by Choice</h2>
    <p class="big-quote">“We would rather give 300 families a year our full attention than rush through 3,000. Every session gets the time, patience and care it deserves.”</p>
    <p class="quote-by">— <span data-cfg="photographer">{DEFAULTS["photographer"]}</span>, Lead Photographer</p>
  </div>
</section>
{stats_section()}'''
    page = {"title": "About {biz} | Family Photographers in {city}",
            "desc": "Meet {biz}, a {city} photography studio led by {photographer}. Newborn, maternity, family and wedding storytellers since {founded}.",
            "path": "about/", "image": "1773243086577-5a98bc868a2f", "crumbs": crumbs, "type": "about"}
    return wrap(r, page, "about", body)

def services_index():
    r = "../"
    crumbs = [("Home", ""), ("Services", "services/")]
    body = page_hero(r, crumbs, "What We Shoot", 'Photography Services in <span data-cfg="city">' + DEFAULTS["city"] + "</span>",
        t("Ten specialised services, each built around a milestone, from a newborn's first weeks to a wall-worthy family portrait."),
        "1630526720753-aa4e71acf67d") + f'''
<section class="section" aria-label="All services">
  <div class="container">{service_cards(r, "h2")}</div>
</section>'''
    page = {"title": "Photography Services in {city} | {biz}",
            "desc": "Newborn, maternity, themed baby, cake smash, pre-birthday, pre-wedding, couple, kids model, fashion and corporate photography in {city} by {biz}.",
            "path": "services/", "image": "1630526720753-aa4e71acf67d", "crumbs": crumbs, "type": "services"}
    return wrap(r, page, "services", body)

def service_page(s):
    r = "../../"
    crumbs = [("Home", ""), ("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]
    hero_extra = f'''<div class="btn-row">
      <a class="btn btn-primary btn-lg" href="#book">Book Your Session</a>
      <a class="btn btn-outline-light btn-lg" href="#" data-link="whatsapp" data-wa-msg="Hi! I'm interested in a {esc(s["name"])}." target="_blank" rel="noopener">{ICON["whatsapp"]}<span>WhatsApp Us</span></a>
    </div>
    <p class="hero-rating"><span class="stars" aria-hidden="true">{ICON["star"]*5}</span><span><span data-cfg="rating">{DEFAULTS["rating"]}</span> from <span data-cfg="reviews">{DEFAULTS["reviews"]}</span> Google Reviews · <span data-cfg="shoots">{DEFAULTS["shoots"]}</span> shoots delivered</span></p>'''
    h1 = f'{esc(s["name"])} in <span data-cfg="city">{DEFAULTS["city"]}</span> <span class="h1-sub">{esc(s["hook"])}</span>'
    gal_ids = by_cat(s["gallery"])
    why_imgs = [i for i in gal_ids if i != s["cover"]][:4]
    why = "".join(f'<div class="why-item reveal"><span class="why-num">{n+1:02d}</span><h3>{t(a)}</h3><p>{t(b)}</p></div>' for n, (a, b) in enumerate(s["why"]))
    opts = "".join(f'''<article class="option-card reveal">
  <div class="option-media">{img(oi, sizes="(max-width: 900px) 100vw, 40vw")}</div>
  <div class="option-body">
    <h3>{t(ot)}</h3>
    <ul class="check-list">{"".join(f"<li>{ICON['check']}{t(b)}</li>" for b in ob)}</ul>
    <dl class="option-meta"><div><dt>Ideal for</dt><dd>{t(ideal)}</dd></div><div><dt>Duration</dt><dd>{t(dur)}</dd></div></dl>
  </div>
</article>''' for (ot, oi, ob, ideal, dur) in s["options"])
    gal = "".join(f'<a class="g-item" href="{src(i, 2000)}" data-caption="{esc(IMAGES[i][0])}">{img(i, sizes="(max-width: 600px) 50vw, (max-width: 1024px) 33vw, 25vw")}</a>' for i in gal_ids)
    steps = "".join(f'<li class="reveal"><span class="t-time">{a}</span><div><h3>{t(b)}</h3><p>{t(c)}</p></div></li>' for a, b, c in s["process"])
    noun = s["noun"]
    preselect = {"newborn-photoshoot": "New Born", "pre-birthday-photoshoot": "Pre-Birthday Photoshoot", "baby-kids-themed-photoshoots": "Baby/Kids Themed Photoshoot",
                 "baby-kids-model-photoshoots": "Baby & Kids Model Photoshoots", "cake-smash-photoshoot": "Cakesmash", "pre-wedding-photoshoot": "Pre-wedding Photoshoot",
                 "maternity-photoshoot": "Maternity", "couple-photoshoot": "Couple Photoshoot", "fashion-model-photoshoots": "Model/fashion shoot"}[s["slug"]]
    body = page_hero(r, crumbs, esc(s["name"]), h1, t(s["intro"]), s["cover"], hero_extra) + f'''
<section class="section" aria-labelledby="why-h">
  <div class="container">
    <div class="section-head reveal">
      <p class="eyebrow">Why {s["who"]} Choose Us</p>
      <h2 id="why-h">{t(s["why_h"])}</h2>
    </div>
    <div class="why-layout">
      <div class="why-grid">{why}</div>
      <div class="why-mosaic reveal">{"".join(img(i, sizes="(max-width: 900px) 50vw, 22vw") for i in why_imgs)}</div>
    </div>
  </div>
</section>

<section class="section section-tint" aria-labelledby="opt-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Shoot Options</p>
      <h2 id="opt-h">{t(s["options_h"])}</h2>
    </div>
    <div class="option-grid">{opts}</div>
  </div>
</section>

<section class="section" aria-labelledby="sg-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Portfolio</p>
      <h2 id="sg-h">A Glimpse Into Our {noun} Work</h2>
    </div>
    <div class="gallery-grid" data-gallery>{gal}</div>
  </div>
</section>

<section class="section section-dark" aria-labelledby="proc-h">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow eyebrow-light">How the Session Works</p>
      <h2 id="proc-h">What Happens During the Shoot</h2>
    </div>
    <ol class="timeline">{steps}</ol>
  </div>
</section>

<section class="section" aria-labelledby="loc-h">
  <div class="container split">
    <div class="split-text reveal">
      <p class="eyebrow">Locations Served</p>
      <h2 id="loc-h">{noun} Shoots Across <span data-cfg="city">{DEFAULTS["city"]}</span></h2>
      <p>{t("We shoot in our studio and travel to homes and locations across {city} and nearby areas in {state}, including:")}</p>
      <ul class="area-chips" data-areas></ul>
      <a class="btn btn-dark" href="#" data-link="maps" target="_blank" rel="noopener">{ICON["pin"]}<span>View Studio on Google Maps</span></a>
    </div>
    <div class="split-media reveal">{img(s["cover"], cls="rounded", sizes="(max-width: 900px) 100vw, 45vw")}</div>
  </div>
</section>

<section class="section section-tint" aria-labelledby="sfaq-h">
  <div class="container narrow">
    <div class="section-head center reveal">
      <p class="eyebrow">FAQ</p>
      <h2 id="sfaq-h">Frequently Asked Questions About {esc(s["name"])}s in <span data-cfg="city">{DEFAULTS["city"]}</span></h2>
    </div>
    {faq_block(s["faqs"])}
    <div class="btn-row center"><a class="btn btn-dark" href="#" data-link="whatsapp" data-wa-msg="Hi! Please share {esc(s["name"])} pricing." target="_blank" rel="noopener">Ask about {noun.lower()} session pricing on WhatsApp</a></div>
  </div>
</section>

<section class="section" aria-labelledby="rel-h">
  <div class="container">
    <div class="section-head center reveal"><p class="eyebrow">Explore More</p><h2 id="rel-h">Related Photography Services</h2></div>
    {related_links(r, s["slug"])}
  </div>
</section>

{booking_block(r, f"Ready to Book Your {noun} Session?", "Book Now", preselect)}'''
    page = {"title": s["name"] + " in {city} | {biz}",
            "desc": plain_trim(s["intro"]),
            "path": f'services/{s["slug"]}/', "image": s["cover"], "crumbs": crumbs, "faq": s["faqs"], "type": "service",
            "service": s["name"]}
    page["desc"] = s["name"] + " in {city} by {biz}. " + s["card"]
    return wrap(r, page, s["slug"], body)

def plain_trim(s):
    return s

def contact():
    r = "../"
    crumbs = [("Home", ""), ("Contact Us", "contact/")]
    extra = f'''<div class="btn-row">
      <a class="btn btn-primary btn-lg" href="#" data-link="whatsapp" target="_blank" rel="noopener">{ICON["whatsapp"]}<span>WhatsApp Us</span></a>
      <a class="btn btn-outline-light btn-lg" href="#" data-link="tel">{ICON["phone"]}<span data-cfg="phone">{DEFAULTS["phone"]}</span></a>
    </div>'''
    body = page_hero(r, crumbs, "Get in Touch", 'Contact <span data-cfg="biz">' + DEFAULTS["biz"] + "</span>",
        "Fill in the form below and we'll get back to you within 24 hours to talk through your ideas, dates and packages.", "1767130298927-2df12c33e5d6", extra) + \
        booking_block(r, "Book a Session With Us", "Book a Session") + f'''
<section class="section section-tint" aria-labelledby="map-h">
  <div class="container">
    <div class="section-head center reveal"><p class="eyebrow">Visit the Studio</p><h2 id="map-h">Find Us in <span data-cfg="city">{DEFAULTS["city"]}</span></h2></div>
    <div class="map-wrap reveal"><iframe data-map title="Studio location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="about:blank"></iframe></div>
  </div>
</section>'''
    page = {"title": "Contact {biz} | Book a Photoshoot in {city}",
            "desc": "Contact {biz} to book a newborn, maternity, baby, pre-wedding or couple photoshoot in {city}. Call, WhatsApp or send an enquiry.",
            "path": "contact/", "image": "1767130298927-2df12c33e5d6", "crumbs": crumbs, "type": "contact"}
    return wrap(r, page, "contact", body)

def gallery():
    r = "../"
    crumbs = [("Home", ""), ("Gallery", "gallery/")]
    body = page_hero(r, crumbs, "Portfolio / Gallery", "Photoshoot Gallery",
        "Every frame here is a real family moment. Browse by category and picture your own story.", "1780329935489-b7b4d5d834e4") + f'''
<section class="section" aria-label="Photo gallery">
  <div class="container">{gallery_block()}</div>
</section>'''
    page = {"title": "Photoshoot Gallery | {biz}, {city}",
            "desc": "Browse newborn, pre-birthday, baby themed, cake smash and maternity photoshoot work by {biz} in {city}.",
            "path": "gallery/", "image": "1780329935489-b7b4d5d834e4", "crumbs": crumbs, "type": "gallery"}
    return wrap(r, page, "gallery", body)

def notfound():
    # 404 lives at the root but can be served for any path: use absolute
    # root from SITE_ROOT detection in JS; links here are root-relative fixes.
    r = ""
    page = {"title": "Page Not Found | {biz}", "desc": "The page you were looking for could not be found.",
            "path": "404.html", "image": "1604917621956-10dfa7cce2e7", "crumbs": [["Home", ""]], "type": "notfound"}
    body = f'''<section class="notfound">
  <div class="container narrow center">
    <p class="eyebrow">Error 404</p>
    <h1>This Frame Is Missing</h1>
    <p class="lead">The page you're looking for has moved or never existed. Let's get you back to the good stuff.</p>
    <div class="btn-row center"><a class="btn btn-primary btn-lg" href="{r or './'}" data-root-link>Back to Home</a><a class="btn btn-dark btn-lg" href="{r}gallery/" data-root-link>View Gallery</a></div>
  </div>
</section>'''
    out = wrap(r, page, "", body).replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    # GitHub Pages serves 404.html at any depth, so set a <base> to the site root first.
    base = ('<script>(function(){var p=location.pathname.split("/");'
            'var root=/\\.github\\.io$/.test(location.hostname)&&p.length>2?"/"+p[1]+"/":"/";'
            'if(location.protocol==="file:")root="./";'
            'document.write(\'<base href="\'+root+\'">\');})();</script>')
    out = out.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + base, 1)
    return out

def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    write("index.html", home())
    write("about/index.html", about())
    write("services/index.html", services_index())
    for s in SERVICES:
        write(f'services/{s["slug"]}/index.html', service_page(s))
    write("contact/index.html", contact())
    write("gallery/index.html", gallery())
    write("404.html", notfound())

    # data files
    write("data/services.json", json.dumps([{
        "slug": s["slug"], "name": s["name"], "url": f'services/{s["slug"]}/', "summary": s["card"],
        "galleryCategory": s["gallery"], "coverImage": src(s["cover"], 1600),
        "options": [o[0] for o in s["options"]], "faqs": [{"q": q, "a": a} for q, a in s["faqs"]]} for s in SERVICES], indent=2, ensure_ascii=False))
    cat_to_pages = {}
    for s in SERVICES:
        cat_to_pages.setdefault(s["gallery"], []).append(s["slug"])
    notes = {
        "kids-model": "No dedicated kids-model library existed; used studio-style child portraits from Unsplash as the closest match.",
        "pre-birthday": "Pre-birthday uses kids birthday and party portraits; closest match to a pre-party themed shoot.",
        "corporate": "Used on the Home/Services 'Corporate Photography' card only (no dedicated page in the top menu).",
        "studio": "Used for About/Contact hero and story imagery.",
        "baby-themed": "Indian babies in traditional/festival styling; used for Baby & Kids Themed.",
    }
    manifest = {"source": "Unsplash (https://unsplash.com) under the Unsplash License: free for commercial use, no attribution required.",
                "delivery": "Hot-linked from images.unsplash.com with responsive srcset (480-2000px wide) for HD clarity.",
                "note": "The reference site's own photos were not copied. Replace any entry with the customer's own photos for a real launch.",
                "categories": {}}
    for i, (alt, cat) in IMAGES.items():
        c = manifest["categories"].setdefault(cat, {"usedOn": cat_to_pages.get(cat, []), "note": notes.get(cat, ""), "images": []})
        c["images"].append({"id": i, "alt": alt, "url": src(i, 2000), "page": f"https://unsplash.com/photos/{i}"})
    write("data/image-manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False))

    urls = ["", "about/", "services/"] + [f'services/{s["slug"]}/' for s in SERVICES] + ["gallery/", "contact/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE_URL}{u}</loc><changefreq>monthly</changefreq><priority>{'1.0' if u=='' else '0.8'}</priority></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    print("built", len(urls), "pages + 404")

if __name__ == "__main__":
    main()
