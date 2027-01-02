"""Reusable, dependency-free case study modules for the DDD refresh.

Client studies draw on the original intakes and briefs, approved website
work, and client-supplied evidence. The archive study draws on the public site
and its documented implementation. Search captures are dated observations. Outcomes are design objectives and delivered functionality, not measured
performance. No invented client quotes or metrics.
"""
from html import escape

CASES = "/assets/work/cases/"
WORK = "/assets/work/"

PROJECTS = [
    {
        "slug": "color-by-merin",
        "client": "Color by Merin",
        "logo": (CASES+"merin-client-logo.webp", 299, 57),
        "headline": ("A clearer brand.", "A better path to booking."),
        "summary": "A brand and website redesign that brings Merin’s expertise to life, establishes a distinctive identity, and makes it easier for clients to discover, understand, and book her services.",
        "business": "Personal color analysis in Milwaukee and Chicago, plus virtual sessions.",
        "scope": ["Brand identity", "Website strategy", "Brand storytelling & messaging", "Design and build", "Booking and payment", "SEO foundations"],
        "url": "https://www.colorbymerin.com/",
        "url_label": "Visit colorbymerin.com",
        "thumbnail": WORK + "merin-desktop.webp",
        "thumbnail_alt": "Color by Merin website homepage",
        "social": (CASES+"merin-after.webp", 1464, 712),
        "challenge_heading": "Make a personal service easier to trust, choose and book.",
        "challenge": [
            "Merin wanted her website to better communicate the approachable luxury and educational depth of her service. She wanted people to understand why their colors work, feel confident choosing a session, and carry that knowledge into everyday life.",
            "A general contact form required manual scheduling and payment coordination. The goal was to simplify booking for her clients, protect her time with clear cancellation policies, and make virtual color analysis easier to discover and book.",
        ],
        "comparison": {
            "heading":"From describing a service to showing its value.",
            "before": (CASES+"merin-before.webp", CASES+"merin-before-mobile.webp",1464,712,"Previous Merin Minch homepage, with colorful fabric swatches and a general service heading."),
            "after": (CASES+"merin-after.webp", CASES+"merin-after-mobile.webp",1464,712,"Color by Merin homepage with a client-focused headline, real color draping photography and clear booking and services links."),
            "notes": [
                ("Positioning", "The redesign moved from naming the service to showing what color analysis can do for the client."),
                ("Presentation", "A cohesive identity and real session photography establish the brand and make the experience tangible."),
                ("Usability", "Visitors can now explore services or book directly, with clear pricing and expectations."),
            ],
        },
        "chapters": [
            {
                "title": "Establishing a brand that reflects her expertise.",
                "intro": "The identity needed to reflect the approachable luxury and individual attention at the heart of Merin’s business.",
                "layout": "duo",
                "visuals": [
                    {"kind":"brand", "src":CASES+"merin-brand-evolution.webp", "w":792,"h":122, "alt":"The previous Merin Minch logo alongside the Color by Merin wordmark."},
                    {"src":CASES+"merin-story-clean.webp","w":1280,"h":725,"alt":"Merin’s About page introducing her approach and pharmacy background alongside her portrait.","markers":[(3,4,7),(4,43,66)],"mobile_markers":[(3,5,7),(4,44,66)]},
                ],
                "notes": [
                    ("Build on the name she already used", "Merin already used the name Color by Merin on social media. I recommended making it her primary brand and securing the matching domain. The logomark retained the classic monogram character while giving it a personality fitting her business."),
                    ("A quiet frame for color", "I chose a neutral palette and restrained typography so the client’s colors and Merin’s photography could stand out."),
                    ("A point of view", "The story leads with the belief that color analysis reveals what is already there rather than changing who you are."),
                    ("Expertise in her own words", "Her background and attention to detail give prospective clients a reason to trust her process."),
                ],
            },
            {
                "title": "Making an unfamiliar service feel approachable.",
                "intro": "Many people have never had their colors analyzed. The website meets them where they are.",
                "layout": "stacked",
                "visuals": [
                    {"src":CASES+"merin-experience-clean.webp","w":1280,"h":610,"alt":"Website section showing Merin working with a client and explaining that color analysis is more than a category.","markers":[(1,7.5,12),(2,50.5,10)],"mobile_markers":[(1,7,12),(2,52,9)]},
                    {"src":CASES+"merin-process-clean.webp","w":1280,"h":250,"alt":"Three-step overview: choose your format, discover your colors, put your palette to work.","markers":[(3,4,18)]},
                ],
                "notes": [
                    ("Show the experience", "Real draping photography makes it easier for prospective clients to picture a session."),
                    ("Address an unspoken concern", "The messaging explains what color analysis is—and what it is not. It reflects Merin’s thoughtful, individualized approach across skin tones and her emphasis on teaching clients why their colors work."),
                    ("Make the process clear", "Three straightforward steps connect the session itself to using a personalized palette afterward."),
                ],
            },
            {
                "title": "A simpler way to book and get paid.",
                "intro": "Booking used to begin with a contact form, leaving Merin to coordinate appointments and collect payment manually. I replaced that back-and-forth with service-specific booking and payment paths, supported by a clear cancellation policy that protects her time.",
                "journey": True,
                "visuals": [],
                "notes": [],
            },
        ],
        "seo_intro":"Search strategy informed the site’s structure, messaging and content from the start—not as an afterthought at launch. These search captures show the redesigned brand appearing for both a local service query and a branded search.",
        "seo_evidence":True,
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
        "logo": (CASES+"artislux-client-logo.svg", 1420, 360),
        "headline":("Bringing the artistry of", "lighting design online."),
        "summary":"A photography-led website that reflects the craftsmanship behind ArtisLux’s work, showcases its portfolio, supports discovery through search, and creates a clear path to consultation.",
        "business":"Residential landscape lighting design and installation in Milwaukee, Lake Country and Southeast Wisconsin.",
        "scope":["Website strategy","Brand storytelling & messaging", "Design and build","Portfolio design & presentation","SEO foundations"],
        "url":"https://artislux.us/",
        "url_label":"Visit artislux.us",
        "thumbnail":WORK+"artislux-desktop.webp",
        "thumbnail_alt":"ArtisLux website homepage, with a warmly illuminated home after dark",
        "social":(WORK+"artislux-desktop.webp",1264,790),
        "featured":{"src":CASES+"artislux-hero-photo.webp","w":800,"h":534,"alt":"ArtisLux landscape lighting: a warmly illuminated home framed by mature trees."},
        "challenge_heading":"Turn referral credibility into a stronger path to discovery.",
        "challenge":[
            "ArtisLux had built a referral-driven business and a portfolio of high-quality work. Andrew wanted his website to support homeowners discovering the business through search as well as those referred by others, helping both audiences build trust and begin a conversation.",
            "The opportunity was to position ArtisLux as a design-led partner for homeowners already invested in their homes and landscapes, rather than another lighting installer. The founder’s fine-art background and roughly two decades of residential landscape design experience gave that story real substance.",
        ],
        "comparison":{
            "heading":"From a gallery to a design-led experience.",
            "before":(CASES+"artislux-home-before.webp",None,1363,936,"Previous ArtisLux homepage with a photo, illuminated logo and small navigation."),
            "after":(CASES+"artislux-home-after.webp",None,1363,936,"Redesigned ArtisLux homepage with the same property imagery, an outcome-focused headline, navigation and a conversation CTA."),
            "notes":[
                ("Positioning","The redesign connects the photography to what homeowners value: enjoying their homes and landscapes after sunset."),
                ("Credibility","A more coherent portfolio, founder story and project photography make the quality of the work easier to judge."),
                ("Path to consultation","A persistent header CTA lets visitors begin a conversation from any page, whenever they are ready."),
            ],
        },
        "chapters":[
            {
                "title":"Letting the work speak first.",
                "intro":"I designed the portfolio to make the artistry of the work tangible. A photography-led layout invites exploration, with a consistent invitation to begin a conversation wherever visitors are on the site.",
                "layout":"stacked",
                "visuals":[{"src":CASES+"artislux-work-gallery.webp","w":1363,"h":864,"alt":"ArtisLux Selected Work page with a photography-led gallery of illuminated homes and outdoor spaces, and a persistent Begin a Conversation button in the header.","markers":[(1,94,4.4),(2,2.6,15),(3,50,64)],"mobile_markers":[(1,95,10),(2,35,15),(3,50,64)]}],
                "notes":[
                    ("One clear invitation", "A prominent Begin a Conversation button stays in the header across pages. Prospects can take the next step whenever they are ready, without returning to the homepage."),
                    ("Give the portfolio a purpose", "A dedicated Work page gives referred and search-driven visitors a place to explore completed projects and build confidence in ArtisLux’s expertise."),
                    ("Let photography tell the story", "An image-led gallery presents different properties, settings and lighting styles at a scale that lets the craftsmanship speak for itself."),
                ],
            },
            {
                "title":"Showing the impact of lighting design.",
                "intro":"The actual website uses an interactive before-and-after comparison to show the impact of lighting on the same property. Try it here.",
                "layout":"stacked",
                "visuals":[],
                "slider":True,
                "notes":[
                    ("A meaningful comparison", "The website’s interactive comparison holds the property constant so visitors can see the role of lighting."),
                    ("Make the benefit tangible", "The comparison shows how thoughtfully placed light changes the way homeowners experience the very same space."),
                ],
            },
        ],
        "seo_heading": "Helping the right homeowners find ArtisLux.",
        "seo_intro":"The site was built around the services and locations prospective clients search for, with technical foundations that support discovery through search.",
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
    {
        "slug": "les-didier",
        "client": "Les Didier Archive",
        "logo": (CASES+"les-client-logo.svg",3124,1031),
        "meta_label": "Project",
        "meta_value": "Les Didier Archive · Personal project",
        "noindex": True,  # Unlisted until the Work hub launches.
        "business_label": "Purpose",
        "business": "A public digital archive of the life and work of Wisconsin wildlife artist Les Didier.",
        "headline": ("Preserving a legacy.", "Making it accessible."),
        "summary": "A digital archive that brings a lifetime of artwork together, makes the collection easy to explore, and gives the family a way to preserve the stories behind it.",
        "scope": ["Archive strategy", "Information architecture & taxonomy", "Editorial storytelling", "Design and development", "Content workflow", "SEO foundations"],
        "url": "https://lesdidier.com/",
        "url_label": "Visit lesdidier.com",
        "thumbnail": CASES+"les-home.webp",
        "thumbnail_alt": "Les Didier Archive homepage featuring an eagle painting and the artist’s signature.",
        "social": (CASES+"les-home.webp",1333,926),
        "featured": {"src":CASES+"les-home.webp","w":1333,"h":926,"alt":"The archive homepage opens with a painting of a bald eagle in flight, the artist’s name and signature, and simple navigation.","caption":"Les Didier Archive homepage. Artwork © the heirs of Les Didier."},
        "challenge_heading": "Bring a lifetime of work together without losing its story.",
        "challenge": [
            "Les Didier, my grandfather, spent decades painting the wildlife and landscapes he loved. His paintings, photographs and stories were scattered among family members, making it difficult to see the breadth of his work or pass that knowledge down.",
            "The goal was more than a gallery of images. I wanted the archive to feel like a visit to a small museum: a place to discover the art, understand the artist, connect related works, and keep adding to the record as new information surfaces.",
        ],
        "chapters": [
            {
                "title": "Letting the artwork lead.",
                "intro": "The site opens with a single painting and the artist’s name. There is no sales pitch or competing call to action. A restrained visual identity, built around Les’s own signature, gives the artwork room to speak.",
                "layout": "stacked",
                "visuals": [{"src":CASES+"les-galleries.webp","w":1090,"h":806,"alt":"The Galleries page presents paintings in themed collections, including Garden Birds and Marsh and Water.","caption":"Curated galleries. Artwork © the heirs of Les Didier.","markers":[(1,49,7),(2,50,45)]}],
                "notes": [
                    ("A quiet visual frame", "Neutral surfaces, editorial typography and generous space keep the focus on Les’s art rather than the website itself."),
                    ("Curated, not just displayed", "The galleries tell a visual story through recurring subjects, places and seasons, with artwork selected and arranged to invite exploration."),
                ],
            },
            {
                "title": "Making a growing collection easy to explore.",
                "intro": "Not everyone arrives with the title of a painting in mind. The archive supports both browsing out of curiosity and looking for something specific.",
                "layout": "stacked",
                "visuals": [{"src":CASES+"les-catalog.webp","w":1090,"h":806,"alt":"All works catalog with search, subject filters, setting, season and decade refinements, sort options and artwork thumbnails.","caption":"Searchable catalog with refinements expanded. Artwork © the heirs of Les Didier.","markers":[(1,65,5),(2,4,29),(3,77,27)],"mobile_markers":[(1,65,5),(2,15,25),(3,76,27)]}],
                "notes": [
                    ("Search the way people remember", "Visitors can search by title, subject or place, even when the exact name of a painting is unfamiliar."),
                    ("Explore familiar themes", "A controlled taxonomy supports subject, habitat, season and decade browsing without forcing every visitor down the same path."),
                    ("Keep discovery flexible", "A curated default order balances the collection visually; sorting makes it easy to find recent additions or browse by title or year."),
                ],
            },
            {
                "title": "Connecting each painting to a bigger story.",
                "intro": "An artwork record provides more than an image. It preserves known details, connects the work to the artist’s life, and gives visitors meaningful ways to keep exploring.",
                "layout": "stacked",
                "visuals": [
                    {"src":CASES+"les-biography.webp","w":1090,"h":710,"alt":"The artist biography presents Les’s portrait and tells the story of his life, education, commercial art career and transition to wildlife painting.","caption":"The artist biography connects the collection to the life and career behind it.","markers":[(1,26,8)]},
                    {"src":CASES+"les-metadata.webp","w":972,"h":595,"alt":"The 1995 Wisconsin Duck Stamp artwork record links to the historical stamp story and includes subject, medium, distinction and related discovery links.","caption":"The corresponding catalog record connects the painting to the history and wider collection.","markers":[(2,59,8),(3,63,66)]},
                ],
                "notes": [
                    ("Tell the story behind the work", "The biography traces Les’s career from commercial illustrator to wildlife painter. Editorial stories, including his Wisconsin Duck Stamps, connect the paintings to their wider historical context."),
                    ("Preserve context with care", "Each record has a stable home for its title, known dates, medium and documented distinctions. Uncertain details are qualified rather than invented."),
                    ("Connect related information", "Linked subjects, habitats, editorial stories and curated related works turn individual records into paths through the collection."),
                ],
            },
            {
                "title": "Building an archive that can keep growing.",
                "intro": "A family archive will never be finished. It needed a dependable way to add paintings, memories and corrections without rebuilding the website each time.",
                "layout": "compact",
                "visuals": [{"src":CASES+"les-contribution.webp","w":710,"h":1090,"alt":"Artwork-specific contribution form inviting visitors to share a memory, detail or correction and optionally submit a photo and permission to publish it.","caption":"The public contribution form connects new information to a specific painting.","markers":[(1,91,19),(2,94,91)]}],
                "notes": [
                    ("Make it easy to contribute", "Every artwork record invites people to share a memory, detail or correction. Contributions carry the associated artwork record so the family knows where they belong."),
                    ("Keep the family in control", "Submissions go privately to the family for review, with optional permission to share a story or photo. A structured catalog lets new records and corrections flow into the site consistently."),
                ],
            },
        ],
        "seo_heading": "Making every artwork easier to find.",
        "seo_intro": "The archive is built to be discovered by family, art enthusiasts and people researching Les’s work. Findability starts with clear, permanent homes for the artwork and the stories that connect it.",
        "seo": [
            ("Structure", "Stable artwork URLs, subject collections, descriptive page titles and internal links create meaningful paths for both visitors and search engines."),
            ("Content and context", "Descriptive captions, accessible image descriptions, scientific names where known and biographical context make the collection easier to understand and discover."),
            ("Technical foundations", "Canonical URLs, structured data, a sitemap with artwork images and Google Search Console support search indexing and monitoring."),
            ("Responsible publication", "The site uses display-size image derivatives, clear artwork copyright credits and targeted AI-training crawler exclusions while allowing ordinary search. These measures limit the exposure of archival originals, not the ability to save a displayed image."),
        ],
        "outcome": {
            "heading": "A living record of a family’s legacy.",
            "lead": "A public, evolving archive with room to grow as new artwork and stories surface.",
            "metrics": [("125", "Cataloged works"), ("7", "Curated galleries")],
            "metric_date": "As of January 2027",
        },
        "rights_url": "https://lesdidier.com/rights/",
        "related": "artislux",
    },
]


def img(src,w,h,alt,lazy=True,cls=""):
    return f'<img class="{escape(cls)}" src="{escape(src)}" width="{w}" height="{h}" alt="{escape(alt)}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"')+'>'


def picture(src,w,h,alt,mobile=None,lazy=True,mobile_size=None):
    image=img(src,w,h,alt,lazy)
    if mobile:
        size = f' width="{mobile_size[0]}" height="{mobile_size[1]}"' if mobile_size else ""
        return f'<picture><source media="(max-width: 640px)" srcset="{escape(mobile)}"{size}>{image}</picture>'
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
    mobile_class=" case-feature--mobile-comparison" if c["after"][1] else ""
    for state in ("before","after"):
        src,mobile,w,h,alt=c[state]
        caption="Previous website" if state=="before" else "Redesigned website"
        panels+=f'<figure id="comparison-{state}" class="case-comparison-panel" data-comparison-panel="{state}">{picture(src,w,h,alt,mobile,lazy=(state=="before"))}<figcaption class="case-comparison-caption">{caption}</figcaption></figure>'
    return f'''<section class="band band--mist case-feature{mobile_class}">
      <div class="wrap" data-comparison>
        <div class="case-comparison-heading">
          <div><h2>{escape(c["heading"])}</h2><p>Switch between the original homepage and the redesign.</p></div>
          <button class="case-switch" type="button" role="switch" aria-checked="true"
            aria-label="Show redesigned website" aria-controls="comparison-before comparison-after" data-comparison-toggle hidden>
            <span class="case-switch-pill" aria-hidden="true"><span class="case-switch-before">Before</span><span class="case-switch-track"><span></span></span><span class="case-switch-after">After</span></span>
          </button>
        </div>
        <div class="case-comparison-images" style="--comparison-ratio:{c['after'][2]} / {c['after'][3]}">{panels}</div>
        {notes(c["notes"],"comparison")}
      </div>
    </section>'''


def lighting_slider():
    # Port of ArtisLux's homepage .ba component, with its original image pair.
    return f'''<figure class="case-lighting">
      <div class="case-ba" data-case-ba>
        <div class="case-ba__panel">{img(CASES+"artislux-slider-before.webp",1800,1203,"Elm Grove property before landscape lighting.")}<span class="case-ba__lbl case-ba__lbl--l">Before</span></div>
        <div class="case-ba__panel case-ba__after">{img(CASES+"artislux-slider-after.webp",1800,1203,"The same property after ArtisLux landscape lighting.")}<span class="case-ba__lbl case-ba__lbl--r">After</span></div>
        <div class="case-ba__handle" aria-hidden="true" hidden></div>
        <span class="case-ba__hint" aria-hidden="true" hidden>Drag</span>
        <input class="case-ba__range" type="range" min="0" max="100" value="50" aria-label="Lighting comparison: move the divider" hidden>
      </div>
      <figcaption>Drag the divider to see how lighting changes the same property.</figcaption>
    </figure>'''


def booking_journey():
    def stage(src,w,h,alt,title,copy,cls="",mobile_size=None):
        return f'''<figure class="case-booking-stage {cls}">
            {picture(CASES+src,w,h,alt,CASES+src.replace(".webp","-mobile.webp"),mobile_size=mobile_size)}
            <figcaption><h4>{escape(title)}</h4><p>{escape(copy)}</p></figcaption>
          </figure>'''
    return f'''<div class="case-booking-journey">
      {stage("merin-booking-service.webp",1180,620,"In-person color analysis service details, pricing, and booking button on Color by Merin’s Services page.","Choose the right service","Clear service details, pricing and expectations help clients decide what fits their needs.","case-booking-stage--entry",mobile_size=(605,550))}
      <div class="case-booking-paths">
        {stage("merin-booking-calendar.webp",1445,923,"Calendly scheduling screen for in-person color analysis with available dates and times.","Book an in-person session","Clients choose an available time and pay upfront, reducing scheduling and day-of payment logistics.",mobile_size=(939,760))}
        {stage("merin-booking-virtual.webp",1298,842,"Color by Merin virtual color analysis product page with pricing and Get started action.","Purchase a virtual analysis","Clients can purchase virtual analysis directly online without having to schedule an in-person appointment.",mobile_size=(625,695))}
      </div>
    </div>'''


def search_capture(name,w,h,alt,caption,cls="",mobile=None,mobile_size=None,extra=""):
    return f'<figure class="case-seo-capture {cls}">{picture(CASES+name,w,h,alt,CASES+mobile if mobile else None,mobile_size=mobile_size)}{extra}<figcaption>{escape(caption)}</figcaption></figure>' 


def search_local():
    return search_capture("merin-search-local.webp",960,785,"Google search for color analysis Milwaukee, showing Color by Merin in an organic result.","Local service search · color analysis Milwaukee · December 31, 2026",mobile="merin-search-local-mobile.webp",mobile_size=(790,365))


def search_brand():
    profile = img(CASES+"merin-search-profile-mobile.webp",550,325,"Color by Merin Google Business Profile with service-area map.",cls="case-seo-mobile-profile")
    return search_capture("merin-search-brand-profile.webp",1535,500,"Branded Google search for Color by Merin.","Branded search and Google Business Profile · December 31, 2026","case-seo-evidence",mobile="merin-search-brand-mobile.webp",mobile_size=(936,500),extra=profile)


def discovery_preview(p):
    d = p["seo_discovery"]
    # The example is intentionally brand-neutral and illustrative, rather
    # than a recreation of a live Google result or an unverified ranking.
    preview_photo=""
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
        if c.get("journey"):
            chapters+=f'''<section class="case-chapter" aria-labelledby="{sid}">
              <div class="case-chapter-heading"><h3 id="{sid}">{e(c["title"])}</h3><p>{e(c["intro"])}</p></div>
              {booking_journey()}
            </section>'''
            continue
        if c.get("slider"):
            chapters+=f'''<section class="case-chapter" aria-labelledby="{sid}">
              <div class="case-chapter-heading"><h3 id="{sid}">{e(c["title"])}</h3><p>{e(c["intro"])}</p></div>
              {lighting_slider()}
              {notes(c["notes"],sid)}
            </section>'''
            continue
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
        example=f'<p class="case-seo-example">{e(p["seo_example"])}</p>' if i==1 and p.get("seo_example") and not p.get("seo_discovery") else ""
        seo_parts+=f'<li><h3>{e(title)}</h3><p>{e(body)}</p>{example}</li>'
    seo_visual=search_local() if p.get("seo_evidence") else (discovery_preview(p) if p.get("seo_discovery") else (visual(p["seo_visual"]) if p.get("seo_visual") else ""))
    evidence=search_brand() if p.get("seo_evidence") else ""
    seo_heading=e(p["seo_heading"]) if p.get("seo_heading") else "Built to be found,<br>not just admired."
    testimonial=""
    if p.get("quote"):
        testimonial=f'''<section class="testimonial case-testimonial">
          <div class="wrap"><figure><blockquote>“{e(p["quote"])}”</blockquote><figcaption>{img(p["quote_photo"],88,88,"",True)}<div><strong>{e(p["quote_name"])}</strong><span>{e(p["client"])}</span></div></figcaption></figure></div>
        </section>'''
    outcome=""
    if p.get("outcome"):
        o=p["outcome"]
        rights=(f'<p class="case-rights">Artwork © the heirs of Les Didier. <a href="{e(p["rights_url"],quote=True)}">Rights and reproductions</a>.</p>' if p.get("rights_url") else "")
        if o.get("metrics"):
            metrics="".join(f'<div><dt>{e(label)}</dt><dd>{e(value)}</dd></div>' for value,label in o["metrics"])
            outcome_evidence=f'<div class="case-outcome-evidence"><dl class="case-outcome-metrics">{metrics}</dl><p class="case-outcome-date">{e(o["metric_date"])}</p></div>'
        else:
            outcome_evidence=f'<figure><blockquote>“{e(o["quote"])}”</blockquote><figcaption>{e(o["attribution"])}</figcaption></figure>'
        outcome=f'''<section class="band case-outcome"><div class="wrap">
          <div><h2>{e(o["heading"])}</h2><p>{e(o["lead"])}</p>{rights}</div>
          {outcome_evidence}
        </div></section>'''
    # Use each client's canonical public URL, not its preview deployment.
    live_link=(f'<a class="text-link case-live" href="{e(p["url"],quote=True)}">{e(p["url_label"])} <span aria-hidden="true">↗</span></a>' if p.get("url") else "")
    body=f'''<article class="case-study case-study--{e(p["slug"],quote=True)}" aria-labelledby="case-title">
      <section class="case-intro"><div class="wrap">
        <a class="case-back" href="/#work"><span aria-hidden="true">←</span> Selected work</a>
        <div class="case-intro-grid">
          <div>{img(*p["logo"],p["client"],lazy=False,cls="case-client-logo")}<h1 id="case-title">{e(p["headline"][0])}<span>{e(p["headline"][1])}</span></h1><p class="case-summary">{e(p["summary"])}</p>{live_link}</div>
          <dl class="case-meta"><div><dt>{e(p.get("meta_label","Client"))}</dt><dd>{e(p.get("meta_value",p["client"]))}</dd></div><div><dt>{e(p.get("business_label","Business"))}</dt><dd>{e(p["business"])}</dd></div><div><dt>Scope of work</dt><dd><ul>{scope}</ul></dd></div></dl>
        </div>
      </div></section>
      {feature}
      <section class="band case-challenge"><div class="wrap">
        <div><p class="eyebrow">The challenge</p><h2>{e(p["challenge_heading"])}</h2></div>
        <div class="case-challenge-copy">{challenge}</div>
      </div></section>
      <section class="band case-thinking"><div class="wrap"><h2>The thinking behind the design.</h2><p class="case-hotspot-hint" data-case-hint hidden>Explore the numbered markers to see the decisions behind the work.</p>{chapters}</div></section>
      <section class="band case-seo"><div class="wrap">
        <div><p class="eyebrow">SEO and discoverability</p><h2>{seo_heading}</h2><p class="case-seo-intro">{e(p["seo_intro"])}</p>{seo_visual}</div>
        <ul class="case-seo-list">{seo_parts}</ul>
        {evidence}
      </div></section>
      {testimonial}
      {outcome}
      <section class="band band--mist case-related"><div class="wrap"><h2>Related work</h2><div class="case-related-grid">
        <a class="work-image-link" href="/work/{related["slug"]}/" tabindex="-1" aria-hidden="true">{img(related["thumbnail"],1264,790,related["thumbnail_alt"])}</a>
        <div><p class="project-name">{e(related["client"])}</p><h3><span>{e(related["headline"][0])}</span> <span>{e(related["headline"][1])}</span></h3><p>{e(related["summary"])}</p><a class="text-link" href="/work/{related["slug"]}/">Read the case study <span aria-hidden="true">→</span></a></div>
      </div></div></section>
      <section class="band case-contact"><div class="wrap"><div><h2>What should your website help people do?</h2><p>Tell me about your business and what you want your website to accomplish. We’ll figure out the right next step together.</p></div><div class="case-contact-action"><a class="btn" href="/#contact">Let’s talk about your website</a><p>Or email <a href="mailto:dan@danduyserdigital.com">dan@danduyserdigital.com</a></p></div></div></section>
    </article>'''
    social,width,height=p["social"]
    return {"file":f'work/{p["slug"]}/index.html',"path":f'/work/{p["slug"]}/', "title":f'{e(p["client"])} case study — Dan Duyser Digital',"description":e(p["summary"],quote=True),"body":body,"social_image":social,"social_width":width,"social_height":height,"social_alt":e(p["thumbnail_alt"],quote=True),"noindex":p.get("noindex",False)}


def pages():
    return [render(p,PROJECTS) for p in PROJECTS]
