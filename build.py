#!/usr/bin/env python3
"""
Dan Duyser Digital — static site generator.

No dependencies. Run `python3 build.py` from this directory and it rewrites
every .html file in place. Edit content here, not in the generated HTML, so
the nav / head / footer stay in sync across pages.

Adding /work later: add an entry to NAV and a new page dict to PAGES.
"""

import os
import re
import shutil

# --- things to change before launch -----------------------------------------
SITE_URL = "https://danduyserdigital.com"       # no trailing slash
EMAIL = "dan@danduyserdigital.com"
PHONE_DISPLAY = "(414) 369-4111"                # shown to people
PHONE_TEL = "+14143694111"                      # tel: links
PHONE_SCHEMA = "+1-414-369-4111"                # JSON-LD telephone format
LINKEDIN = "https://www.linkedin.com/in/danduyser"        # Dan's personal profile
LINKEDIN_COMPANY = None  # set to the Dan Duyser Digital company page URL once
                         # it's public, then add it to the Organization
                         # node's "sameAs" in SCHEMA_HOME below. Not the
                         # personal profile above -- that stays Person-only.
SERVICE_AREA = "Milwaukee area and remote nationwide"
# Forms use Netlify's built-in form handling (data-netlify + a matching
# hidden form-name input on each <form>), not a third-party endpoint, so
# there's no service URL to fill in here. Enable "Form detection" once in
# the Netlify UI after the first deploy: docs.netlify.com/manage/forms/setup
# ----------------------------------------------------------------------------

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(HERE, "public")
# Netlify staging and PR builds must not be indexed or counted in production GA.
NON_PRODUCTION = os.environ.get("CONTEXT") in {"branch-deploy", "deploy-preview", "preview-server"}
# Everything Netlify actually serves goes in public/ -- generated pages plus
# copies of css/, js/, assets/, and favicon.ico. HANDOFF.md, IMAGES.md,
# README.md, and build.py itself stay at the repo root, outside public/, so
# they're never deployed as site pages even if Netlify's publish directory
# used to point at the repo root. See netlify.toml (publish = "public").

NAV = [
    ("#work", "Work"),
    ("#services", "Services"),
    ("#about", "About"),
]

MARK_COLOUR = """<svg viewBox="-94 -107 188 214" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
<defs><path id="dm" fill-rule="evenodd" d="M10 8 H48 A42 42 0 0 1 48 92 H10 Z M32 30 H48 A20 20 0 0 1 48 70 H32 Z"/></defs>
<g fill="none" stroke="#3E6350" stroke-width="14" stroke-linejoin="round"><path d="M0 -100 L87 -50 L87 50 L0 100 L-87 50 L-87 -50 Z"/><path d="M0 0 L0 100"/><path d="M-87 -50 L0 0 L87 -50"/></g>
<use href="#dm" fill="#3E6350" transform="matrix(0.6612,0.38,0,0.76,-76.56,-32)"/>
<use href="#dm" fill="#3E6350" transform="matrix(0.6612,-0.38,0,0.76,10.44,6)"/>
<use href="#dm" fill="#B49650" transform="matrix(0.6612,-0.38,0.6612,0.38,-66.12,-50)"/>
</svg>"""

MARK_REVERSED = """<svg viewBox="-94 -107 188 214" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
<defs><path id="dr" fill-rule="evenodd" d="M10 8 H48 A42 42 0 0 1 48 92 H10 Z M32 30 H48 A20 20 0 0 1 48 70 H32 Z"/></defs>
<g fill="none" stroke="#F6F4EC" stroke-width="14" stroke-linejoin="round"><path d="M0 -100 L87 -50 L87 50 L0 100 L-87 50 L-87 -50 Z"/><path d="M0 0 L0 100"/><path d="M-87 -50 L0 0 L87 -50"/></g>
<use href="#dr" fill="#F6F4EC" transform="matrix(0.6612,0.38,0,0.76,-76.56,-32)"/>
<use href="#dr" fill="#F6F4EC" transform="matrix(0.6612,-0.38,0,0.76,10.44,6)"/>
<use href="#dr" fill="#B49650" transform="matrix(0.6612,-0.38,0.6612,0.38,-66.12,-50)"/>
</svg>"""

# The approach-page cube: same drawing, with the three faces addressable so
# each phase can light its own facet as you read.
CUBE = """<svg class="cube is-discover" viewBox="-94 -107 188 214" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Dan Duyser Digital mark: an isometric cube whose three faces stand for Discover, Define, and Deliver.">
<defs><path id="dc" fill-rule="evenodd" d="M10 8 H48 A42 42 0 0 1 48 92 H10 Z M32 30 H48 A20 20 0 0 1 48 70 H32 Z"/></defs>
<path class="face face--define" d="M0 -100 L87 -50 L0 0 L-87 -50 Z"/>
<path class="face face--discover" d="M-87 -50 L0 0 L0 100 L-87 50 Z"/>
<path class="face face--deliver" d="M87 -50 L0 0 L0 100 L87 50 Z"/>
<g fill="none" stroke="#3E6350" stroke-width="14" stroke-linejoin="round"><path d="M0 -100 L87 -50 L87 50 L0 100 L-87 50 L-87 -50 Z"/><path d="M0 0 L0 100"/><path d="M-87 -50 L0 0 L87 -50"/></g>
<use href="#dc" fill="#3E6350" transform="matrix(0.6612,0.38,0,0.76,-76.56,-32)"/>
<use href="#dc" fill="#3E6350" transform="matrix(0.6612,-0.38,0,0.76,10.44,6)"/>
<use href="#dc" fill="#B49650" transform="matrix(0.6612,-0.38,0.6612,0.38,-66.12,-50)"/>
</svg>"""


def cube_icon(phase):
    """A small static copy of the brand cube with one facet lit &mdash; used
    three times in the homepage process section (Discover/Define/Deliver),
    one lit facet each. Same drawing as the logo, just a fixed state instead
    of the old scroll-linked version. The <defs> id is namespaced per phase
    since all three copies land in the same document."""
    svg = CUBE.replace(
        'class="cube is-discover" viewBox="-94 -107 188 214" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The Dan Duyser Digital mark: an isometric cube whose three faces stand for Discover, Define, and Deliver."',
        f'class="cube process-cube is-{phase}" viewBox="-94 -107 188 214" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"',
    )
    return svg.replace('id="dc"', f'id="dc-{phase}"').replace('href="#dc"', f'href="#dc-{phase}"')


CTA_BAND = f"""
<section class="band band--deep">
  <div class="wrap">
    <p class="eyebrow">The offer</p>
    <h2>Not sure what&rsquo;s wrong, only that something is?</h2>
    <p class="mt-md" style="max-width:56ch">If your website doesn&rsquo;t reflect the quality of your work, send it my way. I&rsquo;ll tell you where I&rsquo;d start.</p>
  </div>
</section>

<section class="band" id="contact">
  <div class="wrap">
    <div class="contact-grid">
      <div>
        <p class="eyebrow">Start a conversation</p>
        <h2>Send it my way.</h2>
        <ul class="svc-list mt-md">
          <li><h3>You send the link</h3><p>That&rsquo;s the whole ask. You don&rsquo;t need to diagnose anything first.</p></li>
          <li><h3>I look at it properly</h3><p>Not a five-minute skim &mdash; the pages, the message, how someone would actually move through it.</p></li>
          <li><h3>You get an email</h3><p>Where I&rsquo;d start, and why. Yours to use, whether or not we work together.</p></li>
        </ul>
      </div>
      <form class="form" name="about-contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-validate novalidate>
        <input type="hidden" name="form-name" value="about-contact">
        <div class="field">
          <label for="name">Your name</label>
          <input type="text" id="name" name="name" autocomplete="name" required>
          <p class="error" role="alert"></p>
        </div>

        <div class="field">
          <label for="email">Email</label>
          <input type="email" id="email" name="email" autocomplete="email" required>
          <p class="error" role="alert"></p>
        </div>

        <div class="field">
          <label for="website">Your website</label>
          <span class="hint">The address is enough. Write &ldquo;none&rdquo; if there isn&rsquo;t one yet.</span>
          <input type="text" id="website" name="website" inputmode="url" required>
          <p class="error" role="alert"></p>
        </div>

        <div class="field">
          <label for="organization">Organization <span class="hint" style="display:inline">optional</span></label>
          <input type="text" id="organization" name="organization" autocomplete="organization">
        </div>

        <div class="field">
          <label for="message">What&rsquo;s bothering you about it?</label>
          <span class="hint">Optional &mdash; and if you can&rsquo;t put your finger on it, that&rsquo;s a useful answer too.</span>
          <textarea id="message" name="message"></textarea>
        </div>

        <div class="field">
          <label for="timeline">Timeline <span class="hint" style="display:inline">optional</span></label>
          <select id="timeline" name="timeline">
            <option value="">No particular deadline</option>
            <option>Within a month</option>
            <option>One to three months</option>
            <option>Later this year</option>
            <option>Just exploring</option>
          </select>
        </div>

        <div class="hp" aria-hidden="true">
          <label for="bot-field-about">Leave this field empty</label>
          <input type="text" id="bot-field-about" name="bot-field" tabindex="-1" autocomplete="off">
        </div>

        <button class="btn btn--primary" type="submit">Send it over</button>
        <p class="form-status" role="status" aria-live="polite"></p>
        <p class="form-note">I read everything myself and reply within two business days. No obligation either way &mdash; if I&rsquo;m not the right fit, I&rsquo;ll say so and point you somewhere better.</p>
      </form>
    </div>
  </div>
</section>
"""


def head(page):
    """<head> for one page, including canonical, social cards and JSON-LD."""
    url = SITE_URL + page["path"]
    robots = '\n  <meta name="robots" content="noindex, follow">' if NON_PRODUCTION or page.get("noindex") else ""
    schema = ""
    if page.get("schema"):
        schema = '\n  <script type="application/ld+json">%s</script>' % page["schema"]
    analytics = "" if NON_PRODUCTION else """  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-WCTC1B3B68"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());

    gtag('config', 'G-WCTC1B3B68');
  </script>
"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{analytics}  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page['title']}</title>
  <meta name="description" content="{page['description']}">
  <link rel="canonical" href="{url}">{robots}

  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="Dan Duyser Digital">
  <meta property="og:title" content="{page['title']}">
  <meta property="og:description" content="{page['description']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}/assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Dan Duyser Digital &mdash; You&rsquo;ve proven the work. Now your website should reflect it.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page['title']}">
  <meta name="twitter:description" content="{page['description']}">
  <meta name="twitter:image" content="{SITE_URL}/assets/og-image.jpg">
  <meta name="twitter:image:alt" content="Dan Duyser Digital &mdash; You&rsquo;ve proven the work. Now your website should reflect it.">

  <meta name="theme-color" content="#285441">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preload" href="/assets/fonts/2.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/css/site.css">{schema}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""


def anchor_href(href, page):
    """NAV entries and the contact CTA are same-page anchors (#services,
    #about, #contact) that only resolve on the homepage, since that's the
    only page that carries those sections (there's no standalone /about/
    page anymore &mdash; About is a homepage section, and old links to
    /about/ get a 301 to /#about via _redirects). From any other page,
    route home first."""
    if href.startswith("#") and page["path"] != "/":
        return "/" + href
    return href


def header(page):
    links = "".join(
        f'<a href="{anchor_href(href, page)}">{label}</a>\n'
        for href, label in NAV
    )
    contact_href = anchor_href("#contact", page)
    return f"""<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Dan Duyser Digital home">
      <picture>
        <source media="(max-width: 820px)" srcset="/assets/brand/horizontal-color.svg">
        <img src="/assets/brand/horizontal-descriptor-color.svg" alt="Dan Duyser Digital — Website strategy &amp; web design">
      </picture>
    </a>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav" hidden>
      <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      {links}<a class="btn" href="{contact_href}">Let’s talk</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def footer(page):
    links = "".join(
        f'<a href="{anchor_href(href, page)}">{label}</a>\n'
        for href, label in [*NAV, ("#contact", "Contact")]
    )
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a href="/" aria-label="Dan Duyser Digital home">
          <picture>
            <source media="(max-width: 820px)" srcset="/assets/brand/horizontal-color-on-dark.svg">
            <img src="/assets/brand/horizontal-descriptor-color-on-dark.svg" alt="Dan Duyser Digital — Website strategy &amp; web design">
          </picture>
        </a>
        <p>Based in the Greater Milwaukee area</p>
      </div>
      <nav class="foot-nav" aria-label="Footer">{links}</nav>
      <div class="foot-contact">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{LINKEDIN}">LinkedIn</a>
        <p class="sms-label">Also by Dan</p>
        <a class="sms-link" href="https://simplemanstudios.com"><img src="/assets/brand/simple-man-studios.svg" width="24" height="24" alt="">Simple Man Studios</a>
      </div>
    </div>
    <div class="foot-bottom"><p>© 2026 Dan Duyser Digital · <a href="/privacy/">Privacy</a></p></div>
  </div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""


# --- schema -----------------------------------------------------------------
# @graph of Organization + Person + WebSite + an offer catalog matching the
# three services visible on the page. Replaces the old ProfessionalService
# block: no priceRange, no areaServed as a single loose string, and no offer
# names that drifted from what's actually on the page. The Organization node
# intentionally has no "sameAs" yet -- the company LinkedIn page isn't public
# (see LINKEDIN_COMPANY above) -- and must never point at Dan's personal
# profile. The Person node is where the personal profile belongs.
_ORG_SAME_AS = f',\n      "sameAs": ["{LINKEDIN_COMPANY}"]' if LINKEDIN_COMPANY else ""

SCHEMA_HOME = f"""{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "Organization",
      "@id": "{SITE_URL}/#organization",
      "name": "Dan Duyser Digital",
      "description": "Dan Duyser Digital is an independent website strategy and design practice based in the Milwaukee area, helping established small businesses, nonprofits, and independent service providers improve unclear or outdated websites.",
      "url": "{SITE_URL}/",
      "email": "{EMAIL}",
      "telephone": "{PHONE_SCHEMA}",
      "logo": {{
        "@type": "ImageObject",
        "url": "{SITE_URL}/icon-512.png",
        "width": 1024,
        "height": 1024
      }},
      "image": "{SITE_URL}/assets/og-image.jpg",
      "founder": {{
        "@id": "{SITE_URL}/#dan-duyser"
      }},
      "contactPoint": {{
        "@type": "ContactPoint",
        "contactType": "customer service",
        "email": "{EMAIL}",
        "telephone": "{PHONE_SCHEMA}",
        "availableLanguage": "English"
      }},
      "areaServed": [
        {{
          "@type": "Place",
          "name": "Milwaukee metropolitan area"
        }},
        {{
          "@type": "AdministrativeArea",
          "name": "Wisconsin"
        }},
        {{
          "@type": "Country",
          "name": "United States"
        }}
      ],
      "hasOfferCatalog": {{
        "@type": "OfferCatalog",
        "name": "Website strategy and design services",
        "itemListElement": [
          {{
            "@type": "Offer",
            "itemOffered": {{
              "@type": "Service",
              "name": "Website Clarity & Strategy",
              "description": "Identify what is unclear, outdated, or holding your digital presence back and leave with a focused, prioritized plan.",
              "provider": {{
                "@id": "{SITE_URL}/#organization"
              }}
            }}
          }},
          {{
            "@type": "Offer",
            "itemOffered": {{
              "@type": "Service",
              "name": "Website Design & Build",
              "description": "Clarify the message, improve the experience, and build a responsive website that reflects the quality of your work.",
              "provider": {{
                "@id": "{SITE_URL}/#organization"
              }}
            }}
          }},
          {{
            "@type": "Offer",
            "itemOffered": {{
              "@type": "Service",
              "name": "Ongoing Website Advisory",
              "description": "Make focused website, content, conversion, and SEO improvements over time with experienced guidance.",
              "provider": {{
                "@id": "{SITE_URL}/#organization"
              }}
            }}
          }}
        ]
      }}{_ORG_SAME_AS}
    }},
    {{
      "@type": "Person",
      "@id": "{SITE_URL}/#dan-duyser",
      "name": "Dan Duyser",
      "jobTitle": "Founder and Website Strategist",
      "url": "{SITE_URL}/#about",
      "sameAs": ["{LINKEDIN}"],
      "worksFor": {{
        "@id": "{SITE_URL}/#organization"
      }}
    }},
    {{
      "@type": "WebSite",
      "@id": "{SITE_URL}/#website",
      "url": "{SITE_URL}/",
      "name": "Dan Duyser Digital",
      "publisher": {{
        "@id": "{SITE_URL}/#organization"
      }}
    }}
  ]
}}"""

# SCHEMA_ABOUT is superseded by the Person node inside SCHEMA_HOME's @graph
# above (there's no standalone /about/ page to attach it to anyway -- see the
# note above PAGES). Left defined, unused, same as ABOUT_BODY/SERVICES_BODY/
# APPROACH_BODY, in case a standalone About page comes back.
SCHEMA_ABOUT = """{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Dan Duyser",
    "jobTitle": "Digital Strategist and Web Designer",
    "email": "%s",
    "url": "%s/about/",
    "sameAs": ["%s"],
    "worksFor": { "@type": "Organization", "name": "Dan Duyser Digital", "url": "%s" }
  }""" % (EMAIL, SITE_URL, LINKEDIN, SITE_URL)


# --- services data ----------------------------------------------------------

SERVICES = [
    {
        "name": "Digital Presence Strategy",
        "line": "Work out what&rsquo;s actually wrong before spending money fixing the wrong thing.",
        "what": [
            "Business and audience discovery",
            "Current digital presence review",
            "Competitive and comparable research",
            "Positioning recommendations",
            "Digital priorities and roadmap",
            "Website goals and conversion paths",
        ],
        "when": "You know the website isn&rsquo;t working, but you&rsquo;re not sure whether the problem is the site, the message, or who you&rsquo;re aiming at.",
    },
    {
        "name": "Messaging &amp; Positioning",
        "line": "Say what you do in the language your clients already use.",
        "what": [
            "Homepage messaging",
            "Service descriptions",
            "Value proposition",
            "Audience-specific language",
            "Calls to action",
            "Trust and credibility signals",
        ],
        "when": "People understand what you do the moment you explain it in person &mdash; but the website never quite gets them there.",
    },
    {
        "name": "UX, Web Design &amp; Build",
        "line": "A site built around how people actually decide, not around a template.",
        "what": [
            "Site structure",
            "Page hierarchy",
            "Responsive design",
            "Visual direction",
            "Redesign or rebuild",
            "Launch support",
        ],
        "when": "The site is dated, awkward to update, or was built before anyone had decided what it needed to do.",
    },
    {
        "name": "Local SEO &amp; Conversion Foundations",
        "line": "Get found, then turn visits into inquiries.",
        "what": [
            "Basic SEO structure",
            "Local search considerations",
            "Page titles and meta descriptions",
            "Contact, quote, and booking forms",
            "Lead and inquiry pathways",
            "Registration pathways",
        ],
        "when": "You&rsquo;re getting some traffic but few inquiries &mdash; or you&rsquo;re not showing up for the searches that matter near you.",
    },
    {
        "name": "Advisory &amp; Ongoing Improvement",
        "line": "A second opinion between projects, without hiring anyone full time.",
        "what": [
            "Site audits",
            "Prioritized improvement plans",
            "Digital growth recommendations",
            "Content and UX reviews",
            "Post-launch iteration",
            "Lightweight email or marketing strategy",
        ],
        "when": "You have a site that works and you want someone to tell you honestly what to improve next.",
    },
]


def services_html():
    out = ['      <div class="svc-detail-list">\n']
    for i, s in enumerate(SERVICES, start=1):
        items = "".join(f"          <li>{w}</li>\n" for w in s["what"])
        out.append(f"""        <div class="svc-detail card">
          <span class="svc-num">0{i}</span>
          <h2>{s['name']}</h2>
          <p class="lede">{s['line']}</p>
          <ul class="svc-what">
{items}          </ul>
          <p class="svc-when"><strong>When it&rsquo;s right:</strong> {s['when']}</p>
        </div>
""")
    out.append('      </div>\n')
    return "".join(out)


# --- the three homepage offers -----------------------------------------------
# Replaces the five-service breakdown on the homepage itself. SERVICES above
# still exists for the (currently unbuilt) Services page if it comes back.

OFFERS = [
    {
        "name": "Website Clarity &amp; Strategy",
        "outcome": "Understand what is unclear, outdated, or holding your digital presence back &mdash; and leave with a focused plan.",
        "for": "Established businesses that already have a website but are unsure what needs to change first.",
        "ingredients": [
            "Discovery and stakeholder input",
            "Website and messaging audit",
            "Positioning and customer journey",
            "Prioritized roadmap",
        ],
    },
    {
        "name": "Website Design &amp; Build",
        "outcome": "Clarify the message, improve the experience, and build a website that reflects the quality of your work.",
        "for": "Businesses that have outgrown their current site or need a stronger digital presence from the ground up.",
        "ingredients": [
            "Website strategy and structure",
            "Messaging and copy direction",
            "Visual design and responsive build",
            "SEO, conversion, and launch foundations",
        ],
    },
    {
        "name": "Ongoing Website Advisory",
        "outcome": "Make focused improvements over time with experienced guidance and a clear sense of priority.",
        "for": "Businesses that need strategic digital support without hiring a full agency or full-time digital lead.",
        "ingredients": [
            "Website and funnel reviews",
            "Prioritized improvements",
            "Content, conversion, and SEO guidance",
            "Technical or vendor support",
        ],
    },
]


def offers_html():
    out = ['      <div class="offer-list">\n']
    for i, o in enumerate(OFFERS, start=1):
        items = "".join(f"          <li>{w}</li>\n" for w in o["ingredients"])
        out.append(f"""        <div class="offer-row">
          <span class="offer-num">0{i}</span>
          <h3>{o['name']}</h3>
          <p class="lede">{o['outcome']}</p>
          <p class="offer-for"><strong>Best for:</strong> {o['for']}</p>
          <p class="offer-label">This could include</p>
          <ul class="offer-what">
{items}          </ul>
        </div>
""")
    out.append('      </div>\n')
    return "".join(out)


# --- phases -----------------------------------------------------------------

PHASES = [
    {
        "key": "discover",
        "face": "Left face",
        "name": "Discover",
        "body": "Every project begins with understanding the business, audience, goals, and current digital presence. Interviews with you, a proper look at what already exists, and research into who else your prospects are considering.",
        "get": "A written findings document &mdash; what&rsquo;s working, what isn&rsquo;t, and why.",
        "need": "An hour or two of your time, and access to whatever you already have.",
        "long": "One to two weeks.",
    },
    {
        "key": "define",
        "face": "Top face &mdash; gold",
        "name": "Define",
        "body": "The strategic pivot point, where research, positioning, messaging, UX, and business context come together into a clear direction. This is why gold sits on this face of the mark and nowhere else: it&rsquo;s the decision everything else follows from.",
        "get": "Positioning, priorities, and a site structure you&rsquo;ve signed off on before anything gets designed.",
        "need": "One working session, and a decision.",
        "long": "About a week.",
    },
    {
        "key": "deliver",
        "face": "Right face",
        "name": "Deliver",
        "body": "Where the thinking becomes a finished digital experience. Copy, design, and build &mdash; reviewed in stages as it&rsquo;s made rather than revealed at the end &mdash; then launch, search setup, and a handover so you&rsquo;re not dependent on me.",
        "get": "Working pages to react to as they&rsquo;re built, then a live site and documentation.",
        "need": "Timely feedback, and any content only you can supply.",
        "long": "Three to six weeks, depending on size.",
    },
]


def phases_html():
    out = []
    for p in PHASES:
        out.append(f"""        <div class="phase" data-phase="{p['key']}">
          <p class="phase-face">{p['face']}</p>
          <h2>{p['name']}</h2>
          <p>{p['body']}</p>
          <ul class="phase-meta">
            <li><span class="k">What you get</span><span class="v">{p['get']}</span></li>
            <li><span class="k">What I need</span><span class="v">{p['need']}</span></li>
            <li><span class="k">How long</span><span class="v">{p['long']}</span></li>
          </ul>
        </div>
""")
    return "".join(out)


# --- pages ------------------------------------------------------------------

DEFINITION = """Your digital presence is how people experience your business online &mdash; your website, messaging, search visibility, credibility signals, and the path that helps someone take the next step. My work is making all of that agree with each other."""

# The approved responsive homepage is a source template, not exported mockup code.
with open(os.path.join(HERE, "templates", "home.html"), encoding="utf-8") as f:
    HOME_BODY = f.read()


SERVICES_BODY = f"""
<section class="band hero">
  <div class="wrap">
    <p class="eyebrow">Services</p>
    <h1>Digital strategy, messaging,<br>UX, and web design.</h1>
    <p class="lede">Five buckets, named by what they change rather than what they involve.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>Most sites don&rsquo;t have a design problem. They have a clarity problem.</h2>
    <div class="prose mt-md">
      <p>Before anything gets designed, we work out who you&rsquo;re talking to, what they need to know first, and what you want them to do next. The build follows from that &mdash; not the other way around.</p>
      <p>Most projects use three or four of these together. A few only need one. The first conversation is about working out which.</p>
    </div>
    <div class="definition">
      <p>{DEFINITION}</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
{services_html()}  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="eyebrow">How engagements work</p>
    <h2>Scoped as a whole, not itemised.</h2>
    <div class="prose mt-md">
      <p>Engagements combine whichever buckets the situation calls for, and they&rsquo;re priced as a project rather than as a list of parts. That keeps the focus on the outcome you&rsquo;re paying for instead of on a menu of deliverables.</p>
      <p>Some work is strategy only &mdash; discovery and a roadmap, no build. Some is a full project from discovery through launch. Some is advisory, a few times a year. Tell me the situation and I&rsquo;ll tell you which one fits.</p>
    </div>
    <div class="boundaries mt-lg">
      <p>I don&rsquo;t run ad campaigns or manage social accounts. What I do is make sure that when someone lands on your site &mdash; however they got there &mdash; it&rsquo;s clear who you are, what you do, and what to do next.</p>
    </div>
  </div>
</section>
{CTA_BAND}"""

APPROACH_BODY = f"""
<section class="band hero">
  <div class="wrap">
    <p class="eyebrow">The approach</p>
    <h1>Discover.<br>Define.<br><em class="accent">Deliver.</em></h1>
    <p class="lede">Three phases, no surprises, and you always know what happens next.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="prose">
      <p>The mark reflects the process: <strong>Discover, Define, Deliver</strong>. The gold face represents the defining moment &mdash; where strategy, messaging, UX, and business goals come into focus before anything gets built. The cube shape speaks to structure and craft: digital work built from clear decisions, not decoration.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="cube-figure">
      <div class="cube-sticky">
        {CUBE}
      </div>
      <div>
{phases_html()}      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>After launch</h2>
    <div class="prose mt-md">
      <p>A site that nobody maintains starts drifting the week it goes live. You&rsquo;ll get everything you need to run it yourself, and I&rsquo;m available afterwards for audits, reviews, and prioritised improvements &mdash; on whatever cadence actually makes sense. No retainer you don&rsquo;t need.</p>
    </div>
  </div>
</section>
{CTA_BAND}"""

ABOUT_BODY = f"""
<section class="band hero">
  <div class="wrap">
    <p class="eyebrow">About</p>
    <h1>Who you&rsquo;d be working with.</h1>
    <p class="lede">Me. That&rsquo;s the whole answer, and it&rsquo;s rather the point.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="about-head">
      <img class="portrait" src="/assets/dan.webp" width="512" height="512" loading="lazy" decoding="async"
           alt="Dan Duyser, smiling, in front of a concrete wall.">
      <div class="prose">
        <p>I&rsquo;m Dan. I work with people who are good at what they do and tired of explaining it badly online. Small practice, direct contact &mdash; you talk to the person doing the work, start to finish.</p>
        <p>Before this, I spent fifteen-plus years in digital product, e-commerce, and marketing &mdash; the kind of work that teaches you to ask the right questions, cut through complexity, and connect what a business needs with what its customers actually want. I bring that same thinking here, just without the layers a business your size doesn&rsquo;t need.</p>
        <p>Working with one person means less overhead, faster decisions, and no gap between whoever understands your business and whoever builds your site. No account managers, no handoff to a junior team, no pressure to buy services you don&rsquo;t need. It also means a small number of projects at a time &mdash; if I&rsquo;m booked, I&rsquo;ll say so.</p>
      </div>
      <p class="note-inline">Based in the Milwaukee area, married with kids. Outside client work, I care about a lot of the same things that make a business worth visiting in person &mdash; good design, good hospitality, people who take their own quality seriously.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="eyebrow">Who it&rsquo;s for</p>
    <h2>Proven work, lagging presence.</h2>
    <div class="prose mt-md">
      <p>Dan Duyser Digital is for small businesses, independent service providers, nonprofits, and community organizations with proven work &mdash; but a digital presence that hasn&rsquo;t caught up yet.</p>
    </div>
    <div class="definition">
      <p>{DEFINITION}</p>
    </div>
    <div class="boundaries mt-lg">
      <p>I don&rsquo;t run ad campaigns or manage social accounts. What I do is make sure that when someone lands on your site &mdash; however they got there &mdash; it&rsquo;s clear who you are, what you do, and what to do next.</p>
    </div>
  </div>
</section>

<!-- OPTIONAL: once you have one or two, drop testimonials in here. The layout
     below works with two; delete the whole section if you have none yet.
<section class="band">
  <div class="wrap">
    <h2>What clients say</h2>
    <div class="quote-grid mt-lg">
      <figure class="quote">
        <blockquote>Two sentences, specific, in their words.</blockquote>
        <figcaption>Name, Role, Organization</figcaption>
      </figure>
    </div>
  </div>
</section>
-->
{CTA_BAND}"""

NOTFOUND_BODY = """
<section class="band hero">
  <div class="wrap">
    <p class="eyebrow">404</p>
    <h1>That page isn&rsquo;t here.</h1>
    <p class="lede">Either it moved, or the link was wrong. Neither is your fault.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="/">Back to the homepage</a>
      <a class="btn btn--ghost" href="/#contact">Start a conversation</a>
    </div>
  </div>
</section>
"""

PRIVACY_BODY = f"""
<section class="band hero">
  <div class="wrap">
    <p class="eyebrow">Privacy</p>
    <h1>Privacy</h1>
    <p style="color:var(--ink-2); font-size:.875rem; margin-top:14px;">Last updated: August 4, 2026</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="prose">
      <p>Dan Duyser Digital respects your privacy. This page explains what information this website collects and how it is used.</p>

      <h2>Information you provide</h2>
      <p>When you submit the contact form, I may collect:</p>
      <ul>
        <li>your name</li>
        <li>your email address</li>
        <li>your business name or website</li>
        <li>the information you include in your message</li>
      </ul>
      <p>I use this information to review your inquiry, respond to you, determine whether I may be able to help, and communicate about potential or active work.</p>
      <p>Please do not include sensitive personal, financial, medical, or confidential information in the contact form.</p>

      <h2>Website analytics</h2>
      <p>This site uses Netlify Web Analytics to understand broad patterns in site usage, such as pageviews, popular pages, referring sources, general geographic locations, and requests for missing resources.</p>
      <p>Netlify Web Analytics is based on server and content-delivery-network logs rather than client-side tracking scripts. It does not use analytics cookies or advertising trackers on this site.</p>
      <p>Analytics information is used to maintain the site, understand which content is useful, identify technical issues, and improve the website experience.</p>

      <h2>Hosting and form processing</h2>
      <p>This website is hosted by Netlify. Netlify provides site delivery, security, analytics, and contact-form processing. Information submitted through the contact form may be stored and processed through Netlify&rsquo;s services.</p>

      <h2>How information is shared</h2>
      <p>I do not sell your personal information.</p>
      <p>Information may be shared only:</p>
      <ul>
        <li>with service providers needed to host, secure, maintain, or operate the website</li>
        <li>when necessary to respond to your request</li>
        <li>when required by law or to protect legal rights and site security</li>
      </ul>

      <h2>Data retention</h2>
      <p>Contact-form information may be retained for as long as reasonably necessary to respond to your inquiry, maintain business records, support an active working relationship, or meet legal and administrative obligations.</p>
      <p>You may ask me to delete information you submitted, subject to any legitimate legal or business need to retain it.</p>

      <h2>Cookies</h2>
      <p>This site does not currently use advertising cookies or Google Analytics cookies.</p>
      <p>Some third-party links or services may have their own privacy practices. Their policies apply once you leave this website.</p>

      <h2>External links</h2>
      <p>This site may link to external websites, including LinkedIn. I am not responsible for the privacy practices or content of external websites.</p>

      <h2>Your choices</h2>
      <p>You may contact me to:</p>
      <ul>
        <li>ask what personal information you have submitted</li>
        <li>correct information</li>
        <li>request deletion</li>
        <li>ask a question about this privacy notice</li>
      </ul>
      <p>Use the contact form on this website to make a privacy-related request.</p>

      <h2>Changes to this notice</h2>
      <p>This privacy notice may be updated as the website, services, or analytics tools change. The latest revision date will appear at the top of this page.</p>
    </div>
  </div>
</section>
"""

# There's no standalone /about/ page anymore — About is the homepage's
# #about section, and /about/ and /about get a 301 to /#about via
# _redirects (see build(), which also writes that file). ABOUT_BODY,
# CTA_BAND and SCHEMA_ABOUT are left defined above but unused, same as
# SERVICES_BODY/APPROACH_BODY/PHASES, in case a standalone page comes back.
PAGES = [
    {
        "file": "index.html",
        "path": "/",
        "title": "Dan Duyser Digital &mdash; Website Strategy &amp; Web Design",
        "description": "Website strategy, messaging, design, development, and SEO for established small businesses, nonprofits, and independent service providers in Milwaukee and nationwide.",
        "schema": SCHEMA_HOME,
        "body": HOME_BODY,
    },
    {
        "file": "privacy/index.html",
        "path": "/privacy/",
        "title": "Privacy &mdash; Dan Duyser Digital",
        "description": "What this site collects, and what happens to it.",
        "body": PRIVACY_BODY,
    },
    {
        "file": "404.html",
        "path": "/404.html",
        "title": "Page not found &mdash; Dan Duyser Digital",
        "description": "That page isn't here.",
        "noindex": True,
        "body": NOTFOUND_BODY,
    },
]


# First-iteration drafts. Replace with the approved case-study renderer in the next PR.
PROJECT_DRAFTS = [
    ("color-by-merin", "Color by Merin", "A clearer brand. A better path to booking.",
     "A brand and website redesign that brings Merin’s expertise to life, establishes a distinctive identity, and makes it easier for clients to discover, understand, and book her services.",
     "merin-desktop.webp", "Color by Merin homepage"),
    ("artislux", "ArtisLux", "Bringing the artistry of lighting design online.",
     "A photography-led website that reflects the craftsmanship behind ArtisLux’s work, showcases its portfolio, supports discovery through search, and creates a clear path to consultation.",
     "artislux-desktop.webp", "ArtisLux homepage"),
]

for slug, client, heading, summary, photo, alt in PROJECT_DRAFTS:
    PAGES.append({
        "file": f"work/{slug}/index.html",
        "path": f"/work/{slug}/",
        "title": f"{client} — Dan Duyser Digital",
        "description": summary,
        "noindex": True,
        "body": f"""<section class="band">
  <div class="wrap">
    <div class="draft-project">
      <a class="text-link" href="/#work">← Selected work</a>
      <h1>{client}</h1>
      <p class="lede">{heading}</p>
      <p>{summary}</p>
      <img src="/assets/work/{photo}" width="1264" height="790" alt="{alt}">
      <p class="draft-note">Full case study in progress.</p>
      <a class="btn" href="/#contact">Let’s talk about your website</a>
    </div>
  </div>
</section>""",
    })



def strip_entities(text):
    """Titles/descriptions go inside attributes; entities are fine, but the
    sitemap and manifest want plain text."""
    return re.sub(r"&[a-z]+;", lambda m: {"&mdash;": "—", "&amp;": "&", "&rsquo;": "’"}.get(m.group(0), ""), text)


LLMS_TXT = f"""# Dan Duyser Digital

> Dan Duyser Digital is an independent digital strategy and web design practice helping established small businesses, nonprofits, independent service providers, and community organizations improve websites that no longer reflect the quality of their work.

Dan Duyser provides direct, owner-led support across digital strategy, messaging, positioning, user experience, website design and development, local SEO foundations, conversion, and ongoing digital improvement.

The practice is based in Wisconsin and works with clients locally and remotely.

## Primary page

- [Dan Duyser Digital]({SITE_URL}/): Overview of services, approach, professional background, and contact information.

## Services

- Website Clarity & Strategy: Audits, discovery, positioning, customer journeys, messaging review, and prioritized recommendations.
- Website Design & Build: Website strategy, structure, messaging direction, UX, visual design, responsive development, SEO foundations, conversion foundations, and launch support.
- Ongoing Website Advisory: Focused website, funnel, content, SEO, conversion, technical, and vendor guidance.

## Approach

- Discover: Understand the business, audience, goals, current website, and important gaps.
- Define: Clarify the message, priorities, structure, and direction before committing to a solution.
- Deliver: Build or improve the right solution and help bring it live.

## About Dan Duyser

Dan has more than 15 years of experience across digital strategy, product, e-commerce, marketing, UX, and digital delivery. Clients work directly with him throughout the engagement.

## Policies

- [Privacy]({SITE_URL}/privacy/): Information about contact-form data, Netlify Web Analytics, hosting, retention, and privacy choices.
"""


def build():
    # public/ is the only thing Netlify should ever publish. Rebuilt fresh
    # every run so it never accumulates stale files from a previous build.
    if os.path.isdir(PUBLIC_DIR):
        shutil.rmtree(PUBLIC_DIR)
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    for page in PAGES:
        html = head(page) + header(page) + page["body"] + footer(page)
        dest = os.path.join(PUBLIC_DIR, page["file"])
        os.makedirs(os.path.dirname(dest) or PUBLIC_DIR, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", page["file"])

    # sitemap
    urls = "".join(
        f"  <url><loc>{SITE_URL}{p['path']}</loc></url>\n"
        for p in PAGES
        if not p.get("noindex")
    )
    with open(os.path.join(PUBLIC_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{urls}</urlset>\n"
        )
    print("wrote sitemap.xml")

    with open(os.path.join(PUBLIC_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("wrote robots.txt")

    # Let crawlers see the explicit noindex directive if they reach a preview.
    # This header is absent from production builds.
    if NON_PRODUCTION:
        with open(os.path.join(PUBLIC_DIR, "_headers"), "w", encoding="utf-8") as f:
            f.write("/*\n  X-Robots-Tag: noindex, nofollow\n")
        print("wrote non-production noindex headers")

    # /about/, /contact/, /services/, and /approach/ were all real, indexed
    # pages at one point; permanent redirects (not 404s) are required so old
    # links and search results land on the matching homepage section
    # instead of a dead end. The trailing "!" forces the redirect even if a
    # same-path static file exists. Netlify reads _redirects from the
    # publish directory, so this has to land in public/, not the repo root.
    with open(os.path.join(PUBLIC_DIR, "_redirects"), "w", encoding="utf-8") as f:
        f.write(
            "/about      /#about     301!\n"
            "/about/     /#about     301!\n"
            "/contact    /#contact   301!\n"
            "/contact/   /#contact   301!\n"
            "/services   /#services  301!\n"
            "/services/  /#services  301!\n"
            "/approach   /#process   301!\n"
            "/approach/  /#process   301!\n"
        )
    print("wrote _redirects")

    with open(os.path.join(PUBLIC_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(LLMS_TXT)
    print("wrote llms.txt")

    # Final identity kit manifest and browser/mobile icons live at the public root.
    for name in ("site.webmanifest", "favicon.svg", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png"):
        shutil.copyfile(os.path.join(HERE, name), os.path.join(PUBLIC_DIR, name))
        print("copied", name)

    # Static assets are source-controlled, not generated -- copy them into
    # public/ as-is so public/ is a complete, self-contained deploy folder.
    for folder in ("css", "js", "assets"):
        src = os.path.join(HERE, folder)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(PUBLIC_DIR, folder))
            print("copied", folder + "/")

    print(f"\nbuild complete: {PUBLIC_DIR}")
    print("HANDOFF.md, IMAGES.md, README.md, and build.py stay at the repo root,")
    print("outside public/ -- not deployed. Point Netlify's publish directory")
    print('at "public" (see netlify.toml).')


if __name__ == "__main__":
    build()
