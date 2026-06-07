"""
Visual QA: render a .docx, .pptx, or .pdf to PNG images so the result can be
INSPECTED before delivery. Layout bugs (overflow, collisions, crowding) are
invisible in code and obvious in a render — never ship a branded document
without looking at it.

Usage:  python render_check.py <file> [out_dir]
Then open/Read each PNG and check every page/slide.

Requires: LibreOffice (soffice) for docx/pptx, pymupdf for PDF rasterizing.
"""
import os, subprocess, sys

def render(path, out_dir="_renders"):
    os.makedirs(out_dir, exist_ok=True)
    ext = os.path.splitext(path)[1].lower()
    pdf = path
    if ext in (".docx", ".pptx"):
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf",
                        "--outdir", out_dir, path], check=True,
                       capture_output=True, timeout=120)
        pdf = os.path.join(out_dir,
                           os.path.splitext(os.path.basename(path))[0] + ".pdf")
    import fitz  # pymupdf
    doc = fitz.open(pdf)
    out = []
    for i, page in enumerate(doc):
        png = os.path.join(out_dir, f"page-{i+1:02d}.png")
        page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(png)
        out.append(png)
    return out

if __name__ == "__main__":
    pages = render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "_renders")
    print("\n".join(pages))
    print(f"\n{len(pages)} page(s) rendered. Inspect each one before delivering.")
