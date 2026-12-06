"""
Utility for pulling conceptual-model figures out of source PDFs for the ADRIS
research wiki. Requires: pip install pymupdf

Two subcommands:

  find <pdf>
      Lists every page that mentions "Figure"/"Fig." in its extracted text,
      to help locate which page a numbered figure lives on. Vector-drawn
      diagrams (common in older journal PDFs) don't show up via image
      detection, so text search is the reliable way to find them.

  render <pdf> <page> <output.png> [--rect x0,y0,x1,y1] [--zoom N]
      Renders a page (or a cropped region of it, in PDF points) to PNG.
      Run once with no --rect to get a full-page preview, view it (e.g. via
      Claude's Read tool) to eyeball the figure's bounding box, then re-run
      with --rect and a higher --zoom (default 4) for the final crop.

Examples:
  python extract_figure.py find "D:\\...\\paper.pdf"
  python extract_figure.py render "D:\\...\\paper.pdf" 7 "preview.png"
  python extract_figure.py render "D:\\...\\paper.pdf" 7 "fig1.png" --rect 140,90,540,400 --zoom 4
"""
import argparse
import sys
import fitz

# Windows consoles default stdout to cp1252, which can't encode ligatures
# (e.g. "ﬁ" = fi) or other characters that show up in academic PDF text.
# Force UTF-8 with replacement so `find` never crashes on a paper's charset.
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def find_figures(pdf_path):
    doc = fitz.open(pdf_path)
    for pno in range(len(doc)):
        text = doc[pno].get_text()
        for line in text.split("\n"):
            ll = line.lower()
            if "figure" in ll or "fig." in ll:
                print(f"p{pno + 1}: {line.strip()}")


def render_page(pdf_path, page_num, out_path, rect=None, zoom=4):
    doc = fitz.open(pdf_path)
    page = doc[page_num - 1]
    clip = fitz.Rect(*rect) if rect else None
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
    pix.save(out_path)
    print(f"saved {out_path} ({pix.width}x{pix.height})")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_find = sub.add_parser("find", help="list pages mentioning Figure/Fig.")
    p_find.add_argument("pdf")

    p_render = sub.add_parser("render", help="render a page (optionally cropped) to PNG")
    p_render.add_argument("pdf")
    p_render.add_argument("page", type=int)
    p_render.add_argument("output")
    p_render.add_argument("--rect", type=str, default=None, help="x0,y0,x1,y1 in PDF points")
    p_render.add_argument("--zoom", type=int, default=4)

    args = parser.parse_args()

    if args.command == "find":
        find_figures(args.pdf)
    elif args.command == "render":
        rect = tuple(float(v) for v in args.rect.split(",")) if args.rect else None
        render_page(args.pdf, args.page, args.output, rect=rect, zoom=args.zoom)


if __name__ == "__main__":
    main()
