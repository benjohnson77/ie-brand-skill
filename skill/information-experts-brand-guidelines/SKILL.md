---
name: information-experts-brand-guidelines
description: Information Experts brand guidelines for producing on-brand Word documents (.docx), PDFs, and PowerPoint presentations (.pptx) — plus emails, proposals, and other collateral. Use this skill whenever creating or reviewing any content for Information Experts, including when the user mentions Information Experts, IE brand colors or fonts, company templates, branded documents, decks, or proposals, or asks "what are our colors/fonts" — even if they don't explicitly say "brand." Apply it any time a document, PDF, or slide deck should look like it comes from Information Experts.
license: Proprietary (Information Experts brand assets). The AvantGarde and Avenir fonts are commercially licensed; this skill ships only free fallback fonts.
compatibility: Requires filesystem access. DOCX/PPTX workflows benefit from python-docx / python-pptx. PDF workflows need an HTML-to-PDF or markdown-to-PDF path.
---

# Information Experts Brand Guidelines

This skill is the single source of truth for the Information Experts brand. Whenever you create
content for Information Experts — a Word document, a PDF, or a slide deck — refer to these
guidelines so every deliverable looks consistent and professional.

Brand consistency matters because Information Experts is a full-service marketing and web agency
with 30+ years of reputation. Every document a client or prospect sees is itself a sample of the
agency's work. Consistent color, type, and tone signal the same craft and reliability the agency
sells. Getting it visibly right is part of the product.

The original one-page style guide is bundled at `assets/ie-styleguide.pdf` (and as an image at
`assets/ie-styleguide.png`) for visual reference. This SKILL.md is the authoritative text version —
use the PDF only when you need to see the logo and palette in context.

## Company Overview

- **Company name:** Information Experts (always two words, both capitalized; never "InformationExperts" or "IE" in client-facing prose — "IE" is fine internally).
- **What they are:** A full-service website and marketing agency.
- **Positioning line:** "Practical Services. Measurable Impact."
- **Core capabilities (use this order):** WordPress Websites · Marketing & Outreach · AI & Automations.
- **Website:** informationexperts.com
- **Phone:** (703) 829-0374
- **Based in:** Tysons Corner, VA (also Florence, CO; Providence, RI; serves nationwide).
- **Social:** LinkedIn, Facebook, YouTube, Instagram (all `/InformationExperts` style handles).

**Mission:** Provide full outsourced marketing solutions for small to medium-sized businesses and
non-profits. We deliver results and exceed customer expectations.

**Vision:** Become the premiere full-service marketing agency to the small/medium business market
through our Responsiveness, Flexibility, Authenticity, Trust, and Results.

**Brand values:** Responsiveness · Flexibility · Authenticity · Trust · Results.

## Gotchas

These are the mistakes that most often make a document look off-brand. Check them first.

- **The name is two words.** "Information Experts." The logo styles them with "Information" in
  charcoal and "Experts" in orange, but in body text both words are simply capitalized.
- **Orange is the signature accent, not the dominant color.** #F67B20 is what makes a page feel
  like Information Experts — but it works precisely because it's used in small, deliberate doses
  (a heading word, a rule line, a key stat, a CTA button). Large orange fills look cheap and
  reduce its impact. Lead with neutrals; let orange punctuate.
- **Two blues exist and they are different.** The bright **Teal** (#0092B7) is the secondary
  accent. **Deep Teal** (#1B5E72) is a darker supporting tone for backgrounds and the sub mark.
  Don't substitute one for the other.
- **The brand fonts are licensed.** AvantGarde Bk BT and Avenir are commercial fonts that cannot
  be redistributed, so this skill ships free fallbacks (Jost and Montserrat). See Typography —
  if the client has installed the licensed fonts, prefer them.
- **Don't reconstruct the logo from scratch.** Use the files in `assets/logo/`. If the client has
  added their official `.png` logo, prefer it over the bundled `.svg` recreation.
- **Light-first.** Default to white/light backgrounds with charcoal text. Dark charcoal or
  deep-teal backgrounds are for accent sections (covers, dividers, callout slides), not the norm.

## Color Palette

These six colors are the complete palette, sampled directly from the style guide swatches.

| Color           | Hex     | Role                                                                        |
| --------------- | ------- | --------------------------------------------------------------------------- |
| Charcoal        | #282828 | Primary dark. Headlines, body text, dark accent backgrounds                 |
| Slate Gray      | #6A737C | Secondary text, subheads, captions, neutral fills                           |
| Orange          | #F67B20 | Signature accent. Heading highlights, rules, key stats, CTAs, links         |
| Teal            | #0092B7 | Secondary accent. Links, supporting highlights, chart series, icons         |
| Light Blue-Gray | #ABB8BF | Soft fills, table shading, dividers, secondary chart series                 |
| Light Gray      | #EDEDED | Page section backgrounds, table banding, subtle separators                  |

Two supporting tones, derived for depth (used in the sub mark and dark sections):

| Color      | Hex     | Role                                              |
| ---------- | ------- | ------------------------------------------------- |
| Deep Teal  | #1B5E72 | Dark accent backgrounds, deep chart series        |
| White      | #FFFFFF | Primary background, reverse text                  |

### Color usage

- Build the page on **White** and **Charcoal** (or Slate for softer text). That neutral base is
  what lets the accents read as accents.
- Use **Orange** as the primary accent and **Teal** as the secondary. A common, on-brand pattern:
  charcoal headline with one orange highlighted word, an orange or teal rule beneath it.
- For section backgrounds and table banding, use **Light Gray** (#EDEDED) or **Light Blue-Gray**
  (#ABB8BF) — never a tint of orange.
- For data visualizations, use this series order so charts look like the brand:
  **Orange → Teal → Slate Gray → Deep Teal → Light Blue-Gray → Charcoal.**
- Body text is Charcoal (#282828) on light, White on dark. Links are Teal (#0092B7) or Orange.

## Typography

The brand fonts are **AvantGarde Bk BT Demi** (a geometric display sans, used for headings) and
**Avenir Heavy** (a humanist sans, used for body and supporting text). Both are commercially
licensed, so this skill ships and specifies free fallbacks that match their character closely:

| Brand font (headings/body) | Free fallback (bundled by name) | Universal fallback |
| -------------------------- | ------------------------------- | ------------------ |
| AvantGarde Bk BT Demi      | **Jost** (Google Fonts, OFL)    | Century Gothic, Arial |
| Avenir Heavy               | **Montserrat** (Google Fonts, OFL) | Arial, Helvetica |

**How to choose at build time:**

1. If the official AvantGarde / Avenir fonts are installed on the system (the client licensed
   them), use those — they're the real thing.
2. Otherwise use Jost for headings and Montserrat for body/supporting text. Both are free Google
   Fonts; install with `pip install ...` is not needed — fetch the TTFs from Google Fonts or use
   any locally installed copy. (See each format reference for the practical path.)
3. If neither is available in the tool (e.g., a restrictive email client), fall back to Arial.

**Hierarchy:** Headings are the display font (AvantGarde/Jost), set in Charcoal with the accent
word in Orange where it adds punch. Body is the humanist font (Avenir/Montserrat) in Charcoal.
Keep to two type families and at most three weights per document.

## Tone of Voice

Information Experts sounds like a seasoned, practical partner — not a flashy ad shop.

- **Practical and outcome-focused.** Lead with what moves the needle. The positioning line is
  "Practical Services. Measurable Impact." Favor concrete results (traffic, leads, conversion,
  time saved) over vanity metrics or buzzwords.
- **Confident and experienced.** 30+ years in business, award-winning, repeat clients. State
  capability plainly; don't oversell.
- **Clear and accessible.** Clients are small/mid-size business owners and non-profit leaders, not
  marketers. Explain, don't jargon-dump. Accessibility (WCAG/508) is a genuine point of pride —
  clear communication is part of the brand.
- **Warm and trustworthy.** Use "we" language. The values are Responsiveness, Flexibility,
  Authenticity, Trust, Results — let that come through as a helpful, human voice.

### Calls to action

- Primary: **"Book a meeting"** (the site's CTA).
- Extended: "Visit informationexperts.com or book a meeting to get started."

## Design Standards

The brand colors get you to "on-brand"; these standards get you to "looks professionally
designed." Both matter — the client is a marketing agency, and their documents are samples of
their own craft.

**Bundled tooling — use it, don't reinvent it:**

- `assets/tokens.json` — every color, role, type size, and spacing value as data.
- `assets/fonts/` — the actual Jost + Montserrat TTFs (OFL-licensed). Run
  `python scripts/install_fonts.py` once at the start of a session so decks, PDFs, and charts
  render in the right type even on a machine where the fonts aren't installed.
- `scripts/ie_brand.py` — import this in any python-docx / python-pptx / matplotlib build. It
  provides the palette, font resolution (licensed → free fallback), logo SVG→PNG handling, and
  the standard components: eyebrows, accent rules, cards, **brand-styled native tables**
  (`pptx_table`), callouts, footers, stat blocks, background images, and a matplotlib theme.
  Writing these by hand wastes time and drifts from the standard.
- `scripts/ie_charts.py` — branded chart generators (`bar`, `grouped_bar`, `line`, `donut`,
  `hbar`) that output ready-to-place PNGs in the brand series colors. Use these for any chart or
  graph rather than default matplotlib styling. Pre-rendered examples live in `assets/charts/`.
- `assets/ie-theme.css` — the complete HTML/PDF component library (cover, cards, stat bands,
  callouts, tables, CTA buttons). Link or inline it rather than writing CSS from scratch.
- `assets/backgrounds/` + `scripts/make_backgrounds.py` — a premium, brand-toned background
  library (deep cover/section/closing darks, subtle light texture, sub-mark motif) for a
  high-end feel; `scripts/duotone.py` unifies client photography into the brand palette. See
  `references/imagery.md` for the full system.
- `assets/templates/ie-reference-deck.pptx` + `assets/gallery/*.png` — the canonical reference
  deck and its golden renders (cover, section, cards, stats, closing). **Look at the gallery
  before building a deck** — match its spacing, type scale, color discipline, and use of imagery.
  Regenerate with `python scripts/build_reference_deck.py`.
- `assets/templates/ie-visual-showcase.pptx` + `scripts/build_showcase.py` — a 16-slide showcase
  of *every* visual component (palette, type, logo usage, two table styles, bar/line/donut/hbar
  charts, card grids, stat band, two-column compare, timeline, section divider, callouts/quote).
  The best single reference for "what does a finished IE component look like" and how to call the
  helpers to produce it.
- `scripts/render_check.py` — renders any output to PNGs for inspection.
- `scripts/brand_check.py` — lints a finished .docx/.pptx for off-palette colors and non-brand
  fonts. Run it as an objective gate before delivery (`python scripts/brand_check.py file.pptx`).

**The QA loop is not optional — run both gates before delivering:**

1. `python scripts/brand_check.py <file>` — objective check that every color is on-palette and
   every font is a brand font. Fast, catches a stray hex or a default Calibri instantly.
2. `python scripts/render_check.py <file>` — then actually *look* at every page/slide PNG. Check
   for text overflowing shapes, elements colliding, orphaned lines, and crowding.

Fix and repeat until brand_check is clean and the renders look right. Layout bugs are invisible
in code and obvious in a render — this loop reliably catches real problems (e.g. a long stat
value wrapping out of its band), and shipping one undermines the entire point of a brand skill.

**Composition principles that make the difference:**

- **Whitespace is the design.** Generous margins (≥0.6" on slides), real gaps between cards,
  air around the logo. When in doubt, remove content rather than shrink type.
- **The signature move:** charcoal headline with one orange word or phrase, short orange rule
  beneath. Use it on covers, section heads, and document titles — it's what makes a page
  unmistakably IE.
- **Page furniture is consistent:** a tracked all-caps eyebrow above titles, a slate footer with
  `informationexperts.com · (703) 829-0374` (and slide numbers on decks). Same position every
  page.
- **One idea per slide, max ~6 cards per page, bullets ≤2 lines.** Density is the enemy of the
  "Measurable Impact" voice — if it doesn't fit, split it.
- **Everything aligns to the grid.** Cards share exact heights and gaps; rules sit at consistent
  offsets. Eyeballed spacing reads as sloppy at print size.
- **Charts:** call `ie_brand.mpl_theme()` — brand series order Orange → Teal → Slate → Deep Teal
  → Light Blue-Gray → Charcoal, light gridlines, no top/right spines.
- **Premium imagery (for the growth-company audience):** Information Experts sells to $10M–$1B
  companies, so covers and section dividers should feel high-end. Use the dark brand-toned
  backgrounds in `assets/backgrounds/` on covers/sections/closings (white content slides in
  between); bring any photography in through `duotone.py` so it reads as one editorial system;
  always keep a readable scrim under text. Restraint and depth signal premium — see
  `references/imagery.md`. This is atmosphere, not decoration: never put imagery behind dense
  content, and orange stays an accent even on image slides.

## Format-Specific Guidelines

When producing a specific deliverable, read the matching reference first — it has the concrete
recipe (margins, sizes, code patterns) so you don't have to re-derive it:

- **Word documents (.docx):** read `references/docx-guide.md`
- **PDFs (from markdown/HTML):** read `references/pdf-generation.md`
- **Presentations (.pptx):** read `references/pptx-guide.md`
- **Backgrounds, photography, premium feel (any format):** read `references/imagery.md`

For emails and short collateral, follow the inline rules below.

### Emails

- Body in Montserrat (or Arial if unavailable), Charcoal text.
- Keep it clean and short; let the message lead.
- Links in Teal (#0092B7). One orange accent at most (e.g., the CTA).
- Signature block:

  ```
  First Last
  Title | Information Experts
  (703) 829-0374 | informationexperts.com
  ```

## Quick Reference Card

- **Accent:** Orange #F67B20 (sparingly). **Secondary accent:** Teal #0092B7.
- **Text:** Charcoal #282828. **Soft text:** Slate #6A737C. **Backgrounds:** White / Light Gray #EDEDED.
- **Heading font:** AvantGarde → fallback Jost. **Body font:** Avenir → fallback Montserrat → Arial.
- **Logo:** `assets/logo/` (prefer official `.png` if the client added it). Orange "Experts", charcoal "Information".
- **Voice:** practical, results-first, warm, plain-spoken. CTA: "Book a meeting."
