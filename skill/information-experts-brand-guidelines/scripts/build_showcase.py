"""
Information Experts — Visual Showcase deck.

A template/reference deck that demonstrates EVERY visual component of the brand
skill: cover, color palette, type system, logo usage, decision + comparison
tables, bar/line/donut/hbar charts, 3-up cards, stat band, old/new compare,
timeline, section divider, callouts + pull quote, and the closing CTA.

Builds on the bundled helpers in ie_brand.py (never hand-rolled) and the
pre-generated charts in /tmp/showcase_charts. Reproducible:

    python scripts/ie_charts.py /tmp/showcase_charts
    python scripts/build_showcase.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ie_brand as ie
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_T = os.path.join(SKILL, "assets", "templates"); os.makedirs(OUT_T, exist_ok=True)
WORK = OUT_T  # logos rasterize here
CHARTS = "/tmp/showcase_charts"
C = ie.pptx_colors()
M = 0.6  # margin
PAGE_W = 13.333

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(PAGE_W), Inches(7.5)
blank = prs.slide_layouts[6]


def title_block(s, eyebrow, title_runs, num, footer="Information Experts · informationexperts.com"):
    """Standard content-slide furniture: eyebrow + Jost title + orange rule + slate footer/number."""
    ie.pptx_eyebrow(s, M, 0.55, eyebrow)
    ie.pptx_text(s, M, 0.87, 12, 0.9, title_runs, size=32)
    ie.pptx_rule(s, M + 0.02, 1.67)
    ie.pptx_footer(s, prs, footer, num=num)


def centered_run(shape, text, size, color="white", bold=True, font=None):
    tf = shape.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold
    r.font.color.rgb = C[color]
    r.font.name = font or (ie.heading_font() if size >= 14 else ie.body_font())
    return shape


# ============================================================ 1 — COVER ====
s = prs.slides.add_slide(blank)
ie.pptx_bg_image(s, prs, "bg-cover-charcoal.png")
s.shapes.add_picture(ie.logo_png("white", out_dir=WORK), Inches(M), Inches(0.55), width=Inches(2.1))
ie.pptx_eyebrow(s, M, 2.45, "Brand System · Visual Showcase", color="lightbluegray")
ie.pptx_text(s, M, 2.9, 12, 1.4, [("Every component, ", "white", True),
                                  ("on brand.", "orange", True)], size=44)
ie.pptx_rule(s, M + 0.02, 4.45)
ie.pptx_text(s, M, 4.72, 11.5, 0.7,
             [("Colors, type, tables, charts, and page templates for Information Experts.",
               "lightbluegray", False)], size=15)
ie.pptx_footer(s, prs, "Information Experts · informationexperts.com", dark=True)


# ==================================================== 2 — COLOR PALETTE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Color", [("The ", "charcoal", True), ("palette.", "orange", True)], 2)
swatches = [
    ("Charcoal", "charcoal", "#282828"), ("Slate", "slate", "#6A737C"),
    ("Orange", "orange", "#F67B20"), ("Teal", "teal", "#0092B7"),
    ("Light Blue-Gray", "lightbluegray", "#ABB8BF"), ("Light Gray", "lightgray", "#EDEDED"),
    ("Deep Teal", "deepteal", "#1B5E72"), ("White", "white", "#FFFFFF"),
]
cols = 4
sw_w, sw_h = 2.72, 1.4
gx, gy = 0.28, 0.42
grid_w = cols * sw_w + (cols - 1) * gx
x0 = (PAGE_W - grid_w) / 2
y0 = 2.15
for i, (name, key, hexv) in enumerate(swatches):
    r, cidx = divmod(i, cols)
    x = x0 + cidx * (sw_w + gx)
    y = y0 + r * (sw_h + 0.7 + gy)
    sw = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                            Inches(sw_w), Inches(sw_h))
    sw.fill.solid(); sw.fill.fore_color.rgb = C[key]
    if key == "white":
        sw.line.color.rgb = C["lightbluegray"]; sw.line.width = Pt(1)
    else:
        sw.line.fill.background()
    ie.pptx_text(s, x, y + sw_h + 0.08, sw_w, 0.32, [(name, "charcoal", True)], size=11)
    ie.pptx_text(s, x, y + sw_h + 0.40, sw_w, 0.3, [(hexv, "slate", False)], size=10)


# ====================================================== 3 — TYPOGRAPHY ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Typography", [("The ", "charcoal", True), ("type system.", "orange", True)], 3)
lbl_x, samp_x = M, 2.55
rows = [
    ("HEADING / JOST 32", [("Practical Services.", "charcoal", True)], 32, 0.7),
    ("SUBHEAD / JOST 18", [("Measurable impact, every engagement.", "charcoal", True)], 18, 0.45),
    ("BODY / MONTSERRAT 12", [("We build a living voice profile that is yours and only yours, then turn it "
                              "into a steady cadence of content your audience actually reads.", "charcoal", False)], 12, 0.65),
    ("CAPTION / 9", [("Figure 1. Slate captions sit quietly beneath the work.", "slate", False)], 9, 0.35),
]
y = 2.05
for lbl, runs, size, gap in rows:
    ie.pptx_text(s, lbl_x, y + 0.04, 1.9, 0.5, [(lbl, "slate", True)], size=9, line_spacing=1.05)
    ie.pptx_text(s, samp_x, y, 9.8, gap + 0.4, runs, size=size, line_spacing=1.12)
    y += gap + 0.55
ie.pptx_text(s, samp_x, y + 0.05, 9.8, 0.4,
             [("AvantGarde & Avenir → Jost & Montserrat fallbacks.", "slate", False)], size=11)


# ==================================================== 4 — LOGO USAGE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Logo", [("Logo & ", "charcoal", True), ("clear space.", "orange", True)], 4)
# color wordmark on white (left)
ie.pptx_text(s, M, 2.2, 5.5, 0.3, [("COLOR WORDMARK ON WHITE", "slate", True)], size=9)
s.shapes.add_picture(ie.logo_png("color", out_dir=WORK), Inches(M), Inches(2.7), width=Inches(4.4))
# white wordmark on charcoal card (right)
ie.pptx_text(s, 7.0, 2.2, 5.5, 0.3, [("REVERSE WORDMARK ON CHARCOAL", "slate", True)], size=9)
card = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.0), Inches(2.55), Inches(5.73), Inches(1.55))
card.fill.solid(); card.fill.fore_color.rgb = C["charcoal"]; card.line.fill.background()
s.shapes.add_picture(ie.logo_png("white", out_dir=WORK), Inches(7.4), Inches(3.06), width=Inches(4.4))
# submark small
s.shapes.add_picture(ie.logo_png("submark", out_dir=WORK), Inches(M), Inches(4.55), width=Inches(0.85))
ie.pptx_text(s, 1.65, 4.62, 4.5, 0.7,
             [("The sub mark, for avatars and favicons.", "slate", False)], size=11, line_spacing=1.15)
# clear-space / recolor note
ie.pptx_text(s, 7.0, 4.55, 5.73, 1.2,
             [("Clear space: keep at least one-third of the logo height clear on every side. "
               "Never recolor, stretch, or add effects — use the supplied files.", "slate", False)],
             size=11, line_spacing=1.2)


# =============================================== 5 — TABLE: DECISIONS ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Tables", [("Tables: ", "charcoal", True), ("decisions at a glance.", "orange", True)], 5)
data = [
    ["Tool", "Verdict", "Action", "Annual $"],
    ["UpdraftPlus", "ADD", "Deploy across all sites", "+$70"],
    ["WP Security", "ADD", "Standardize one plugin", "+$99"],
    ["Cloudflare", "UPGRADE", "Free → Pro tier", "~$240"],
    ["GoDaddy Hosting", "MIGRATE", "Move to WP Engine", "-$300"],
    ["GoDaddy SSL", "DROP", "Fold into WP Engine", "-$200"],
]
ie.pptx_table(s, M, 2.25, 12.13, 3.7, data,
              col_widths=[3.1, 2.0, 4.83, 2.2], font_size=13, header_size=13)


# ============================================== 6 — TABLE: COMPARISON ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Tables", [("Tables: ", "charcoal", True), ("side-by-side compare.", "orange", True)], 6)
data = [
    ["Criteria", "Fractional CTO", "Full-time CTO", "Senior dev as CTO"],
    ["Cost", "Low", "High", "Moderate"],
    ["Flexibility", "High", "Low", "Moderate"],
    ["Speed to value", "Fast", "Slow", "Fast"],
    ["Objective view", "High", "Moderate", "Low"],
]
ie.pptx_table(s, M, 2.35, 12.13, 3.3, data,
              col_widths=[2.93, 3.0, 3.0, 3.2], font_size=13, header_size=13)


# ==================================================== 7 — CHART: BAR ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Charts", [("Charts: ", "charcoal", True), ("bar.", "orange", True)], 7)
# chart aspect 1.821; width 7.4 -> height 4.06
s.shapes.add_picture(os.path.join(CHARTS, "chart-bar.png"), Inches(M), Inches(2.35), width=Inches(7.4))
ie.pptx_text(s, 8.4, 2.9, 4.3, 2.5,
             [("Orange marks the figure you want the eye to land on.", "slate", False)],
             size=14, line_spacing=1.25)


# =================================================== 8 — CHART: LINE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Charts", [("Charts: ", "charcoal", True), ("trend.", "orange", True)], 8)
# width 8.1 -> height ~4.45
s.shapes.add_picture(os.path.join(CHARTS, "chart-line.png"), Inches(2.6), Inches(2.15), width=Inches(8.1))
ie.pptx_text(s, 2.6, 6.7, 9, 0.3,
             [("Organic (orange) vs. Paid (teal) traffic, in millions.", "slate", False)], size=11)


# ========================================== 9 — CHART: DONUT + HBAR ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Charts", [("Charts: ", "charcoal", True), ("composition & ranking.", "orange", True)], 9)
# donut aspect 1.345; width 5.3 -> h 3.94
s.shapes.add_picture(os.path.join(CHARTS, "chart-donut.png"), Inches(0.5), Inches(2.45), width=Inches(5.6))
ie.pptx_text(s, 0.7, 6.35, 5.5, 0.3, [("Engagement mix across channels.", "slate", False)], size=11)
# hbar aspect 1.844; width 6.0 -> h 3.25
s.shapes.add_picture(os.path.join(CHARTS, "chart-hbar.png"), Inches(6.7), Inches(2.7), width=Inches(6.1))
ie.pptx_text(s, 6.9, 6.35, 5.5, 0.3, [("Project mix, share of work.", "slate", False)], size=11)


# ==================================================== 10 — CARDS 3-UP ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Cards", [("Cards: ", "charcoal", True), ("3-up.", "orange", True)], 10)
cards = [
    ("WordPress Websites", "Fast, accessible sites we design, build, and maintain for you.", "orange"),
    ("Marketing & Outreach", "Content, email, and social on a steady, measurable cadence.", "teal"),
    ("AI & Automations", "Workflows that save hours and keep your team focused on clients.", "orange"),
]
cw, gap = 3.9, 0.31
y_card = 2.5
for i, (h, b, bar) in enumerate(cards):
    x = M + i * (cw + gap)
    ie.pptx_card(s, x, y_card, cw, 2.7, fill="lightgray", bar=bar)
    ie.pptx_text(s, x + 0.28, y_card + 0.3, cw - 0.56, 0.5, [(h, "charcoal", True)], size=14)
    ie.pptx_text(s, x + 0.28, y_card + 0.95, cw - 0.56, 1.6, [(b, "slate", False)], size=12, line_spacing=1.2)


# ===================================================== 11 — STAT BAND ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Stats", [("Stats: ", "charcoal", True), ("the proof band.", "orange", True)], 11)
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M), Inches(2.7), Inches(12.13), Inches(2.4))
band.fill.solid(); band.fill.fore_color.rgb = C["lightgray"]; band.line.fill.background()
stats = [("30+", "years in business"), ("100%", "human-reviewed"),
         ("4.9", "Google rating"), ("Nationwide", "service")]
sw = 12.13 / 4
for i, (num, lab) in enumerate(stats):
    x = M + i * sw
    nsize = 54 if num.replace("+", "").replace("%", "").replace(".", "").isdigit() and len(num) <= 5 else 32
    ie.pptx_text(s, x + 0.2, 3.15, sw - 0.3, 1.1, [(num, "orange", True)], size=nsize, wrap=False)
    ie.pptx_text(s, x + 0.2, 4.3, sw - 0.3, 0.6, [(lab, "slate", False)], size=12)


# ============================================ 12 — TWO-COLUMN COMPARE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Layout", [("Layout: ", "charcoal", True), ("old way vs new way.", "orange", True)], 12)
col_w = 5.85; col_y = 2.35; col_h = 4.05
# Left: old way (plain)
ie.pptx_text(s, M + 0.1, col_y + 0.1, col_w - 0.3, 0.4, [("THE OLD WAY", "slate", True)], size=12)
old = ["Scattered freelancers and one-off projects.",
       "Inconsistent voice across every channel.",
       "No clear line from spend to results."]
yb = col_y + 0.8
for b in old:
    ie.pptx_text(s, M + 0.1, yb, col_w - 0.3, 0.7, [("—  ", "slate", True), (b, "slate", False)], size=13, line_spacing=1.15)
    yb += 0.85
# Right: new way (light-gray fill + orange left bar)
rx = M + col_w + 0.43
rcard = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(rx), Inches(col_y), Inches(col_w), Inches(col_h))
rcard.fill.solid(); rcard.fill.fore_color.rgb = C["lightgray"]; rcard.line.fill.background()
ie.pptx_rule(s, rx, col_y, color="orange", w=0.06, h=col_h)
ie.pptx_text(s, rx + 0.35, col_y + 0.1, col_w - 0.6, 0.4, [("THE NEW WAY", "charcoal", True)], size=12)
new = ["One managed team with a single point of contact.",
       "A living voice guide that keeps every channel on-brand.",
       "Monthly reporting that ties work to measurable impact."]
yb = col_y + 0.8
for b in new:
    ie.pptx_text(s, rx + 0.35, yb, col_w - 0.7, 0.7, [("—  ", "orange", True), (b, "charcoal", False)], size=13, line_spacing=1.15)
    yb += 0.85


# ====================================================== 13 — TIMELINE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Layout", [("Layout: ", "charcoal", True), ("the 30-day timeline.", "orange", True)], 13)
steps = [
    ("DAYS 1–7", "Discovery", "We learn your goals, audience, and voice."),
    ("DAYS 8–14", "Voice guide", "We codify your brand voice into a living guide."),
    ("DAYS 15–21", "First drafts", "Initial content lands for your review."),
    ("DAYS 22–30", "Live cadence", "Publishing settles into a steady rhythm."),
]
cw, gap = 2.86, 0.23
y_step = 2.6
total = len(steps) * cw + (len(steps) - 1) * gap
x0 = (PAGE_W - total) / 2
for i, (days, label, desc) in enumerate(steps):
    x = x0 + i * (cw + gap)
    card = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y_step), Inches(cw), Inches(2.7))
    card.fill.solid(); card.fill.fore_color.rgb = C["lightgray"]; card.line.fill.background()
    ie.pptx_rule(s, x, y_step, color="orange", w=cw, h=0.06)
    ie.pptx_text(s, x + 0.22, y_step + 0.28, cw - 0.44, 0.5, [(days, "orange", True)], size=16)
    ie.pptx_text(s, x + 0.22, y_step + 0.85, cw - 0.44, 0.5, [(label, "charcoal", True)], size=15)
    ie.pptx_text(s, x + 0.22, y_step + 1.4, cw - 0.44, 1.2, [(desc, "slate", False)], size=11.5, line_spacing=1.2)
    if i < len(steps) - 1:
        cx = x + cw + gap / 2
        conn = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx - 0.06), Inches(y_step + 1.32),
                                  Inches(0.12), Inches(0.05))
        conn.fill.solid(); conn.fill.fore_color.rgb = C["slate"]; conn.line.fill.background()


# =============================================== 14 — SECTION DIVIDER ====
s = prs.slides.add_slide(blank)
ie.pptx_bg_image(s, prs, "bg-section-deepteal.png")
ie.pptx_eyebrow(s, M, 2.6, "Section Divider", color="lightbluegray")
ie.pptx_text(s, M, 3.05, 12, 1.6, [("Atmosphere ", "white", True),
                                   ("between", "orange", True),
                                   (" the work.", "white", True)], size=40)
ie.pptx_footer(s, prs, "Information Experts · informationexperts.com", num=14, dark=True)


# ============================================ 15 — CALLOUTS & QUOTE ====
s = prs.slides.add_slide(blank); ie.pptx_bg(s, prs, "white")
title_block(s, "Callouts", [("Callouts & ", "charcoal", True), ("quotes.", "orange", True)], 15)
# Callout box: light-gray fill + orange left bar
cy, ch = 2.4, 1.5
co = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M), Inches(cy), Inches(12.13), Inches(ch))
co.fill.solid(); co.fill.fore_color.rgb = C["lightgray"]; co.line.fill.background()
ie.pptx_rule(s, M, cy, color="orange", w=0.07, h=ch)
ie.pptx_text(s, M + 0.4, cy + 0.18, 11.4, 0.4, [("RESULT", "orange", True)], size=11)
ie.pptx_text(s, M + 0.4, cy + 0.58, 11.4, 0.8,
             [("Backups now run nightly across every client site.", "charcoal", True)],
             size=18, line_spacing=1.1)
# Pull quote: teal left bar
qy, qh = 4.4, 1.9
qo = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M), Inches(qy), Inches(12.13), Inches(qh))
qo.fill.solid(); qo.fill.fore_color.rgb = C["white"]; qo.line.fill.background()
ie.pptx_rule(s, M, qy, color="teal", w=0.07, h=qh)
ie.pptx_text(s, M + 0.4, qy + 0.3, 11.4, 1.1,
             [("“They turned our scattered ideas into a steady drumbeat.”", "slate", True)],
             size=24, line_spacing=1.15)
ie.pptx_text(s, M + 0.4, qy + 1.4, 11.4, 0.4,
             [("— A long-time Information Experts client", "slate", False)], size=12)


# ======================================================= 16 — CLOSING ====
s = prs.slides.add_slide(blank)
ie.pptx_bg_image(s, prs, "bg-mesh-dark.png")
s.shapes.add_picture(ie.logo_png("white", out_dir=WORK), Inches(M), Inches(0.55), width=Inches(2.1))
ie.pptx_eyebrow(s, M, 2.5, "One System. Every Deliverable.", color="lightbluegray")
ie.pptx_text(s, M, 2.95, 12, 1.3, [("Build it ", "white", True),
                                   ("on brand.", "orange", True)], size=44)
btn = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(M), Inches(4.55), Inches(3.1), Inches(0.62))
btn.fill.solid(); btn.fill.fore_color.rgb = C["orange"]; btn.line.fill.background()
centered_run(btn, "Book a meeting", 15, color="white", bold=True, font=ie.heading_font())
ie.pptx_footer(s, prs, "informationexperts.com · (703) 829-0374", dark=True)


path = os.path.join(OUT_T, "ie-visual-showcase.pptx")
prs.save(path)
print("Saved", path)
