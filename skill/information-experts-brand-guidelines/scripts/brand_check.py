"""
Brand-compliance linter for finished .docx and .pptx files.

It opens the file and reports any colors that aren't in the Information Experts
palette and any fonts that aren't brand fonts (or approved fallbacks). This is a
fast objective gate to run before delivery — it won't judge layout (that's what
render_check.py + your eyes are for), but it reliably catches a stray hex code or
a default Calibri that slipped in.

Usage:  python brand_check.py <file.docx|file.pptx>
Exit code 0 = clean, 1 = issues found.
"""
import sys, os, zipfile, re
from collections import Counter

PALETTE = {"282828", "6A737C", "F67B20", "0092B7", "ABB8BF", "EDEDED",
           "1B5E72", "FFFFFF", "000000"}  # black allowed as a default text value
OK_FONTS = {"jost", "montserrat", "avantgarde bk bt", "avant garde",
            "itc avant garde gothic", "avenir", "avenir lt std",
            "century gothic", "arial", "helvetica"}
WEIGHTS = ("thin", "extralight", "ultralight", "light", "regular", "book",
           "medium", "demi", "semibold", "semi bold", "bold", "extrabold",
           "heavy", "black", "italic", "oblique", "bk", "bt")

def _font_ok(name):
    """Brand fonts are often saved as weight-named variants (e.g. 'Jost SemiBold').
    Strip weight words and check the base family."""
    base = name.strip().lower()
    if base in OK_FONTS:
        return True
    for w in WEIGHTS:
        base = re.sub(rf"\b{re.escape(w)}\b", "", base)
    base = re.sub(r"\s+", " ", base).strip()
    return base in OK_FONTS

def _near_palette(hexcode):
    """Allow tiny rounding differences from the exact palette values."""
    try:
        r, g, b = (int(hexcode[i:i+2], 16) for i in (0, 2, 4))
    except ValueError:
        return False
    for p in PALETTE:
        pr, pg, pb = (int(p[i:i+2], 16) for i in (0, 2, 4))
        if abs(r-pr) + abs(g-pg) + abs(b-pb) <= 12:
            return True
    return False

def _is_content(name):
    """Only the slides / document body carry real design choices. Theme,
    font-table, and master boilerplate define defaults that aren't 'used'."""
    return bool(re.match(r"ppt/slides/slide\d+\.xml$", name)
                or name == "word/document.xml"
                or re.match(r"word/(header|footer)\d+\.xml$", name))

def scan(path):
    colors, fonts = Counter(), Counter()
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not _is_content(name):
                continue
            xml = z.read(name).decode("utf-8", "ignore")
            for c in re.findall(r'(?:srgbClr val|w:color w:val)="?#?([0-9A-Fa-f]{6})"?', xml):
                colors[c.upper()] += 1
            for f in re.findall(r'(?:typeface|w:ascii)="([^"]+)"', xml):
                if not f.startswith("+"):        # skip theme refs like +mn-lt
                    fonts[f] += 1
    return colors, fonts

def main(path):
    colors, fonts = scan(path)
    bad_colors = {c: n for c, n in colors.items() if not _near_palette(c)}
    bad_fonts = {f: n for f, n in fonts.items() if not _font_ok(f)}
    print(f"Brand check: {os.path.basename(path)}")
    print(f"  Colors used: {len(colors)} distinct; off-palette: {len(bad_colors)}")
    for c, n in sorted(bad_colors.items(), key=lambda x: -x[1]):
        print(f"    ✗ #{c}  ({n}×)")
    print(f"  Fonts used: {sorted(fonts)}")
    for f, n in bad_fonts.items():
        print(f"    ✗ non-brand font: {f}  ({n}×)")
    clean = not bad_colors and not bad_fonts
    print("  RESULT:", "✓ clean" if clean else "✗ issues found (review above)")
    return 0 if clean else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
