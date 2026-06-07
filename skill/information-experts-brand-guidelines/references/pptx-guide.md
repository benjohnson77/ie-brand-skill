# Information Experts — PowerPoint (.pptx) guide

Build decks with `python-pptx` on a 16:9 canvas (13.333" × 7.5"), light-first, with orange/teal
accents. The look should feel like the agency's own marketing: clean, confident,
results-forward. Build from blank layouts (`prs.slide_layouts[6]`) — default placeholders fight
the brand look.

## Use the bundled helpers

`scripts/ie_brand.py` ships the components; don't hand-roll them:

```python
import sys; sys.path.insert(0, "<skill>/scripts")
import ie_brand as ie
from pptx import Presentation
from pptx.util import Inches

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]

s = prs.slides.add_slide(blank)
ie.pptx_bg(s, prs, "charcoal")                       # full-bleed background
logo = ie.logo_png("white", out_dir=".")              # official PNG preferred, else SVG→PNG
s.shapes.add_picture(logo, Inches(0.6), Inches(0.55), width=Inches(2.0))
ie.pptx_eyebrow(s, 0.6, 2.3, "An offering for growing businesses", color="lightbluegray")
ie.pptx_text(s, 0.6, 2.75, 11, 1.4, [("Practical Services. ", "white", True),
                                      ("Measurable Impact.", "orange", True)], size=40)
ie.pptx_rule(s, 0.62, 4.15)                           # the orange accent rule
ie.pptx_footer(s, prs, "Information Experts · informationexperts.com", dark=True)
```

Helpers: `pptx_bg`, `pptx_text` (runs = accent words), `pptx_eyebrow`, `pptx_rule`,
`pptx_card` (light card + accent bar), `pptx_footer`, plus `logo_png`, `heading_font`,
`body_font`. Palette names: charcoal, slate, orange, teal, lightbluegray, lightgray, deepteal,
white.

## Type scale (pt)

eyebrow 11 (tracked caps, Montserrat semibold) · title 32 · section/cover title 40 ·
subtitle 15 (slate) · card heading 14 · body 12 · stat number 54 (orange) · footer 9 (slate).
Headings in Jost (or licensed AvantGarde), body in Montserrat (or Avenir). Max three weights.

## Layout pattern library

Standard grid: 0.6" margins; title block at y≈0.55 (eyebrow), y≈0.95 (title), rule at y≈1.75;
content zone y 2.1–6.8; footer at y 7.05. Cards share exact heights and gaps (0.25").

- **Cover** — charcoal bg; white logo top-left (2.0" wide); eyebrow; 40pt title with one orange
  accent phrase; orange rule; 15pt subtitle in light blue-gray; footer line.
- **Section / statement** — deep-teal or charcoal bg; eyebrow; one big statement (32–40pt white
  with orange accent word). Use to break rhythm every 4–6 slides; otherwise slides are white.
- **Content + cards** — white bg; eyebrow/title/rule; 2–4 `pptx_card`s in a row (or 2×3 grid,
  six max) with alternating orange/teal top bars; 14pt charcoal card headings, 12pt body.
- **Compare (old/new)** — two columns; the favored column gets light-gray fill + orange left
  bar, the other stays plain. Don't color-code "bad" in red — slate is the contrast.
- **Pipeline / timeline** — 4 numbered steps across (numbers 20pt orange "01"–"04"), connected
  by slate arrows, or week/day cards in a row with the final card in deep teal + white text.
- **Stats band** — 3–4 big orange numbers (54pt Jost) with 12pt slate labels beneath; white or
  light-gray band. High impact, very on-brand.
- **Closing / CTA** — charcoal bg; white logo; short title; orange pill button ("Book a
  meeting" / "Schedule a working session"); contact line in light blue-gray.

## Tables & charts

**Tables** — use `ie.pptx_table(slide, x, y, w, h, data, col_widths=[...])`. `data` is a list of
rows; the first is the header (charcoal fill, white Jost). Body rows auto-band white / light-gray
with charcoal Montserrat. Keep columns to ~5 and cells terse; let whitespace carry it.

```python
data = [["Tool","Verdict","Action","Annual $"],
        ["UpdraftPlus","ADD","Deploy across all sites","+$70"],
        ["Cloudflare","UPGRADE","Free → Pro tier","~$240"]]
ie.pptx_table(s, 0.6, 2.1, 12.1, 2.4, data, col_widths=[3.5, 2.2, 4.2, 2.2])
```

**Charts** — never use default matplotlib styling. Call the branded generators in `ie_charts.py`,
which apply the series order (Orange → Teal → Slate → Deep Teal → Light Blue-Gray → Charcoal),
light gridlines, and brand fonts, then add the PNG to the slide:

```python
import ie_charts
ie_charts.bar("rev.png", ["Q1","Q2","Q3","Q4"], [12,18,21,27], title="Revenue ($M)", highlight=3)
s.shapes.add_picture("rev.png", Inches(0.6), Inches(2.2), width=Inches(7.0))
```

Available: `bar` (optional orange `highlight`), `grouped_bar`, `line`, `donut` (center label),
`hbar` (ranked, top bar orange). One chart per slide, few series, generous margins. See the
showcase deck (`assets/templates/ie-visual-showcase.pptx`) for finished examples of all of them.

## Premium backgrounds (high-end feel)

The audience is $10M–$1B growth companies — covers and dividers should feel expensive. Use the
generated dark backgrounds instead of a flat fill on the atmosphere slides:

```python
ie.pptx_bg_image(s, prs, "bg-cover-charcoal.png")     # cover
ie.pptx_bg_image(s, prs, "bg-section-deepteal.png")   # section / statement
ie.pptx_bg_image(s, prs, "bg-mesh-dark.png")          # closing / CTA
```

These need no scrim (white/light-blue-gray text sits cleanly). Content slides stay white — the
contrast is what makes the dark slides read as premium. For client photography, duotone it first
(`scripts/duotone.py`) and add a scrim: `pptx_bg_image(s, prs, "photo.png", scrim=0.45)`. Full
system and rules: `references/imagery.md`.

## Color discipline

White is the default background; charcoal/deep-teal slides are accents only. Orange appears
only as accent words, numbers, rules, bars, and the CTA — never as a slide fill. Chart series
order: Orange → Teal → Slate → Deep Teal → Light Blue-Gray → Charcoal (`ie.mpl_theme()`).

## Visual QA (required)

```bash
python <skill>/scripts/render_check.py deck.pptx
```

Inspect every slide PNG: no text overflowing shapes, no collisions with rules or footers, two-line
titles don't hit the rule below, card text fits, consistent alignment. Fix and re-render until
clean. This step regularly catches real bugs — do not skip it.

Note on fonts: the deck embeds the font *names*; if Jost/Montserrat aren't installed on the
viewer's machine PowerPoint substitutes. Mention this when delivering, or install the fonts
before exporting to PDF.

## Voice

Headlines short and outcome-oriented. One idea per slide. Lead with results; close with the CTA.
