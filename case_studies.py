"""Reusable, dependency-free case study modules for the DDD refresh.

The source for Color by Merin is Dan's supplied testimonial and the approved
Claude study exports. ArtisLux details are grounded in the project's source
pages. Outcomes are design objectives and delivered functionality, not measured
performance. No invented client quotes or metrics.
"""
from html import escape

CASES = "/assets/work/cases/"
WORK = "/assets/work/"

PROJECTS = [
    {
        "slug": "color-by-merin",
        "client": "Color by Merin",
        "headline": ("A clearer brand.", "A better path to booking."),
        "summary": "A brand and website redesign that brings Merin’s expertise to life, establishes a distinctive identity, and makes it easier for clients to discover, understand, and book her services.",
        "business": "Personal color analysis in Milwaukee and Chicago, plus virtual sessions.",
        "scope": ["Brand identity", "Website strategy", "Messaging and content", "Design and build", "Booking and payment", "SEO foundations"],
        "url": "https://www.colorbymerin.com/",
        "url_label": "Visit colorbymerin.com",
        "thumbnail": WORK + "merin-desktop.webp",
        "thumbnail_alt": "Color by Merin website homepage",
        "social": (CASES+"merin-after.webp", 1464, 712),
        "challenge_heading": "Make a personal service easier to understand and book.",
        "challenge": [
            "Color analysis is hands-on and personal. Someone new to it needs to understand the experience, which format fits their needs, and what they will walk away with before they feel ready to book.",
            "Merin already used Color by Merin on social media, while her website used her personal name and merinminch.com. I recommended building on the name her audience already knew, securing colorbymerin.com, and establishing a consistent brand around it.",
        ],
        "comparison": {
            "before": (CASES+"merin-before.webp", CASES+"merin-before-mobile.webp",1464,712,"Previous Merin Minch homepage, with colorful fabric swatches and a general service heading."),
            "after": (CASES+"merin-after.webp", CASES+"merin-after-mobile.webp",1464,712,"Color by Merin homepage with a client-focused headline, real color draping photography and clear booking and services links."),
            "notes": [
                ("Positioning", "Lead with the value of color analysis for the client, rather than simply describing the service."),
                ("Presentation", "A clearer business identity and photography that shows Merin at work."),
                ("Usability", "Book a session or explore the services before committing."),
            ],
        },
        "chapters": [
            {
                "title": "Establishing a brand that reflects her expertise.",
                "intro": "The identity needed to feel like Merin while making her knowledge visible.",
                "layout": "duo",
                "visuals": [
                    {"kind":"brand", "src":CASES+"merin-brand-evolution.webp", "w":792,"h":122, "alt":"The previous Merin Minch logo alongside the Color by Merin wordmark."},
                    {"src": CASES+"merin-story.webp", "mobile":CASES+"merin-story-mobile.webp", "w":1350,"h":632,"alt":"Merin’s About page introducing her approach to personal color analysis alongside her portrait.", "baked":True, "markers":[(3,48.07,23.18),(4,49.07,89.16)], "mobile_markers":[(3,94.78,9.33),(4,95.78,91.53)]},
                ],
                "notes": [
                    ("Build on the name she already used", "Make Color by Merin the primary brand, with a consistent visual identity and matching domain that connect her website to the presence she had established on social media."),
                    ("A quiet frame for color", "A neutral palette and restrained typography allow the client's colors and Merin's photography to stand out."),
                    ("A point of view", "The story leads with the belief that color analysis reveals what is already there rather than changing who you are."),
                    ("Expertise in her own words", "Her background and attention to detail give prospective clients a reason to trust her process."),
                ],
            },
            {
                "title": "Making an unfamiliar service feel approachable.",
                "intro": "Many people have never had their colors analyzed. The website meets them where they are.",
                "layout": "stacked",
                "visuals": [
                    {"src":CASES+"merin-experience.webp","mobile":CASES+"merin-experience-mobile.webp","w":1600,"h":894,"alt":"Website section showing Merin working with a client and explaining that color analysis is more than a category.","baked":True,"markers":[(1,95.91,16.11),(2,4.09,8.17)],"mobile_markers":[(1,90.67,78.93),(2,9.28,11.66)]},
                    {"src":CASES+"merin-three-steps.webp","mobile":CASES+"merin-three-steps-mobile.webp","w":1600,"h":289,"alt":"Three-step overview: choose your format, discover your colors, put your palette to work.","baked":True,"markers":[(3,3.12,22.84)],"mobile_markers":[(3,9.28,7.83)]},
                ],
                "notes": [
                    ("Address an unspoken concern", "Explaining what color analysis is—and what it is not—helps people understand the value before booking."),
                    ("Show the experience", "Real draping photography makes it easier for a prospective client to picture the session."),
                    ("Make the process clear", "Three straightforward steps connect the session itself to using a personalized palette afterward."),
                ],
            },
            {
                "title": "A simpler way to book and get paid.",
                "intro": "Booking used to begin with a contact form, leaving Merin to follow up, coordinate a time, and typically collect payment during or after the session. The new experience helps clients choose, schedule and pay upfront—reducing day-of logistics and protecting Merin’s time with a clear cancellation policy.",
                "layout": "side",
                "visuals": [
                    {"src":CASES+"merin-services.webp","mobile":CASES+"merin-services-mobile.webp","w":1232,"h":560,"alt":"Color by Merin service cards with visible pricing, inclusions and service details.","markers":[(1,68,19),(2,9,46),(3,14,88)],"mobile_markers":[(1,66,23),(2,12,52),(3,19,88)]}
                ],
                "workflow": True,
                "notes": [
                    ("Formats match real situations", "Virtual, in-person, two-person and group options help visitors identify the right fit."),
                    ("Price is visible", "Visitors can make an informed decision before reaching out."),
                    ("Easy to compare, then act", "Consistent service details lead to online booking and upfront payment, or a tailored inquiry where needed."),
                    ("Protect time and reduce admin", "Upfront payment and a clear cancellation policy reduce the need to chase payments, manage day-of logistics and absorb the risk of late cancellations."),
                ],
            },
        ],
        "seo_intro":"Search strategy informed the site's structure, messaging and content from the start—not as an afterthought at launch.",
        "seo_discovery": {
            "query":"personal color analysis Milwaukee",
            "domain":"colorbymerin.com",
            "name":"Color by Merin",
            "description":"Personal color analysis in Milwaukee and Chicago, with virtual sessions available. Explore the services and find the experience that fits you.",
            "category":"Personal color analysis",
            "area":"Milwaukee + Chicago · Virtual sessions available",
            "profile":True,
        },
        "seo": [
            ("Structure", "Dedicated services, pricing and FAQ content make it easier for people to find the information they need."),
            ("Messaging", "Service-focused page titles connect color analysis with local markets such as Milwaukee and Chicago."),
            ("Content", "Questions about color seasons, undertones, virtual sessions and gifting help prospective clients understand the service."),
            ("Technical foundations", "The domain migration plan included mapping legacy URLs, validating the sitemap and canonical URLs, and checking for outdated branding in search and social previews. These launch checks protect discoverability during a transition."),
            ("Local discovery", "Set up a Google Business Profile to help customers find the business locally, and Google Search Console to monitor indexing and search visibility."),
        ],
        "seo_example": "Color Analysis in Milwaukee & Chicago | Color by Merin",
        "quote": "Thank you, Dan, for making my brand-new website not only easier for my clients to navigate, but also more client-focused, aesthetically pleasing, and functional!",
        "quote_name": "Merin Minch",
        "quote_photo": "/assets/merin-headshot.webp",
        "related": "artislux",
    },
    {
        "slug":"artislux",
        "client":"ArtisLux",
        "headline":("Bringing the artistry of", "lighting design online."),
        "summary":"A photography-led website that reflects the craftsmanship behind ArtisLux’s work, showcases its portfolio, supports discovery through search, and creates a clear path to consultation.",
        "business":"Residential landscape lighting design and installation in Milwaukee, Lake Country and Southeast Wisconsin.",
        "scope":["Website strategy","Messaging and content", "Design and build","Portfolio organization","SEO foundations"],
        "url":"https://www.artislux.us/",
        "url_label":"Visit artislux.us",
        "thumbnail":WORK+"artislux-desktop.webp",
        "thumbnail_alt":"ArtisLux website homepage, with a warmly illuminated home after dark",
        "social":(WORK+"artislux-desktop.webp",1264,790),
        "featured":{"src":CASES+"artislux-hero-photo.webp","w":800,"h":534,"alt":"ArtisLux landscape lighting: a warmly illuminated home framed by mature trees."},
        "challenge_heading":"Show the difference thoughtful lighting makes.",
        "challenge":[
            "Landscape lighting is a visual, highly personal service. Homeowners need to see the difference it makes to a familiar property and understand the care behind the work.",
            "The Wix-to-Netlify rebuild was an opportunity to make the photography and ArtisLux’s design-led approach central to the experience, organize the portfolio and create a clear route to a conversation.",
        ],
        "chapters":[
            {
                "title":"Letting the work speak first.",
                "intro":"Rather than describing lighting as a list of products, the homepage shows what it can do for a home.",
                "layout":"stacked",
                "visuals":[{"src":WORK+"artislux-desktop.webp","w":1264,"h":790,"alt":"ArtisLux homepage, with full-width night photography, a portfolio link, FAQ link and Begin a Conversation button.","markers":[(1,55,39),(2,14,92),(3,76,5)]}],
                "notes":[
                    ("Photography leads", "The finished work makes the case for design-led lighting immediately."),
                    ("One clear invitation", "The homepage and navigation offer the same primary action: Begin a Conversation."),
                    ("Give visitors room to explore", "Dedicated Work and FAQ pages accommodate people who want to see more or get answers before making an inquiry."),
                ],
            },
            {
                "title":"Making the value of design visible.",
                "intro":"A before-and-after lighting comparison helps homeowners understand the difference the service can make to the same property.",
                "layout":"duo-equal",
                "visuals":[
                    {"src":CASES+"artislux-unlit.webp","w":1100,"h":735,"alt":"A property in Elm Grove at night before landscape lighting design.","caption":"Before lighting design","markers":[(1,12,12)]},
                    {"src":CASES+"artislux-lit.webp","w":1100,"h":735,"alt":"The same property with ArtisLux lighting emphasizing its trees and architecture.","caption":"After lighting design","markers":[(2,88,12)]},
                ],
                "notes":[
                    ("A meaningful comparison", "The website’s interactive comparison holds the property constant so visitors can see the role of lighting."),
                    ("Build confidence through real projects", "A dedicated portfolio invites prospective clients to explore finished work and imagine what thoughtful lighting could do for their own home."),
                ],
            },
        ],
        "seo_intro":"The site was built around the services and locations prospective clients search for, with technical foundations to support discoverability when the site is indexed.",
        "seo_discovery":{
            "query":"landscape lighting design Milwaukee",
            "domain":"artislux.us",
            "name":"ArtisLux",
            "description":"Thoughtful landscape lighting design and installation for homes in Milwaukee, Lake Country and Southeast Wisconsin. Explore the work and begin a conversation.",
        },
        "seo": [
            ("Structure", "Separate services, portfolio and FAQ pages each address a different part of the homeowner’s research."),
            ("Messaging", "Page titles and descriptions name landscape lighting and relevant service areas, including Milwaukee and Lake Country."),
            ("Content", "Specific questions about cost, design, installation, controls and Wisconsin winters help visitors research before they inquire."),
            ("Technical foundations", "Canonical URLs, a sitemap, structured business information, descriptive image alt text and responsive imagery support search and the browsing experience."),
        ],
        "seo_example":"Landscape Lighting Services | Milwaukee & Lake Country | ArtisLux",
        "related":"color-by-merin",
    },
]


def img(src,w,h,alt,lazy=True,cls=""):
    return f'<img class="{escape(cls)}" src="{escape(src)}" width="{w}" height="{h}" alt="{escape(alt)}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"')+'>'


def picture(src,w,h,alt,mobile=None,lazy=True):
    image=img(src,w,h,alt,lazy)
    if mobile:
        return f'<picture><source media="(max-width: 640px)" srcset="{escape(mobile)}">{image}</picture>'
    return image


def notes(items,section_id,numbered=False):
    if not numbered:
        return '<dl class="case-comparison-notes">'+''.join(
            f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>'
            for title,body in items
        )+'</dl>'
    return f'<ol class="case-notes" style="--notes-count:{len(items)}">'+''.join(
        f'<li id="{section_id}-note-{n}" data-annotation="{section_id}-{n}"><span class="case-number" aria-hidden="true">{n}</span><div><strong>{escape(title)}</strong><p>{escape(body)}</p></div></li>'
        for n,(title,body) in enumerate(items,1)
    )+'</ol>'


def marker(n, section_id, items, position="", baked=False):
    title=escape(items[n-1][0], quote=True)
    classes="case-hotspot"+(" case-hotspot--positioned" if position else "")+(" case-hotspot--baked" if baked else "")
    fallback="" if baked else f'<span class="case-number case-marker-fallback" aria-hidden="true">{n}</span>'
    style=f' style="{position}"' if position else ""
    return f'''<span class="{classes}"{style}>{fallback}<button type="button" class="case-marker-button" data-case-marker="{n}" aria-label="Decision {n}: {title}" aria-expanded="false" aria-controls="{section_id}-popover" hidden><span aria-hidden="true">{n}</span></button></span>'''


def visual(v,section_id="",lazy=True,items=()):
    if v.get("kind") == "brand":
        # Palette names and values are from the final Color by Merin Brand Guide.
        palette = [
            ("Porcelain", "#F6F3EE"), ("Soft Linen", "#DFD8CC"),
            ("Balanced Stone", "#B8B1AA"), ("Cool Mist", "#DDE0E1"),
            ("Deep Mushroom", "#5B534E"), ("Ink", "#181716"),
        ]
        swatches = ''.join(
            f'<li><span style="--swatch:{value}" aria-hidden="true"></span>{escape(name)}</li>'
            for name,value in palette
        )
        return f'''<figure class="case-brand-board">
          <div class="case-brand-row">{marker(1,section_id,items)}{img(v["src"],v["w"],v["h"],v["alt"])}</div>
          <div class="case-brand-row">{marker(2,section_id,items)}<ul class="case-palette" aria-label="Brand color palette">{swatches}</ul></div>
          <figcaption>Typography: Playfair Display, Jost and Libre Bodoni Italic.</figcaption>
        </figure>'''
    # Native buttons cover printed markers at matching positions. With JS
    # disabled, the original markers and expanded text notes remain readable.
    mobile={n:(x,y) for n,x,y in v.get("mobile_markers",[])}
    markers=""
    for n,x,y in v.get("markers",[]):
        mx,my=mobile.get(n,(x,y))
        markers+=marker(n,section_id,items,f'--x:{x}%;--y:{y}%;--mx:{mx}%;--my:{my}%',v.get("baked",False))
    caption=f'<figcaption>{escape(v["caption"])}</figcaption>' if v.get("caption") else ""
    return f'<figure class="case-visual"><div class="case-image">{picture(v["src"],v["w"],v["h"],v["alt"],v.get("mobile"),lazy)}{markers}</div>{caption}</figure>'


def comparison(c):
    panels=""
    for state in ("before","after"):
        src,mobile,w,h,alt=c[state]
        caption="Previous website" if state=="before" else "Redesigned website"
        panels+=f'<figure id="comparison-{state}" class="case-comparison-panel" data-comparison-panel="{state}">{picture(src,w,h,alt,mobile,lazy=(state=="before"))}<figcaption class="case-comparison-caption">{caption}</figcaption></figure>'
    return f'''<section class="band band--mist case-feature">
      <div class="wrap" data-comparison>
        <div class="case-comparison-heading"><p class="eyebrow">Before and after</p><h2>What changed.</h2></div>
        <div class="case-comparison-images">{panels}
          <button class="case-switch" type="button" role="switch" aria-checked="true"
            aria-label="Show redesigned website" aria-controls="comparison-before comparison-after" data-comparison-toggle hidden>
            <span class="case-switch-pill" aria-hidden="true"><span class="case-switch-before">Before</span><span class="case-switch-track"><span></span></span><span class="case-switch-after">After</span></span>
          </button>
        </div>
        {notes(c["notes"],"comparison")}
      </div>
    </section>'''


def booking_workflow(sid,items):
    return f'''<div class="case-workflow" aria-label="Booking process before and after">
      <div><p class="case-workflow-label">Before</p><ol><li>Submit a contact form</li><li>Coordinate the appointment manually</li><li>Collect payment during or after the session</li></ol></div>
      <div><p class="case-workflow-label">{marker(4,sid,items)} Now</p><ol><li>Choose a service</li><li>Select a time and pay upfront</li><li>Arrive ready for the session</li></ol><p class="case-workflow-policy">Clear cancellation policy communicated ahead of time.</p></div>
    </div>'''


def discovery_preview(p):
    d = p["seo_discovery"]
    # The example is intentionally brand-neutral and illustrative, rather
    # than a recreation of a live Google result or an unverified ranking.
    preview_photo=img(CASES+"artislux-hero-photo.webp",800,534,"ArtisLux landscape lighting portfolio photograph.",True,"case-result-photo") if p["slug"]=="artislux" else ""
    profile=""
    if d.get("profile"):
        profile=f'''<div class="case-discovery-card case-profile-preview">
          <p class="case-preview-label">Local business profile</p>
          <div class="case-profile-photos">
            {img(p["quote_photo"],88,88,"Merin Minch.",True)}
            <div class="case-profile-session">{img(CASES+"merin-experience.webp",1600,894,"Merin demonstrating color draping during a session.",True)}</div>
          </div>
          <p class="case-business-name">{escape(d["name"])}</p>
          <p class="case-search-description">{escape(d["category"])}</p>
          <p class="case-business-area">{escape(d["area"])}</p>
          <p class="case-business-website"><span>Website</span> {escape(d["domain"])}</p>
        </div>'''
    return f'''<figure class="case-discovery">
      <div class="case-discovery-card case-search-preview">
        <p class="case-preview-label">Search result</p>
        <p class="case-search-query"><span class="case-search-icon" aria-hidden="true"></span>{escape(d["query"])}</p>
        <div class="case-search-identity"><div><p>{escape(d["name"])}</p><p class="case-search-domain">{escape(d["domain"])}</p></div></div>
        <div class="case-result-body{ ' case-result-body--photo' if preview_photo else '' }"><div><p class="case-search-title">{escape(p["seo_example"])}</p><p class="case-search-description">{escape(d["description"])}</p></div>{preview_photo}</div>
      </div>
      {profile}
      <figcaption>Illustrative presentation, not live search results or rankings.</figcaption>
    </figure>'''


def render(project, all_projects):
    p=project
    e=escape
    related=next(x for x in all_projects if x["slug"]==p["related"])
    scope=''.join(f'<li>{e(s)}</li>' for s in p["scope"])
    challenge=''.join(f'<p>{e(t)}</p>' for t in p["challenge"])
    feature=comparison(p["comparison"]) if p.get("comparison") else f'''<section class="band band--mist case-feature"><div class="wrap">{visual(p["featured"],lazy=False)}</div></section>'''
    chapters=""
    for ix,c in enumerate(p["chapters"],1):
        sid=f'{p["slug"]}-decision-{ix}'
        visuals=''.join(visual(v,sid,items=c["notes"]) for v in c["visuals"])
        if c.get("workflow"):
            visuals += booking_workflow(sid,c["notes"])
        chapters+=f'''<section class="case-chapter" aria-labelledby="{sid}" data-case-chapter>
          <div class="case-chapter-heading"><h3 id="{sid}">{e(c["title"])}</h3><p>{e(c["intro"])}</p></div>
          <div class="case-chapter-layout case-layout--{c["layout"]}">
            <div class="case-visuals">{visuals}</div>
            <details class="case-note-disclosure" data-case-notes open><summary>Read all design notes</summary>{notes(c["notes"],sid,True)}</details>
            <aside class="case-note-popover" id="{sid}-popover" data-case-popover tabindex="-1" aria-labelledby="{sid}-popover-title" aria-describedby="{sid}-popover-copy" hidden>
              <div class="case-note-popover-head"><p class="eyebrow" data-case-popover-title id="{sid}-popover-title"></p><button type="button" class="case-note-close" aria-label="Close design note" data-case-close>×</button></div>
              <p id="{sid}-popover-copy" data-case-popover-copy></p>
            </aside>
          </div>
        </section>'''
    seo_parts=""
    for i,(title,body) in enumerate(p["seo"]):
        example=f'<p class="case-seo-example">{e(p["seo_example"])}</p>' if i==1 and not p.get("seo_discovery") else ""
        seo_parts+=f'<li><h3>{e(title)}</h3><p>{e(body)}</p>{example}</li>'
    seo_visual=discovery_preview(p) if p.get("seo_discovery") else (visual(p["seo_visual"]) if p.get("seo_visual") else "")
    testimonial=""
    if p.get("quote"):
        testimonial=f'''<section class="testimonial case-testimonial">
          <div class="wrap"><figure><blockquote>“{e(p["quote"])}”</blockquote><figcaption>{img(p["quote_photo"],88,88,"",True)}<div><strong>{e(p["quote_name"])}</strong><span>{e(p["client"])}</span></div></figcaption></figure></div>
        </section>'''
    # ArtisLux's repository is still configured for noindex preview; its
    # public URL can be confirmed at review. Omit external link until verified.
    live_link=(f'<a class="text-link case-live" href="{e(p["url"],quote=True)}">{e(p["url_label"])} <span aria-hidden="true">↗</span></a>' if p["slug"]=="color-by-merin" else "")
    body=f'''<article class="case-study" aria-labelledby="case-title">
      <section class="case-intro"><div class="wrap">
        <a class="text-link case-back" href="/#work"><span aria-hidden="true">←</span> Selected work</a>
        <div class="case-intro-grid">
          <div><p class="eyebrow">{e(p["client"])} · Case study</p><h1 id="case-title">{e(p["headline"][0])}<span>{e(p["headline"][1])}</span></h1><p class="case-summary">{e(p["summary"])}</p>{live_link}</div>
          <dl class="case-meta"><div><dt>Client</dt><dd>{e(p["client"])}</dd></div><div><dt>Business</dt><dd>{e(p["business"])}</dd></div><div><dt>Scope of work</dt><dd><ul>{scope}</ul></dd></div></dl>
        </div>
      </div></section>
      {feature}
      <section class="band case-challenge"><div class="wrap">
        <div><p class="eyebrow">The challenge</p><h2>{e(p["challenge_heading"])}</h2></div>
        <div class="case-challenge-copy">{challenge}</div>
      </div></section>
      <section class="band case-thinking"><div class="wrap"><h2>The thinking behind the design.</h2><p class="case-hotspot-hint" data-case-hint hidden>Explore the numbered markers to see the decisions behind the work.</p>{chapters}</div></section>
      <section class="band case-seo"><div class="wrap">
        <div><p class="eyebrow">SEO and discoverability</p><h2>Built to be found,<br>not just admired.</h2><p class="case-seo-intro">{e(p["seo_intro"])}</p>{seo_visual}</div>
        <ul class="case-seo-list">{seo_parts}</ul>
      </div></section>
      {testimonial}
      <section class="band band--mist case-related"><div class="wrap"><h2>Related work</h2><div class="case-related-grid">
        <a class="work-image-link" href="/work/{related["slug"]}/" tabindex="-1" aria-hidden="true">{img(related["thumbnail"],1264,790,related["thumbnail_alt"])}</a>
        <div><p class="project-name">{e(related["client"])}</p><h3>{e(" ".join(related["headline"]))}</h3><p>{e(related["summary"])}</p><a class="text-link" href="/work/{related["slug"]}/">Read the case study <span aria-hidden="true">→</span></a></div>
      </div></div></section>
      <section class="band case-contact"><div class="wrap"><div><h2>What should your website help people do?</h2><p>Tell me about your business and what you want your website to accomplish. We’ll figure out the right next step together.</p></div><div class="case-contact-action"><a class="btn" href="/#contact">Let’s talk about your website</a><p>Or email <a href="mailto:dan@danduyserdigital.com">dan@danduyserdigital.com</a></p></div></div></section>
    </article>'''
    social,width,height=p["social"]
    return {"file":f'work/{p["slug"]}/index.html',"path":f'/work/{p["slug"]}/', "title":f'{e(p["client"])} case study — Dan Duyser Digital',"description":e(p["summary"],quote=True),"body":body,"social_image":social,"social_width":width,"social_height":height,"social_alt":e(p["thumbnail_alt"],quote=True)}


def pages():
    return [render(p,PROJECTS) for p in PROJECTS]
