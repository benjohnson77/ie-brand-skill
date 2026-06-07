# Information Experts — premium imagery system

Information Experts works with growth companies in the $10M–$1B range. Their collateral has to
look like it belongs in that room. For this audience, "premium" is not more imagery — it's
**depth and restraint**: sophisticated dark backgrounds, generous negative space, brand-toned
light effects, and photography that's been unified so it reads as one editorial system. Busy
stock photos and rainbow gradients read as cheap and undercut the positioning. When in doubt,
use less.

## The background library

Procedurally generated from the brand palette — fully owned, no stock licensing. Regenerate any
time with `python scripts/make_backgrounds.py`. Files live in `assets/backgrounds/`:

| File | Use it for | Feel |
| --- | --- | --- |
| `bg-cover-charcoal.png` | Title / cover slides | Deep charcoal, soft teal glow, faint sub-mark mosaic |
| `bg-section-deepteal.png` | Section dividers, statements | Deep-teal gradient with a quiet vignette |
| `bg-mesh-dark.png` | Closing / CTA, alt covers | Multi-point brand mesh, darker and richer |
| `bg-light.png` | Light content slides that need a lift | Near-white with a barely-there texture |
| `motif-submark.png` | Low-opacity corner accent | Transparent sub-mark mosaic |

Apply with the helper (handles full-bleed sizing and back-insertion):

```python
import ie_brand as ie
ie.pptx_bg_image(s, prs, "bg-cover-charcoal.png")          # generated darks need no scrim
ie.pptx_bg_image(s, prs, "client-photo.png", scrim=0.5)   # photos need a scrim (see below)
```

## Where imagery belongs (and where it doesn't)

- **Yes:** covers, section dividers, the closing/CTA slide, and the occasional full-bleed hero.
  These are the "breath" moments where atmosphere does the work.
- **No:** dense content slides, data/stats, anything with cards or tables. There, the background
  is white — the content is the design. Putting imagery behind busy content kills both.
- Rhythm: a dark image slide every 4–6 slides, white content between. The contrast is what makes
  the dark slides feel expensive.

## Readability is non-negotiable

Text must clear WCAG-ish contrast against whatever is behind it. The generated dark backgrounds
already reserve headroom, so white/light-blue-gray text sits cleanly with no scrim. For any
busier image (especially photography), add a **scrim** — a semi-transparent charcoal overlay
between image and text:

```python
ie.pptx_bg_image(s, prs, "hero.png", scrim=0.5, scrim_color="charcoal")
```

Use `scrim` 0.35–0.55 on photos; keep body text in white or light-blue-gray on dark imagery,
never charcoal. Always run `render_check.py` and confirm every line is legible.

## Bringing in client / stock photography — duotone it

Real photos are welcome, but raw photos in mixed color temperatures look like a scrapbook. Map
each one onto a two-color brand ramp so the whole set looks deliberate and editorial — this is
the single biggest lever for the high-end feel:

```bash
python scripts/duotone.py team.jpg team-brand.png --shadow charcoal --highlight white
python scripts/duotone.py office.jpg office-brand.png --shadow deepteal --highlight lbluegray
```

Recommended ramps:

- `charcoal → white` — neutral premium default (most photos)
- `charcoal → lbluegray` — cool and restrained, great behind cover/section text
- `deepteal → lbluegray` — branded cool tone
- `charcoal → orange` — warm accent; use on at most one hero image per deck, never as a default

After duotoning, place with `pptx_bg_image(..., scrim=0.4)` and keep text light. Source photos
should be high-resolution and license-clear (the client's own photography is ideal); the skill
ships the treatment, not the photos.

## PDFs and Word

The same principles apply. In `assets/ie-theme.css`, a cover can carry a generated background via
`background-image`; keep interior pages light. Duotone images the same way before embedding. Don't
put imagery behind body copy in a document — a thin orange rule and good type carry the brand.

## Quick checklist

- Dark, restrained background on cover / section / closing only; white elsewhere.
- Generated backgrounds need no scrim; photos get a 0.35–0.55 charcoal scrim.
- All photography duotoned to one brand ramp.
- Light text on dark imagery; verify legibility in `render_check.py`.
- Orange stays an accent even here — a CTA, an accent word — never a wash over a photo.
