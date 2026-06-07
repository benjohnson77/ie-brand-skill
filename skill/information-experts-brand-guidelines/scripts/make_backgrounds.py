"""
Generate the Information Experts premium background library.

Everything here is procedurally generated from the brand palette — no stock
photos, no licensing questions. The look is deliberately restrained: deep,
sophisticated darks with soft brand-toned glows and a whisper of the sub-mark
mosaic. That restraint is what reads as "high-end" to a $10M–$1B audience;
busy imagery reads as cheap.

Outputs (2400×1350, 16:9) into assets/backgrounds/:
  bg-cover-charcoal.png    deep charcoal + teal/orange glow + faint mosaic — covers
  bg-section-deepteal.png  deep-teal gradient, soft vignette — section dividers
  bg-mesh-dark.png         multi-point brand mesh — alt cover / closing
  bg-light.png             near-white with a barely-there geometric texture — light content
  motif-submark.png        transparent sub-mark mosaic, for low-opacity corner placement

Requires: numpy, pillow  (pip install numpy pillow --break-system-packages)
"""
import os, numpy as np
from PIL import Image

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SKILL, "assets", "backgrounds"); os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080   # 1080p is plenty for full-bleed slide backgrounds and keeps files small

PAL = {"charcoal": (40, 40, 40), "deepteal": (27, 94, 114), "teal": (0, 146, 183),
       "orange": (246, 123, 32), "slate": (106, 115, 124),
       "lightgray": (237, 237, 237), "lbluegray": (171, 184, 191), "white": (255, 255, 255)}

def _canvas(rgb):
    return np.ones((H, W, 3), np.float32) * np.array(rgb, np.float32)

def _radial(cx, cy, radius):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - cx) / radius) ** 2 + ((yy - cy) / radius) ** 2)
    return np.clip(1 - d, 0, 1)

def _glow(img, color, cx, cy, radius, strength):
    mask = (_radial(cx, cy, radius) ** 2)[..., None] * strength
    return img * (1 - mask) + np.array(color, np.float32) * mask

def _vgrad(top, bottom):
    t = np.linspace(0, 1, H)[:, None, None]
    return _canvas(top) * (1 - t) + _canvas(bottom) * t

def _grain(img, amt=3.0):
    return np.clip(img + np.random.normal(0, amt, img.shape), 0, 255)

def _save(arr, name):
    # Quantize to a 256-color palette — the film grain dithers the gradients so
    # there's no visible banding, and it cuts each file from ~5 MB to ~0.4 MB.
    img = Image.fromarray(arr.astype(np.uint8), "RGB")
    img = img.quantize(colors=256, method=Image.FASTOCTREE,
                       dither=Image.Dither.FLOYDSTEINBERG)
    img.save(os.path.join(OUT, name), optimize=True)
    print("  ", name)

def _mosaic_overlay(img, alpha=0.05, origin=(W - 560, H - 560), cell=150, gap=14):
    """Faint sub-mark mosaic of brand-color squares, lower-right."""
    cols = [PAL["orange"], PAL["slate"], PAL["teal"]]
    ox, oy = origin
    for r in range(3):
        for c in range(3):
            if r == 2 and c == 0:      # match sub-mark's offset bottom row
                continue
            color = (PAL["lbluegray"] if (r == 2 and c == 1)
                     else PAL["deepteal"] if (r == 2 and c == 2) else cols[c])
            x0 = ox + c * (cell + gap); y0 = oy + r * (cell + gap)
            patch = img[y0:y0+cell, x0:x0+cell]
            if patch.size:
                img[y0:y0+cell, x0:x0+cell] = patch * (1 - alpha) + np.array(color, np.float32) * alpha
    return img

def cover_charcoal():
    img = _vgrad((30, 30, 30), (44, 44, 44))
    img = _glow(img, PAL["teal"], W * 0.82, H * 0.18, W * 0.55, 0.22)
    img = _glow(img, PAL["orange"], W * 0.10, H * 0.92, W * 0.45, 0.10)
    img = _mosaic_overlay(img, alpha=0.045)
    _save(_grain(img), "bg-cover-charcoal.png")

def section_deepteal():
    img = _vgrad((23, 82, 100), (15, 58, 72))
    img = _glow(img, PAL["teal"], W * 0.2, H * 0.15, W * 0.6, 0.18)
    # soft vignette
    vig = (1 - _radial(W/2, H/2, W*0.85))[..., None] * 0.35
    img = img * (1 - vig)
    _save(_grain(img, 2.0), "bg-section-deepteal.png")

def mesh_dark():
    img = _canvas((34, 34, 34))
    blobs = [(PAL["deepteal"], W*0.2, H*0.25, W*0.5, 0.55),
             (PAL["teal"],     W*0.85, H*0.3, W*0.45, 0.30),
             (PAL["charcoal"], W*0.5, H*0.8, W*0.6, 0.5),
             (PAL["orange"],   W*0.9, H*0.95, W*0.35, 0.10)]
    for color, cx, cy, rad, st in blobs:
        img = _glow(img, color, cx, cy, rad, st)
    _save(_grain(img), "bg-mesh-dark.png")

def light_texture():
    img = _canvas(PAL["white"])
    # very subtle diagonal hairlines in light gray
    yy, xx = np.mgrid[0:H, 0:W]
    lines = (((xx + yy) % 64) < 2).astype(np.float32)[..., None] * 0.5
    img = img * (1 - lines * 0.06) + np.array(PAL["lightgray"], np.float32) * (lines * 0.06)
    img = _glow(img, PAL["lightgray"], W*0.85, H*0.1, W*0.5, 0.5)
    _save(img, "bg-light.png")

def submark_motif():
    """Transparent PNG of the sub-mark mosaic for low-opacity placement."""
    cell, gap = 220, 22
    size = cell*3 + gap*2
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    cols = [PAL["orange"], PAL["slate"], PAL["teal"]]
    px = canvas.load()
    def fill(x0, y0, color):
        for y in range(y0, y0+cell):
            for x in range(x0, x0+cell):
                px[x, y] = (*color, 255)
    for r in range(3):
        for c in range(3):
            if r == 2 and c == 0:
                continue
            color = (PAL["lbluegray"] if (r == 2 and c == 1)
                     else PAL["deepteal"] if (r == 2 and c == 2) else cols[c])
            fill(c*(cell+gap), r*(cell+gap), color)
    canvas.save(os.path.join(OUT, "motif-submark.png"))
    print("   motif-submark.png")

if __name__ == "__main__":
    print("Generating premium background library:")
    cover_charcoal(); section_deepteal(); mesh_dark(); light_texture(); submark_motif()
    print("Done →", OUT)
