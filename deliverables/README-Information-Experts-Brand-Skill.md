# Information Experts — Brand Skill

A packaged Claude **Skill** that makes every document, PDF, and presentation come out in the
Information Experts brand — correct colors, fonts, logo, voice, charts, tables, and a premium look.

## Install (about a minute)

1. In the Claude desktop app, open **Settings → Capabilities** and turn on **Code execution &
   file creation**.
2. Go to **Customize → Skills** (Settings → Capabilities → Skills).
3. Click **Upload skill** and choose **`information-experts-brand-guidelines.skill`**.
   (In Cowork you can instead click **Save skill** on the file card.)
4. Toggle the skill **on**. Claude now applies the brand automatically.

Works in the Claude desktop app, Cowork, and Claude Code.

## Use it

Just describe what you want — no special commands:

- "Make a one-page capabilities overview for Information Experts as a Word doc."
- "Turn these notes into a branded pitch deck with a premium feel and a couple of charts."
- "Build a proposal PDF for a WordPress redesign — cover plus a one-page summary."
- "What are our brand colors and fonts?"

## What's inside

- **Brand system:** full palette, typography, tone of voice, logo rules (`SKILL.md`).
- **Fonts:** Jost + Montserrat bundled (free stand-ins for AvantGarde/Avenir); licensed fonts are
  auto-preferred if installed.
- **Helper library** (`scripts/ie_brand.py`): palette, components, styled tables, backgrounds.
- **Charts** (`scripts/ie_charts.py`): branded bar / line / donut / ranking charts.
- **Premium imagery** (`scripts/make_backgrounds.py`, `duotone.py`): sophisticated backgrounds and
  a duotone pipeline for photography.
- **Templates:** a reference deck and a 16-slide visual showcase of every component.
- **Quality gates:** `brand_check.py` (palette/font lint) and `render_check.py` (visual review).
- **Format guides:** `references/` for Word, PDF, PowerPoint, and imagery.

## Make it even sharper (optional)

Drop the official logo PNGs into `assets/logo/`, and — if licensed — the AvantGarde/Avenir font
files into `assets/fonts/`. The skill detects and prefers them automatically.

## A note on trust

As with any shared skill, review the bundled files before enabling. Everything here is plain
text, standard fonts/images, and Python that builds documents — no network calls, no surprises.

---
Practical Services. Measurable Impact. · informationexperts.com · (703) 829-0374
