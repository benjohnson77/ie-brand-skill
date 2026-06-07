"""
Duotone a photograph into the Information Experts palette.

Bringing client or stock photography into a deck is fine — but raw photos in
six different color temperatures look like a scrapbook, not a premium agency
deck. Mapping every image to a two-color brand ramp (shadows → a dark brand
color, highlights → a light one) makes a mixed set of photos look like one
deliberate, editorial system. That consistency is the "high-end" cue.

Usage:
    python duotone.py input.jpg output.png --shadow charcoal --highlight white
    python duotone.py input.jpg output.png --shadow deepteal --highlight lbluegray

Ramps that work well:
    charcoal → white         neutral, premium default
    charcoal → lbluegray     cool, restrained (cover/section)
    deepteal → lbluegray     branded cool
    charcoal → orange        warm accent — use sparingly, for a single hero image

Requires: numpy, pillow
"""
import sys, argparse, numpy as np
from PIL import Image

PAL = {"charcoal": (40, 40, 40), "deepteal": (27, 94, 114), "teal": (0, 146, 183),
       "orange": (246, 123, 32), "slate": (106, 115, 124),
       "lightgray": (237, 237, 237), "lbluegray": (171, 184, 191), "white": (255, 255, 255)}

def duotone(img, shadow, highlight, contrast=1.06):
    """img: PIL Image. shadow/highlight: palette names. Returns PIL Image."""
    g = np.asarray(img.convert("L"), np.float32) / 255.0
    g = np.clip((g - 0.5) * contrast + 0.5, 0, 1)        # gentle contrast
    s = np.array(PAL[shadow], np.float32)
    h = np.array(PAL[highlight], np.float32)
    out = s[None, None, :] * (1 - g[..., None]) + h[None, None, :] * g[..., None]
    return Image.fromarray(out.astype(np.uint8), "RGB")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--shadow", default="charcoal", choices=list(PAL))
    ap.add_argument("--highlight", default="white", choices=list(PAL))
    ap.add_argument("--contrast", type=float, default=1.06)
    a = ap.parse_args()
    duotone(Image.open(a.inp), a.shadow, a.highlight, a.contrast).save(a.out)
    print(f"Duotoned {a.inp} → {a.out}  ({a.shadow} → {a.highlight})")

if __name__ == "__main__":
    main()
