# Dan Duyser Digital — handoff for the Define pass

Everything the next conversation needs. Upload this plus the site zip and the
brand guide package, and nothing else.

---

## Suggested opening message

> I'm building my own site — Dan Duyser Digital, a one-person digital strategy
> and web design practice. I have a finished brand identity system and a working
> five-page site, but it reads as disjointed. Before building anything further I
> want to do a Define pass: agree a layout system in writing, then apply it.
>
> Attached: this brief, the current site, and the brand guide package.
>
> Start with the three open questions in the brief. Don't build anything until
> we've agreed the spec.

---

## Where things stand

**Brand identity: finished.** Full handoff package — cube logomark (three faces
= Discover, Define, Deliver, gold on Define), Newsreader + Inter, tokens in
`brand-tokens.css`, approved copy blocks, voice rules. Treat it as settled.

**Site: built and working, but visually incoherent.**
Five pages — Home, Services, Approach, About, Contact — plus thanks, privacy,
404. Static HTML/CSS/JS, no framework, no dependencies. `build.py` generates
every page so the nav, head and footer live in one place; edit content there,
run `python3 build.py`.

Verified: valid markup, one `h1` per page, no heading skips, all links and
assets resolve, unique metadata, canonicals, OG/Twitter cards, JSON-LD,
sitemap, robots, no horizontal overflow at 320–1728px, WCAG AA on all text,
3:1 on control borders, keyboard focus, reduced-motion, works without JS.

**Images: done.** Graded to one recipe so they read as a set. Headshot wired in.
Available and unused: `notebook-flatlay`, `desk-room`, `hero-cubes-soft`,
`paper-texture-tile`, `approach-sequence-soft`.

---

## Decisions already made — don't relitigate

- **No case studies at launch.** Deliberate, so nothing waits on a client's
  approval cycle. `/work` is reserved in the routes, unbuilt. The nav takes a
  fourth item without rebalancing.
- **Proof comes from method, not track record** — the Approach page, the
  wireframe notebook photo, and the audit offer.
- **Static HTML, no framework.** Right call for five pages and one form.
- **Shell is 1120px, wide tier 1360px, prose pinned to a character measure.**
  The handoff's single 900px column was a reading measure applied as a page
  width; that's what made everything read like an article.
- **Three tokens added on top of the handoff** — `--ddd-control-line`,
  `--ddd-control-line-hover`, `--ddd-mint`. Documented at the top of
  `site.css`. The originals failed WCAG in contexts the guide didn't cover.

---

## The actual problem

The site was built additively — sections appended over nine rounds, each
inventing its own spatial arrangement. There is no shared layout vocabulary, no
consistent vertical rhythm, and three different image treatments. That is what
"disjointed" means concretely. It is not a copy problem and not a colour
problem.

**Root cause: the process ran backwards.** Deliver came first. Five pages were
built before anyone agreed what the site should look like. The brand guide
defined the identity and said nothing about the site, and that gap was treated
as permission to start coding.

---

## Three questions to answer first (Discover)

These change everything downstream and only Dan can answer them.

1. **Where do leads actually come from today?**
   Mostly referral → the site's job is confirmation for someone already sold.
   Short, calm, credible. Hoping for cold search → a different site: more proof
   surface, more persuasion, more SEO. The current build hedges between both.

2. **Is the audit offer really the only conversion path?**
   The handoff asserted it and it was never questioned. Strong offer, but it
   commits to free work on every inquiry and it is the only door on the site.

3. **Who is the one visitor to design for?**
   Not the audience list — one person. Layout questions get easy once there's
   someone specific to answer them for.

---

## Four decisions to make (Define)

Proposed defaults. Agree, amend, or reject — but write them down before
anything gets built.

**1. Section vocabulary — four types, no exceptions**

| Type | Use |
|---|---|
| Split | Text beside an image |
| Statement | One idea, large, alone on screen |
| List | Hairline-separated items |
| Full-bleed | Image or dark band, no body copy |

Every section on every page is one of these four. This alone fixes most of the
incoherence.

**2. One vertical rhythm.** A single spacing scale. Statement sections get
double padding as the only permitted variation.

**3. One image treatment.** Same crop ratio, same radius, same border, same
side in a Split. Currently there are 4:3 covers, natural-ratio figures, and a
full-bleed band all behaving differently.

**4. One display size.** The hero and the Statement headline are two competing
"big" sizes. Pick one.

---

## Constraints to carry over

- Gold carries no text, buttons, badges, or links. It marks the Define facet.
  Gold text on light uses `--ddd-gold-ink`; `--ddd-gold` at 2.57:1 fails.
- Two page background colours: paper, and green-deep for the closing CTA and
  footer.
- One primary button per view.
- "Digital presence" never stands alone — its plain definition appears within a
  sentence or two of first use on any page.
- Never itemise deliverables in pricing.
- Out of scope: PPC, social media management, campaign execution, template work.
- Italic Newsreader in green is for hero and pull-quote emphasis only.

---

## Working agreements

- **Spec before build.** Write the layout system down and agree it before any
  code. Running the process in reverse is what caused the rebuild cycles.
- **Flag expensive operations first.** Rendering loops, batch image work, full
  rebuilds — say what it will cost and let Dan decide.
- **Real browser screenshots beat automated rendering.** The sandbox renderer
  is a 2012 engine with no CSS Grid, no `inset`, no logical properties. It
  produced several false alarms and missed a headline-wrapping bug that one
  screenshot caught immediately. Ask for screenshots.
- **Structural QA is worth it; rendering loops are not.** Contrast, markup,
  links, and metadata checks caught real ship-blockers, including a nav CTA
  rendering at 1.2:1. Chasing pixel artifacts in an obsolete engine did not.

---

## Still outstanding before launch

1. Real domain, email, LinkedIn URL, and `SERVICE_AREA` in `build.py`
2. Formspree endpoint — then submit the form once to confirm it redirects
3. The About background paragraph (currently a marked holding paragraph)
4. Higher-resolution headshot if one exists — current file is 512×512
5. Pricing: publish an engagement floor or not
6. Testimonial asks — two sentences each, no approval cycle, not blocking
7. Analytics decision — privacy page currently states there are none
