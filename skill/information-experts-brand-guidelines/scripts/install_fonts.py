"""
Make the bundled brand fonts available to the build tools in this session.
Copies assets/fonts/*.ttf into ~/.fonts and refreshes the font cache so
LibreOffice, matplotlib, and PDF embedding pick them up. Safe to run repeatedly.
"""
import os, glob, shutil, subprocess

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(SKILL_DIR, "assets", "fonts")
DEST = os.path.expanduser("~/.fonts")

def main():
    os.makedirs(DEST, exist_ok=True)
    n = 0
    for ttf in glob.glob(os.path.join(SRC, "*.ttf")):
        shutil.copy(ttf, DEST); n += 1
    try:
        subprocess.run(["fc-cache", "-f", DEST], check=False, capture_output=True)
    except Exception:
        pass
    print(f"Installed {n} font file(s) into {DEST} and refreshed the cache.")

if __name__ == "__main__":
    main()
