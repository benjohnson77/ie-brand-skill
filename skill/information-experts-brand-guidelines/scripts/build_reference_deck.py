"""
Builds the canonical Information Experts reference deck — one slide per layout
pattern in the pptx guide. Run it to (re)generate assets/templates/ie-reference-deck.pptx
and the golden renders in assets/gallery/. Treat the output as the quality bar:
new decks should match this level of polish, spacing, and color discipline.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ie_brand as ie
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_T = os.path.join(SKILL, "assets", "templates"); os.makedirs(OUT_T, exist_ok=True)
WORK = os.path.join(OUT_T)  # logos rasterize here

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]
M = 0.6  # margin

def title_block(s, eyebrow, title_runs, y=0.6):
    ie.pptx_eyebrow(s, M, y, eyebrow)
    ie.pptx_text(s, M, y+0.32, 12, 0.9, title_runs, size=32)
    ie.pptx_rule(s, M+0.02, y+1.12)

# 1 — Cover (charcoal background image: deep glow + faint mosaic)
s = prs.slides.add_slide(blank)
try:
    ie.pptx_bg_image(s, prs, "bg-cover-charcoal.png")
except Exception:
    ie.pptx_bg(s, prs, "charcoal")
s.shapes.add_picture(ie.logo_png("white", out_dir=WORK), Inches(M), Inches(0.55), width=Inches(2.1))
ie.pptx_eyebrow(s, M, 2.35, "An offering for growing businesses", color="lightbluegray")
ie.pptx_text(s, M, 2.8, 12, 1.6, [("Practical Services. ", "white", True),
                                  ("Measurable Impact.", "orange", True)], size=44)
ie.pptx_rule(s, M+0.02, 4.35)
ie.pptx_text(s, M, 4.6, 11, 0.6, [("A managed engine for content, websites, and automation.", "lightbluegray", False)], size=15)
ie.pptx_footer(s, prs, "Presented by Information Experts · informationexperts.com", dark=True)

# 2 — Section / statement (deep-teal background image)
s = prs.slides.add_slide(blank)
try:
    ie.pptx_bg_image(s, prs, "bg-section-deepteal.png")
except Exception:
    ie.pptx_bg(s, prs, "deepteal")
ie.pptx_eyebrow(s, M, 2.6, "The promise", color="lightbluegray")
ie.pptx_text(s, M, 3.05, 12, 1.6, [("Content that ", "white", True), ("compounds.", "orange", True)], size=40)
ie.pptx_footer(s, prs, "Information Experts · Reference", num=2, dark=True)

# 3 — Content + 3 cards
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "The offering", [("What we ", "charcoal", True), ("deliver.", "orange", True)])
cards = [("Voice intake", "We build a living voice profile that's yours and only yours.", "orange"),
         ("Weekly drafts", "Blogs, social, newsletters, scripts — to your editorial calendar.", "teal"),
         ("Human review", "A brand-trained editor signs off before anything publishes.", "orange")]
cw, gap = 3.9, 0.3
for i, (h, b, bar) in enumerate(cards):
    x = M + i*(cw+gap)
    ie.pptx_card(s, x, 2.3, cw, 2.6, fill="lightgray", bar=bar)
    ie.pptx_text(s, x+0.25, 2.55, cw-0.5, 0.5, [(h, "charcoal", True)], size=14)
    ie.pptx_text(s, x+0.25, 3.1, cw-0.5, 1.6, [(b, "slate", False)], size=12)
ie.pptx_footer(s, prs, "Information Experts · Reference", num=3)

# 4 — Stats band
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Why it works", [("Results that ", "charcoal", True), ("compound.", "orange", True)])
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M), Inches(2.6), Inches(12.13), Inches(2.2))
band.fill.solid(); band.fill.fore_color.rgb = ie.pptx_colors()["lightgray"]; band.line.fill.background()
stats = [("30+", "years in business"), ("100%", "human-reviewed"), ("4.9", "Google rating"), ("Weekly", "publishing cadence")]
sw = 12.13/4
for i, (num, lab) in enumerate(stats):
    x = M + i*sw
    # size the stat to its length so word-values don't overflow the column
    nsize = 54 if len(num) <= 4 else (40 if len(num) <= 6 else 32)
    ie.pptx_text(s, x+0.2, 3.0, sw-0.3, 1.0, [(num, "orange", True)], size=nsize, wrap=False)
    ie.pptx_text(s, x+0.2, 4.05, sw-0.3, 0.6, [(lab, "slate", False)], size=12)
ie.pptx_footer(s, prs, "Information Experts · Reference", num=4)

# 5 — Closing / CTA (dark brand mesh)
s = prs.slides.add_slide(blank)
try:
    ie.pptx_bg_image(s, prs, "bg-mesh-dark.png")
except Exception:
    ie.pptx_bg(s, prs, "charcoal")
s.shapes.add_picture(ie.logo_png("white", out_dir=WORK), Inches(M), Inches(0.55), width=Inches(2.1))
ie.pptx_text(s, M, 2.7, 12, 1.2, [("Ready when ", "white", True), ("you are.", "orange", True)], size=40)
ie.pptx_text(s, M, 3.9, 10, 0.7, [("Book a 30-minute working session to walk through your goals.", "lightbluegray", False)], size=15)
btn = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(M), Inches(4.9), Inches(3.1), Inches(0.62))
btn.fill.solid(); btn.fill.fore_color.rgb = ie.pptx_colors()["orange"]; btn.line.fill.background()
tf = btn.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]
r = p.add_run(); r.text = "Book a meeting"; r.font.size = Pt(15); r.font.bold = True
r.font.color.rgb = ie.pptx_colors()["white"]; r.font.name = ie.heading_font()
from pptx.enum.text import PP_ALIGN; p.alignment = PP_ALIGN.CENTER
ie.pptx_footer(s, prs, "informationexperts.com · (703) 829-0374", dark=True)

path = os.path.join(OUT_T, "ie-reference-deck.pptx")
prs.save(path)
print("Saved", path)
