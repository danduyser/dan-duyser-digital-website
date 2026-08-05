# Images for danduyserdigital.com

Ten visuals, split by how each one should actually be made. The split matters
more than the list: generating the wrong category is what makes a site look
untrustworthy, and a site selling digital credibility can't afford that.

---

## The one rule

**Never generate anything that depicts a website, a screen, a dashboard, a
laptop, code, or an interface.** AI renders these with garbled pseudo-text and
impossible UI. On a web designer's own site, a fake screenshot is the single
fastest way to lose a visitor's trust — and the people most likely to notice
are exactly the ones who'd hire you.

That rules out the entire stock-photo vocabulary of this industry. What's left
is better anyway: abstract, textural, architectural.

---

## Bucket 1 — Build in code, don't generate

These need precision and legible type. They're vector work, not image work.

### 1. The teardown artifact — homepage hero
The most important visual on the site. An abstracted wireframe of a generic
web page — grey blocks, no real text — with three numbered annotations pointing
at three problems. It *is* your offer, rendered: "send me your site, I'll tell
you the first three things I'd fix."

No real client, no permission needed, nothing fabricated. It's the hero image,
the proof, and the call to action in one object. **SVG, ~900×640.**

### 2. Open Graph / social share card
What appears when anyone pastes your link into LinkedIn, Slack, or iMessage.
Right now it falls back to the app icon, which looks unfinished. Horizontal
lockup on paper, one line of copy, generous margins. **1200×630 PNG.**

### 3. Five service marks
Small isometric glyphs, one per service bucket, matching the cube's stroke
weight. AI cannot hold a consistent stroke weight and perspective across five
images — they'll look like five different sets. **SVG, ~64×64 each.**

### 4. The cube face system — already built
On the Approach page. No action needed.

---

## Bucket 2 — Photograph, don't generate

### 5. Your headshot
You're sending this. Natural light, plain background, looking at the camera.
Shot at 4:5, delivered ~880×1100.

### 6. Your actual desk
Overhead or slightly angled, natural daylight, mid-work rather than staged —
notebook, pencil, coffee, laptop closed or out of frame. **Photograph this
yourself.** AI-generated "authentic workspaces" are recognisable within about a
second, and a real photo of your real desk costs you five minutes and is true.
**3:2, ~1400px wide.**

### 7. A sketched sitemap or wireframe on paper — optional, high value
A page from your notebook showing structure being worked out by hand. This is
the most credible image available to you, because it shows the Define phase
actually happening. Shoot it flat in daylight. **3:2.**

---

## Bucket 3 — Generate with ChatGPT

Abstract and textural only. These are backdrops and atmosphere, never subjects.

Practical notes before you start:
- Ask for **no text** explicitly in every prompt — image models add gibberish
  lettering unprompted.
- Generate at the largest size offered, then compress. Run everything through
  [squoosh.app](https://squoosh.app) and export **WebP at ~80% quality**. Target
  under 200KB for hero images, under 80KB for backdrops.
- Don't ask for transparent backgrounds; generate on cream (`#F6F4EC`) so it
  sits flush on the page background.
- OpenAI's terms assign you ownership of what you generate, so commercial use
  on your own site is fine.
- Expect to run each prompt 3–4 times and pick. Add "simpler, emptier, fewer
  elements" on the retry — these models consistently over-fill.

---

### 8. Paper texture — site-wide overlay
Laid over the paper background at 3–5% opacity. Adds warmth without anyone
noticing it's there.

> Create a seamless, extremely subtle paper texture. Warm off-white cream, hex
> #F6F4EC, with faint cold-pressed watercolour paper grain and a barely visible
> woven fibre pattern. Very low contrast — the darkest tone should be no darker
> than #EFEDE4. Evenly lit, no vignette, no shadows, no visible edges or
> borders, no objects, no text, no watermark. Flat high-resolution scan
> aesthetic, as if a sheet of quality stationery were scanned. Square format.

---

### 9. Hero backdrop — isometric field
Sits behind or beside the hero. Must stay faint enough that the headline still
leads.

> An abstract architectural composition of hollow isometric cube frames drawn
> as thin uniform outlines, scattered at varying scales and depths across a warm
> cream background, hex #F6F4EC. Line colour is a deep muted green, hex #3E6350,
> at low opacity, so the whole image reads as a faint technical drawing rather
> than a bold graphic. A few cubes overlap; most float in generous empty space.
> Precise architect's drafting-pencil aesthetic — calm, restrained, deliberate.
> Strong negative space, composition weighted to the right with the left third
> nearly empty. No text, no labels, no dimension lines, no arrows, no gradients,
> no 3D shading, no glow, no drop shadows. 16:9.

---

### 10. Approach page backdrop — scattered resolving into structure
Maps directly onto Discover → Define → Deliver. This is the one generated image
that carries an idea rather than just atmosphere.

> A wide abstract composition showing loose, scattered, irregular line fragments
> on the left gradually resolving into a single precise geometric structure on
> the right. Thin uniform strokes in deep muted green, hex #3E6350, on a warm
> cream background, hex #F6F4EC. The left third is sparse and disordered; the
> middle third is partially organised; the right third is one clean deliberate
> structure. Drafting-pencil aesthetic, low contrast, generous empty space
> throughout. No text, no arrows, no numbers, no human figures, no gradients, no
> shading, no colour beyond those two. 21:9.

---

### 11. Section divider texture — optional
Quiet separation between bands on longer pages.

> An extremely subtle abstract field of thin concentric contour lines, like a
> topographic map drawn with very few lines and large smooth spacing. Deep muted
> green, hex #3E6350, at very low opacity on a warm cream background, hex
> #F6F4EC. Calm, restrained, mostly empty space. No text, no labels, no
> elevation numbers, no gradients, no colour beyond those two. 16:9.

---

## Priority

If you only do three things:

1. **The teardown artifact** — it's the hero, the proof, and the offer at once
2. **Your headshot** — a personal-brand site without a face is a brochure
3. **The OG card** — every link you share currently previews badly

Items 1 and 3 are vector work I can build once you've confirmed the direction.

---

## Where each one goes

| # | Image | Page | Format | Size |
|---|---|---|---|---|
| 1 | Teardown artifact | Home hero | SVG | ~900×640 |
| 2 | OG card | All (meta) | PNG | 1200×630 |
| 3 | Service marks ×5 | Services | SVG | 64×64 |
| 5 | Headshot | Home, About | WebP | 880×1100 |
| 6 | Desk | About | WebP | 1400×930 |
| 7 | Paper sketch | Approach | WebP | 1400×930 |
| 8 | Paper texture | Site-wide | WebP | 1200×1200 |
| 9 | Hero backdrop | Home | WebP | 1920×1080 |
| 10 | Approach backdrop | Approach | WebP | 2100×900 |
| 11 | Divider texture | Optional | WebP | 1920×1080 |

Every raster image needs `width` and `height` attributes to prevent layout
shift, and `loading="lazy"` on anything below the fold. The build already does
this for the portrait slot.
