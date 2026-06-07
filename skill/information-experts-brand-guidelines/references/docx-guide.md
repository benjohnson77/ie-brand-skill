# Information Experts — Word (.docx) guide

Build branded `.docx` files with `python-docx`. The goal is a clean, light document where charcoal
text carries the content and orange/teal punctuate it.

## Use the bundled helpers

Everything fiddly (font names + east-asian quirk, cell shading XML, accent rules, the palette,
logo SVG→PNG) is already solved in `scripts/ie_brand.py`. Start every build with:

```python
import sys; sys.path.insert(0, "<skill>/scripts")
import ie_brand
from docx import Document
from docx.shared import Pt, Inches

doc = Document()
p = doc.add_paragraph(); r = p.add_run("Practical Services. ")
ie_brand.docx_font(r, ie_brand.heading_font(), 26, "charcoal", bold=True)
r2 = p.add_run("Measurable Impact.")
ie_brand.docx_font(r2, ie_brand.heading_font(), 26, "orange", bold=True)
ie_brand.docx_rule(p, "orange")                  # accent rule under the title
logo = ie_brand.logo_png("color", out_dir=".")   # prefers official PNG if present
```

Helpers: `docx_font(run, name, size, color, bold)`, `docx_shade(cell, color)`,
`docx_rule(paragraph, color)`, `logo_png(variant)`, `heading_font()`, `body_font()`,
`rgb(name)`. Palette names: charcoal, slate, orange, teal, lightbluegray, lightgray, deepteal,
white.

## Hierarchy (sizes in pt)

| Element       | Font   | Size | Color    | Notes                                        |
| ------------- | ------ | ---- | -------- | -------------------------------------------- |
| Title (H1)    | Jost   | 26   | Charcoal | Accent word may be Orange                    |
| Heading 2     | Jost   | 18   | Charcoal | Optional Teal or Orange                      |
| Heading 3     | Jost   | 14   | Slate    |                                              |
| Body          | Montserrat | 11 | Charcoal | Line spacing 1.15                            |
| Caption/meta  | Montserrat | 9  | Slate    |                                              |

## On-brand touches

- **Header logo:** place `assets/logo/ie-wordmark-color.png` (or the bundled `.svg` converted to
  PNG) top-left at ~1.6" wide. Keep clear space — don't crowd it.
- **Accent rule under the title:** add a thin Orange horizontal rule (a 1-row, 1-cell table or a
  bottom border) immediately under the H1 to echo the brand's accent style.
- **Tables:** header row Charcoal fill with White Jost-bold text; body rows band White / Light Gray
  (#EDEDED). Key figures can be set in Orange.
- **Callout boxes:** a single-cell table with Light Gray (#EDEDED) fill and a left border in Orange
  or Teal works well for "Note" / "Result" highlights.
- **Footer:** Slate 9pt — `informationexperts.com  ·  (703) 829-0374`.

## Visual QA (required)

Before delivering, render and inspect every page:

```bash
python <skill>/scripts/render_check.py output.docx
```

Look at each PNG. Check: nothing overflows or collides, the document fits its intended page
count, spacing is even, the logo has clear space. Fix and re-render until clean.

## Voice

Practical and results-first. Open with the outcome, support with specifics. CTA at the end:
"Book a meeting at informationexperts.com."
