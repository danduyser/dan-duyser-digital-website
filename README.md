# Dan Duyser Digital — website

A five-page static marketing site built from the brand guide and the website
blueprint. No frameworks, no build dependencies, no npm install. Deploys to
Netlify, Cloudflare Pages, GitHub Pages, or any static host by uploading the
folder.

---

## Before it goes live

Six things. The first four take about twenty minutes.

1. **Set the real values in `build.py`** (top of the file), then run
   `python3 build.py`:
   - `SITE_URL` — currently `https://danduyserdigital.com`
   - `EMAIL` — currently `dan@danduyserdigital.com`
   - `LINKEDIN` — currently a guess at your profile URL
   - `FORM_ACTION` — currently a Formspree placeholder
   - `SERVICE_AREA` — currently "Wisconsin and remote"

2. **Wire up the form.** Create a form at [formspree.io](https://formspree.io)
   (free tier is fine for this volume), paste the endpoint into `FORM_ACTION`,
   rebuild, then **submit the form once yourself** to confirm it arrives and
   redirects to `/contact/thanks/`. On Netlify you can instead add
   `netlify` and `data-netlify="true"` to the `<form>` tag and drop the action.

3. **Add your photograph.** Save it as `assets/dan.jpg`, then in both
   `index.html` and `about/index.html` — or better, in `build.py`, which is
   where those pages come from — replace:
   ```html
   <div class="portrait">Your photograph goes here</div>
   ```
   with:
   ```html
   <img class="portrait" src="/assets/dan.jpg" alt="Dan Duyser" width="440" height="550">
   ```
   Both spots are marked with a `PLACEHOLDER` comment.

4. **Replace the About background paragraph.** In `build.py`, inside
   `ABOUT_BODY`, marked with a `PLACEHOLDER` comment. What's there now is a
   holding paragraph written to be true and unembarrassing, not to be yours.
   This is the one piece of copy on the site that has to come from you.

5. **Check the privacy page.** It currently says the site sets no tracking
   cookies and has no analytics. That's accurate as built. If you add
   analytics, update that section.

6. **Look at it in a real browser** on a real phone. The build was checked at
   320, 390, 768 and 1200px with no horizontal overflow, and the markup,
   links, headings and colour contrast are all verified — but nothing replaces
   opening it yourself.

---

## Deploying

**Cloudflare Pages or Netlify (recommended).** Drag the folder into the
dashboard, or connect a repo. No build command; publish directory is the root.
Both give you HTTPS and a custom domain free.

Set up a redirect so the `404.html` page is served for unknown URLs — Netlify
and Cloudflare Pages both do this automatically for a root-level `404.html`.

**Anywhere else.** Upload the folder. The only requirement is that
directory URLs resolve to `index.html` (nearly every host does this).

---

## How it's built

```
build.py              generates every .html file — edit content HERE
index.html            generated
services/             generated
approach/             generated
about/                generated
contact/              generated
contact/thanks/       generated
privacy/              generated
404.html              generated
sitemap.xml           generated
robots.txt            generated
site.webmanifest      generated
css/brand-tokens.css  from the brand handoff, unmodified
css/site.css          the stylesheet
js/site.js            mobile nav, cube face sync, form validation
assets/               logo files from the brand handoff
```

`build.py` is a single file with no dependencies. It exists so the header,
footer, nav and `<head>` live in one place instead of being copy-pasted into
eight files. Run `python3 build.py` after any content edit.

**Editing a generated `.html` file directly will work until the next build,
then get overwritten.** Edit `build.py`.

### Adding the Work page later

The blueprint deferred case studies. When you have one:

1. Add `("/work/", "Work")` to `NAV` in `build.py`.
2. Add a page dict to `PAGES` with `file: "work/index.html"`.
3. Rebuild.

The nav was built to take a fourth item without rebalancing.

---

## Brand rules the build follows

Worth knowing before anyone edits the CSS, because these are easy to break:

- Every colour comes from `brand-tokens.css`. No hex is hard-coded.
- **Gold carries no text, no buttons, no badges, no links.** It appears as the
  Define facet of the mark, the top rule on the Define card, eyebrow labels
  (via `--ddd-gold-ink`, not `--ddd-gold`), and the small dashes in the
  services lists. Nowhere else.
- Two page background colours: paper, and green-deep for the closing CTA and
  footer. Cards and panels sit on top of paper, they aren't page backgrounds.
- One primary button per view. The audit offer is the only conversion path.
- Italic Newsreader in green is for hero and pull-quote emphasis, never for
  emphasis inside body copy.

### Three tokens added on top of the handoff

Documented at the top of `site.css`. The guide's contrast audit covered text
and buttons; these cases only appear once there are real form controls and a
reversed footer, and the original values failed WCAG:

| Token | Why |
|---|---|
| `--ddd-control-line` | Form field and ghost-button borders. `--ddd-border` is 1.5:1 against paper — fine for a decorative divider, but a control boundary needs 3:1. This is 3.29:1. |
| `--ddd-control-line-hover` | Same, for hover. |
| `--ddd-mint` `#9CC0A7` | Small text on green-deep in the footer. `--ddd-green-soft` is 4.31:1 there, which fails AA for small text. This is 6.75:1. `--ddd-green-soft` stays valid for large text and graphics. |

---

## What was checked

- Markup validity and tag nesting on all 8 pages
- One `<h1>` per page, no heading-level jumps
- Every internal link and asset reference resolves
- Unique `<title>` and meta description per page, canonical on every page
- Open Graph and Twitter card tags, JSON-LD (`ProfessionalService` on the
  homepage, `Person` on About), `sitemap.xml`, `robots.txt`
- `noindex` on `/contact/thanks/` and `404.html`
- No horizontal overflow at 320, 390, 768 and 1200px
- WCAG AA contrast on every text pairing, and 3:1 on control boundaries
- Keyboard focus visible throughout, skip link, `prefers-reduced-motion`
  respected, form errors announced via `role="alert"`
- The site works with JavaScript disabled — the nav falls back to visible
  links, the cube renders static, and the form submits and validates
  server-side

## Known gaps

- The Approach page's scroll-linked cube uses `IntersectionObserver`. It
  degrades to a static mark, which is what people with reduced-motion enabled
  get too.
- Fonts load from Google Fonts. Self-hosting them would cut one third-party
  request and a little latency — worth doing eventually, not before launch.
- No `og:image` designed specifically for sharing; it currently uses the app
  icon. A purpose-made 1200×630 card would look better in link previews.
