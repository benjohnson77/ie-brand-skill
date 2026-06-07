# Information Experts — PDF guide

Produce branded PDFs by writing styled HTML and converting it. The most reliable path is HTML →
PDF via a headless renderer. Order of preference:

1. **WeasyPrint** (`pip install weasyprint`) — best CSS support, honors `@page`, fonts, gradients.
2. **Playwright/Chromium** `page.pdf()` — if WeasyPrint isn't available.
3. **wkhtmltopdf** — last resort.

Avoid `fpdf`/`reportlab` for branded layouts — getting fonts and accent styling right in raw
drawing code is slow and brittle. HTML+CSS captures the brand far more cleanly.

## Use the bundled theme

The complete brand stylesheet lives at `assets/ie-theme.css` — inline its contents in your
`<style>` block (WeasyPrint handles local `<link>` too). It ships the full component library:

- `.cover` / `.cover-band` — full-bleed charcoal or deep-teal cover pages
- `.eyebrow` — tracked all-caps kicker; `.rule` — the orange accent rule; `.accent` — orange
  word inside a charcoal `h1`
- `.card` + `.grid-2`/`.grid-3` — accent-barred cards in grids
- `.callout` (orange or `.teal`) — highlighted notes
- `.stat`/`.stat-label`/`.stat-band` — big orange numbers with slate labels
- styled `table`, `blockquote`, `.footer`, `.cta` button

Standard page: eyebrow → `h1` with one `.accent` word → `.rule` → content. Cover uses the white
logo (`assets/logo/ie-wordmark-white.svg`, or official PNG if present); interior headers use the
color logo.

For quick reference, the core values (already in the theme):

```css
:root{
  --charcoal:#282828; --slate:#6A737C; --orange:#F67B20; --teal:#0092B7;
  --lbluegray:#ABB8BF; --lightgray:#EDEDED; --deepteal:#1B5E72; --white:#FFFFFF;
}
/* Fonts: licensed AvantGarde/Avenir if installed, else Jost/Montserrat (Google Fonts). */
body{ font-family:'Montserrat',Arial,sans-serif; color:var(--charcoal); font-size:11pt; }
h1,h2,h3{ font-family:'Jost','Century Gothic',Arial,sans-serif; }
@page{ margin:22mm 18mm; }
```

If the renderer can't reach Google Fonts (offline/sandbox), the `@import` simply no-ops and Arial
takes over — still clean and legible. To embed Jost/Montserrat reliably offline, download the TTFs
once and reference them with `@font-face` pointing at local files.

## Layout recipe

- **Cover:** a charcoal `.cover` band with the white logo (`assets/logo/ie-wordmark-white.svg`),
  the document title (one orange accent word allowed), and a thin orange rule. Light-first
  everywhere else.
- **Logo:** embed the SVG from `assets/logo/` (or the official PNG if present). White variant on the
  charcoal cover; color variant in a light running header.
- **Headings:** Jost, charcoal, with the optional orange accent word + orange `.rule` beneath H1.
- **Tables / callouts / stats:** use the classes above. Keep orange to accents and key numbers.
- **Footer:** `informationexperts.com  ·  (703) 829-0374` in Slate 9pt.

## Visual QA (required)

Render and inspect before delivering:

```bash
python <skill>/scripts/render_check.py output.pdf
```

Look at every page PNG: no overflow or collisions, intended page count, even spacing, breathing
room around the logo and headings. Fix and re-render until clean.

## Voice

Practical, measurable, plain-spoken. Lead with the result. Close with "Book a meeting at
informationexperts.com."
