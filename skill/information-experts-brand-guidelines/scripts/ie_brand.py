"""
Information Experts brand helpers.

One import gives you the palette, fonts, logo handling, and the small set of
component functions that make documents and decks come out at the brand's
quality bar. Used by docx, pptx, and chart workflows; see the format guides in
references/ for how these pieces fit together.

Dependencies (install as needed):
    pip install python-docx python-pptx cairosvg matplotlib --break-system-packages
"""
import json, os, shutil, subprocess

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- palette ---
HEX = {
    "charcoal": "282828", "slate": "6A737C", "orange": "F67B20",
    "teal": "0092B7", "lightbluegray": "ABB8BF", "lightgray": "EDEDED",
    "deepteal": "1B5E72", "white": "FFFFFF",
}
CHART_SERIES = ["#F67B20", "#0092B7", "#6A737C", "#1B5E72", "#ABB8BF", "#282828"]

def rgb(name):
    """Palette color as an (r, g, b) tuple."""
    h = HEX[name.lower()]
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

# ------------------------------------------------------------------ fonts ---
# Brand fonts are licensed; prefer them if installed, else the free fallbacks.
def _installed(name):
    try:
        out = subprocess.run(["fc-list", ":family"], capture_output=True, text=True).stdout
        return name.lower() in out.lower()
    except Exception:
        return False

def heading_font():
    for f in ("AvantGarde Bk BT", "ITC Avant Garde Gothic", "Jost"):
        if _installed(f):
            return f
    return "Jost"      # correct name embeds even if not installed locally

def body_font():
    for f in ("Avenir", "Avenir LT Std", "Montserrat"):
        if _installed(f):
            return f
    return "Montserrat"

# ------------------------------------------------------------------- logo ---
def logo_png(variant="color", width=900, out_dir="."):
    """
    Return a path to a PNG of the logo. variant: 'color', 'white', 'submark'.
    Prefers an official PNG dropped into assets/logo/ (see its README);
    otherwise rasterizes the bundled SVG recreation with cairosvg.
    """
    name = {"color": "ie-wordmark-color", "white": "ie-wordmark-white",
            "submark": "ie-submark"}[variant]
    official = os.path.join(SKILL_DIR, "assets", "logo", f"{name}.png")
    if os.path.exists(official):
        dest = os.path.join(out_dir, f"{name}.png")
        if os.path.abspath(official) != os.path.abspath(dest):
            shutil.copy(official, dest)
        return dest
    import cairosvg
    svg = os.path.join(SKILL_DIR, "assets", "logo", f"{name}.svg")
    dest = os.path.join(out_dir, f"{name}.png")
    cairosvg.svg2png(url=svg, write_to=dest, output_width=width)
    return dest

# ------------------------------------------------------------------- docx ---
def docx_font(run, name=None, size=11, color="charcoal", bold=False):
    """Set font on a python-docx run, including the east-asian name quirk."""
    from docx.shared import Pt, RGBColor
    from docx.oxml.ns import qn
    name = name or body_font()
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*rgb(color))
    run._element.get_or_add_rPr()
    rfonts = run._element.rPr.get_or_add_rFonts()
    rfonts.set(qn("w:eastAsia"), name)
    return run

def docx_shade(cell, color="lightgray"):
    """Fill a table cell with a palette color (python-docx has no API for this)."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), HEX[color.lower()])
    cell._tc.get_or_add_tcPr().append(shd)

def docx_rule(paragraph, color="orange", size_eighths=12):
    """Add a brand accent rule as a bottom border on a paragraph."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    pPr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr"); bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), str(size_eighths))
    bottom.set(qn("w:color"), HEX[color.lower()])
    borders.append(bottom); pPr.append(borders)

# ------------------------------------------------------------------- pptx ---
# Type scale (pt): eyebrow 11 tracked caps / title 32 / section 40 / subtitle 15
#                  card heading 14 / body 12 / stat 54 / footer 9
def pptx_colors():
    from pptx.dml.color import RGBColor
    return {k: RGBColor(*rgb(k)) for k in HEX}

def pptx_bg(slide, prs, color="charcoal"):
    """Full-bleed background rectangle, sent to back."""
    from pptx.enum.shapes import MSO_SHAPE
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = pptx_colors()[color]
    bg.line.fill.background()
    slide.shapes._spTree.remove(bg._element)
    slide.shapes._spTree.insert(2, bg._element)
    return bg

def pptx_bg_image(slide, prs, image_name, scrim=0.0, scrim_color="charcoal"):
    """
    Full-bleed background image (a file in assets/backgrounds/ by name, or any
    path). Optional `scrim`: a 0–1 dark overlay so foreground text stays
    readable — use 0.35–0.55 on a busy/duotone photo, 0 on the generated dark
    backgrounds (they already have headroom). Inserted at the back.
    """
    from pptx.util import Inches
    from pptx.enum.shapes import MSO_SHAPE
    path = image_name
    if not os.path.isabs(image_name) and not os.path.exists(image_name):
        path = os.path.join(SKILL_DIR, "assets", "backgrounds", image_name)
    pic = slide.shapes.add_picture(path, 0, 0, prs.slide_width, prs.slide_height)
    slide.shapes._spTree.remove(pic._element)
    slide.shapes._spTree.insert(2, pic._element)
    if scrim > 0:
        sc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                    prs.slide_width, prs.slide_height)
        sc.fill.solid(); sc.fill.fore_color.rgb = pptx_colors()[scrim_color]
        sc.line.fill.background()
        sc.fill.transparency = 0  # python-pptx lacks a clean API; set alpha via XML
        _set_alpha(sc, int((1 - scrim) * 100000))
        slide.shapes._spTree.remove(sc._element)
        slide.shapes._spTree.insert(3, sc._element)  # above image, below content
    return pic

def _set_alpha(shape, alpha_val):
    """Set fill alpha (0..100000) on a solid-filled shape via XML."""
    from pptx.oxml.ns import qn
    sp = shape.fill._xPr.find(qn("a:solidFill"))
    if sp is None:
        return
    srgb = sp.find(qn("a:srgbClr"))
    if srgb is None:
        return
    a = srgb.makeelement(qn("a:alpha"), {"val": str(alpha_val)})
    srgb.append(a)

def pptx_text(slide, x, y, w, h, runs, size=12, align="left",
              line_spacing=1.15, space_after=6, wrap=True):
    """
    Add a textbox. `runs` is a list of (text, color, bold) tuples rendered as
    one paragraph — the standard way to do an orange accent word in a charcoal
    title — or a plain string.
    """
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
                   "right": PP_ALIGN.RIGHT}[align]
    p.line_spacing = line_spacing; p.space_after = Pt(space_after)
    if isinstance(runs, str):
        runs = [(runs, "charcoal", False)]
    for text, color, bold in runs:
        r = p.add_run(); r.text = text
        r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = pptx_colors()[color]
        r.font.name = heading_font() if size >= 14 else body_font()
    return box

def pptx_eyebrow(slide, x, y, text, color="slate", size=11):
    """Tracked all-caps kicker above a title."""
    return pptx_text(slide, x, y, 9, 0.35, [(" ".join(text.upper()), color, True)],
                     size=size)

def pptx_rule(slide, x, y, color="orange", w=0.9, h=0.045):
    from pptx.util import Inches
    from pptx.enum.shapes import MSO_SHAPE
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                               Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = pptx_colors()[color]
    r.line.fill.background()
    return r

def pptx_card(slide, x, y, w, h, fill="lightgray", bar="orange", bar_side="top",
              bar_thick=0.06):
    """Light card with a thin accent bar — the standard IE content card."""
    from pptx.util import Inches
    from pptx.enum.shapes import MSO_SHAPE
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                  Inches(w), Inches(h))
    card.fill.solid(); card.fill.fore_color.rgb = pptx_colors()[fill]
    card.line.fill.background()
    if bar:
        bx, by, bw, bh = {
            "top":  (x, y, w, bar_thick),
            "left": (x, y, bar_thick, h),
        }[bar_side]
        pptx_rule(slide, bx, by, color=bar, w=bw, h=bh)
    return card

def pptx_table(slide, x, y, w, h, data, col_widths=None, header=True,
               font_size=11, header_size=11):
    """
    Brand-styled native table. `data` is a list of rows (list of cell strings);
    the first row is the header. Header = charcoal fill + white Jost; body rows
    band white / light-gray with charcoal Montserrat. Returns the table.
    """
    from pptx.util import Inches, Pt
    rows, cols = len(data), len(data[0])
    gt = slide.shapes.add_table(rows, cols, Inches(x), Inches(y),
                                Inches(w), Inches(h)).table
    gt.first_row = header
    gt.horz_banding = False  # we band manually for exact brand colors
    if col_widths:
        for i, cw in enumerate(col_widths):
            gt.columns[i].width = Inches(cw)
    C = pptx_colors()
    for r, row in enumerate(data):
        for c, val in enumerate(row):
            cell = gt.cell(r, c)
            cell.margin_left = Inches(0.12); cell.margin_right = Inches(0.12)
            cell.margin_top = Inches(0.05); cell.margin_bottom = Inches(0.05)
            is_head = header and r == 0
            cell.fill.solid()
            if is_head:
                cell.fill.fore_color.rgb = C["charcoal"]
            else:
                band = ((r - (1 if header else 0)) % 2) == 1
                cell.fill.fore_color.rgb = C["lightgray"] if band else C["white"]
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]; run = p.add_run(); run.text = str(val)
            run.font.size = Pt(header_size if is_head else font_size)
            run.font.bold = is_head
            run.font.name = heading_font() if is_head else body_font()
            run.font.color.rgb = C["white"] if is_head else C["charcoal"]
    return gt

def pptx_footer(slide, prs, text, num=None, dark=False):
    color = "lightbluegray" if dark else "slate"
    pptx_text(slide, 0.6, 7.05, 8, 0.3, [(text, color, False)], size=9)
    if num is not None:
        pptx_text(slide, 12.2, 7.05, 0.6, 0.3, [(f"{num:02d}", color, False)],
                  size=9, align="right")

# ------------------------------------------------------------------ charts ---
def mpl_theme():
    """Apply the IE look to matplotlib and return the brand series colors."""
    import matplotlib as mpl
    mpl.rcParams.update({
        "axes.prop_cycle": mpl.cycler(color=CHART_SERIES),
        "axes.edgecolor": "#ABB8BF", "axes.labelcolor": "#282828",
        "axes.titlecolor": "#282828", "text.color": "#282828",
        "xtick.color": "#6A737C", "ytick.color": "#6A737C",
        "axes.grid": True, "grid.color": "#EDEDED", "grid.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False,
        "font.family": "sans-serif",
        "font.sans-serif": [body_font(), "Arial", "DejaVu Sans"],
        "figure.facecolor": "white", "axes.facecolor": "white",
    })
    return CHART_SERIES

if __name__ == "__main__":
    print(json.dumps({"heading_font": heading_font(), "body_font": body_font(),
                      "palette": HEX}, indent=2))
