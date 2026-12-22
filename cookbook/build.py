#!/usr/bin/env python3
"""Assemble Matt's Cookbook into one PDF.

    python3 build.py            # writes Matts_Cookbook.pdf
    python3 build.py --keep     # also keeps build/ with each rendered page
    python3 build.py --section 23-tex-mex
                                # one cuisine only: writes 23-tex-mex/Tex-Mex.pdf,
                                # numbered as its pages are in the book
    python3 build.py --sections # the same for every cuisine that has pages

Layout
  book.json                 order of the parts and cuisine folders, contents note
  00-front/cover.pdf        the cover
  NN-cuisine/cuisine.json   glyph, name, style and the cuisine's pages in order
  NN-cuisine/*.html         one A4 page each, styled by shared/book.css
  NN-cuisine/*.pdf          finished single pages kept as PDF

A cuisine folder with no pages is listed as "to come".
HTML pages carry {{folio}} where the page number goes; build.py fills it in.
PDF pages get their page number stamped over the old one.
The contents page (00-front/contents.html) is regenerated on every build.

Needs: google-chrome (or chromium), poppler-utils, python packages pypdf, reportlab, Pillow.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from html import escape
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
OUT = ROOT / "Matts_Cookbook.pdf"
A4 = (594.96, 841.92)


def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(c):
            return c
    sys.exit("build.py needs google-chrome or chromium on the PATH")


def render_html(src: Path, folio: int, out: Path):
    """Render one HTML page to a one-page PDF, with its folio filled in."""
    html = src.read_text(encoding="utf-8").replace("{{folio}}", str(folio))
    # {{folio+N}} names the page N pages later, for cross-references within a section
    html = re.sub(r"\{\{folio\+(\d+)\}\}", lambda m: str(folio + int(m.group(1))), html)
    tmp = src.with_name(f".render-{src.name}")   # same folder, so relative links work
    tmp.write_text(html, encoding="utf-8")
    try:
        subprocess.run([chrome(), "--headless", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={out}", tmp.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        tmp.unlink(missing_ok=True)
    n = len(PdfReader(out).pages)
    if n != 1:
        sys.exit(f"{src.relative_to(ROOT)} renders to {n} pages; each page file must fill exactly one page")


def page_colour(pdf: Path):
    """Background colour just left of the folio, so the old number can be covered."""
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "72", "-x", "505", "-y", "800", "-W", "8", "-H", "8",
                        "-png", str(pdf), f"{d}/c"], check=True)
        from PIL import Image
        png = next(Path(d).glob("c*.png"))
        r, g, b = Image.open(png).convert("RGB").getpixel((4, 4))
    return r / 255, g / 255, b / 255


def stamp_folio(src: Path, folio: int, out: Path):
    """Copy a finished PDF page, replacing its page number."""
    font = "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Regular.ttf"
    if "Crimson" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("Crimson", font))
    overlay = out.with_suffix(".stamp.pdf")
    c = canvas.Canvas(str(overlay), pagesize=A4)
    c.setFillColorRGB(*page_colour(src))
    c.rect(512, 29, 30, 19, stroke=0, fill=1)
    c.setFillColorRGB(0.1647, 0.1451, 0.1333)
    c.setFont("Crimson", 10)
    c.drawRightString(538.58, 35.67, str(folio))
    c.save()
    page = PdfReader(src).pages[0]
    page.merge_page(PdfReader(overlay).pages[0])
    w = PdfWriter(); w.add_page(page); w.write(out)
    overlay.unlink()


def load_book():
    book = json.loads((ROOT / "book.json").read_text(encoding="utf-8"))
    for part in book["parts"]:
        part["cuisines"] = []
        for folder in part["folders"]:
            meta = json.loads((ROOT / folder / "cuisine.json").read_text(encoding="utf-8"))
            meta["folder"] = folder
            part["cuisines"].append(meta)
    return book


def number_pages(book):
    """Page 1 is the cover, page 2 the contents; then every cuisine page in order."""
    n = 2
    for part in book["parts"]:
        for c in part["cuisines"]:
            for p in c["pages"]:
                n += 1
                p["folio"] = n
    return n


def zh(text, lang):
    cls = "zh-hk" if lang == "hk" else "zh"
    return f' <span class="{cls}">{escape(text)}</span>' if text else ""


def write_contents(book):
    rows = []
    for part in book["parts"]:
        rows.append(f'<div class="part">{escape(part["label"])}{zh(part.get("zh"), None)}</div>')
        for c in part["cuisines"]:
            if c["pages"]:
                rows.append(f'<div class="row on"><span class="g zh">{escape(c["glyph"])}</span>'
                            f'<span class="nm">{escape(c["name"])}</span><span class="st">{escape(c["style"])}</span>'
                            f'<span class="pg">{c["pages"][0]["folio"]}</span></div>')
                subs = [p for p in c["pages"] if p.get("toc")]
                if subs:
                    rows.append('<div class="subs">' + "".join(
                        f'<div class="sub"><span>{escape(p["toc"])}{zh(p.get("zh"), p.get("zh_lang"))}</span>'
                        f'<span class="pg">{p["folio"]}</span></div>' for p in subs) + "</div>")
        # cuisines with no pages yet share one line at the end of their part
        waiting = [f'<span class="zh">{escape(c["glyph"])}</span> {escape(c["name"])}'
                   for c in part["cuisines"] if not c["pages"]]
        if part.get("further"):
            waiting.append(f'{escape(part["further"]["name"])}: {escape(part["further"]["style"])}')
        if waiting:
            rows.append(f'<div class="row off wait"><span class="g">·</span><span class="nm">{" · ".join(waiting)}</span>'
                        f'<span class="pg tc">to come</span></div>')
    html = (ROOT / "shared" / "contents-template.html").read_text(encoding="utf-8")
    html = html.replace("{{rows}}", "\n".join(rows)).replace("{{note}}", escape(book["note"]))
    (ROOT / "00-front" / "contents.html").write_text(html, encoding="utf-8")


def build_section(book, folder):
    """Render one cuisine's pages, with their book page numbers, into <folder>/<Name>.pdf."""
    cuisine = next((c for part in book["parts"] for c in part["cuisines"] if c["folder"] == folder), None)
    if cuisine is None:
        sys.exit(f"{folder} is not listed in book.json")
    if not cuisine["pages"]:
        sys.exit(f"{folder} has no pages yet")
    with tempfile.TemporaryDirectory() as d:
        w = PdfWriter()
        for p in cuisine["pages"]:
            src = ROOT / folder / p["file"]
            out = Path(d) / f'{p["folio"]:03d}.pdf'
            (render_html if src.suffix == ".html" else stamp_folio)(src, p["folio"], out)
            w.add_page(PdfReader(out).pages[0])
            print(f'{p["folio"]:>3}  {folder}/{p["file"]}')
        w.add_metadata({"/Title": f'{book["title"]}: {cuisine["name"]}', "/Author": book["author"]})
        dest = ROOT / folder / f'{cuisine["name"].replace(" ", "-")}.pdf'
        w.write(dest)
    print(f'{dest.relative_to(ROOT)}: {len(cuisine["pages"])} pages')


def main():
    keep = "--keep" in sys.argv
    book = load_book()
    total = number_pages(book)
    if "--section" in sys.argv:
        build_section(book, sys.argv[sys.argv.index("--section") + 1].rstrip("/"))
        return
    if "--sections" in sys.argv:
        for part in book["parts"]:
            for c in part["cuisines"]:
                if c["pages"]:
                    build_section(book, c["folder"])
        return
    write_contents(book)
    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir()

    sheets = [ROOT / book["cover"]]
    out = BUILD / "002-contents.pdf"
    render_html(ROOT / "00-front" / "contents.html", 2, out)
    sheets.append(out)
    for part in book["parts"]:
        for c in part["cuisines"]:
            for p in c["pages"]:
                src = ROOT / c["folder"] / p["file"]
                out = BUILD / f'{p["folio"]:03d}-{c["folder"]}-{src.stem}.pdf'
                if src.suffix == ".html":
                    render_html(src, p["folio"], out)
                else:
                    stamp_folio(src, p["folio"], out)
                sheets.append(out)
                print(f'{p["folio"]:>3}  {c["folder"]}/{p["file"]}')

    w = PdfWriter()
    for s in sheets:
        w.add_page(PdfReader(s).pages[0])
    w.add_metadata({"/Title": book["title"], "/Author": book["author"]})
    w.write(OUT)
    if not keep:
        shutil.rmtree(BUILD)
    print(f"{OUT.name}: {total} pages")


if __name__ == "__main__":
    main()
