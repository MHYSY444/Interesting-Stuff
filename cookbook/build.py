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
The contents pages (00-front/contents-N.html, one per part) and the index
(99-back/index.html) are regenerated on every build.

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
    """Page 1 is the cover; one contents page per part; then the front pages,
    every cuisine page in order, and the index."""
    n = 1
    book["contents_folios"] = []
    for _ in book["parts"]:
        n += 1
        book["contents_folios"].append(n)
    book["front_pages"] = []
    for f in book.get("front", []):
        n += 1
        book["front_pages"].append({"file": f, "folio": n})
    for part in book["parts"]:
        part["intro_pages"] = []
        for f in part.get("intro", []):
            n += 1
            part["intro_pages"].append({"file": f, "folio": n})
        for c in part["cuisines"]:
            for p in c["pages"]:
                n += 1
                p["folio"] = n
    book["back_pages"] = []
    for f in book.get("back", []):
        n += 1
        book["back_pages"].append({"file": f, "folio": n})
    n += 1
    book["index_folio"] = n
    return n


def zh(text, lang):
    cls = "zh-hk" if lang == "hk" else "zh"
    return f' <span class="{cls}">{escape(text)}</span>' if text else ""


def page_title(rel):
    return re.search(r"<title>(.*?)</title>", (ROOT / rel).read_text(encoding="utf-8")).group(1)


def contents_pages(book):
    """One contents page per part, written to 00-front/contents-N.html."""
    tmpl = (ROOT / "shared" / "contents-template.html").read_text(encoding="utf-8")
    files = []
    last = len(book["parts"]) - 1
    for k, part in enumerate(book["parts"]):
        rows = []
        if k == 0:
            for fp in book["front_pages"]:
                title = re.search(r"<title>(.*?)</title>", (ROOT / fp["file"]).read_text(encoding="utf-8")).group(1)
                rows.append(f'<div class="row on solo"><span class="g">·</span><span class="nm">{title}</span>'
                            f'<span class="pg">{fp["folio"]}</span></div>')
        rows.append(f'<div class="part">{escape(part["label"])}{zh(part.get("zh"), None)}</div>')
        for ip in part["intro_pages"]:
            rows.append(f'<div class="row on solo"><span class="g">·</span><span class="nm">{page_title(ip["file"])}</span>'
                        f'<span class="pg">{ip["folio"]}</span></div>')
        for c in part["cuisines"]:
            if c["pages"]:
                rows.append(f'<div class="row on"><span class="g zh">{escape(c["glyph"])}</span>'
                            f'<span class="nm">{escape(c["name"])}</span><span class="st">{escape(c["style"])}</span>'
                            f'<span class="pg">{c["pages"][0]["folio"]}</span></div>')
                items = []
                for p in c["pages"]:
                    h = p.get("head")
                    if h:       # a dish heading that groups the pages after it
                        items.append(f'<div class="sub hd"><span>{escape(h["toc"])}{zh(h.get("zh"), h.get("zh_lang"))}</span>'
                                     f'<span class="pg">{p["folio"]}</span></div>')
                    if p.get("toc"):
                        label = p.get("toc_short", p["toc"])
                        cls = "sub in" if p.get("grp") else "sub hd"
                        z = "" if p.get("toc_short") else zh(p.get("zh"), p.get("zh_lang"))
                        items.append(f'<div class="{cls}"><span>{escape(label)}{z}</span>'
                                     f'<span class="pg">{p["folio"]}</span></div>')
                if items:
                    rows.append('<div class="subs">' + "".join(items) + "</div>")
        waiting = [f'<span class="zh">{escape(c["glyph"])}</span> {escape(c["name"])}'
                   for c in part["cuisines"] if not c["pages"]]
        if part.get("further"):
            waiting.append(f'{escape(part["further"]["name"])}: {escape(part["further"]["style"])}')
        if waiting:
            rows.append(f'<div class="row off wait"><span class="g">·</span><span class="nm">{" · ".join(waiting)}</span>'
                        f'<span class="pg tc">to come</span></div>')
        if k == last:
            for bp in book["back_pages"]:
                t = page_title(bp["file"])
                if "continued" not in t:
                    rows.append(f'<div class="row on solo" style="margin-top:6mm"><span class="g">·</span><span class="nm">{t}</span>'
                                f'<span class="pg">{bp["folio"]}</span></div>')
            rows.append(f'<div class="row on solo"><span class="g">·</span><span class="nm">Index</span>'
                        f'<span class="pg">{book["index_folio"]}</span></div>')
        html = tmpl.replace("{{rows}}", "\n".join(rows))
        html = html.replace("{{note}}", escape(book["note"]) if k == last else "")
        html = html.replace("{{title}}", "What’s cooking" if k == 0 else "What’s cooking, continued")
        entries = html.count('class="sub') + html.count('class="row')
        if entries < 24:        # a short part spreads out rather than leave half a page empty
            html = html.replace('<section class="page toc">', '<section class="page toc roomy">')
        elif entries > 30:      # a long part packs tighter so it stays on one page
            html = html.replace('<section class="page toc">', '<section class="page toc dense">')
        out = ROOT / "00-front" / f"contents-{k + 1}.html"
        out.write_text(html, encoding="utf-8")
        files.append((out, book["contents_folios"][k]))
    return files


def sort_key(t):
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"^(the|a)\s+", "", t, flags=re.I).lower()


def write_index(book):
    """Alphabetical index of dishes and features, and of the basic-technique boxes."""
    dishes, techniques = [], []
    for part in book["parts"]:
        for c in part["cuisines"]:
            if not c["pages"]:
                continue
            dishes.append((c["name"], f'{c["name"]}, cuisine', c["pages"][0]["folio"]))
            for p in c["pages"]:
                if p.get("toc"):
                    dishes.append((p["toc"], f'{escape(p["toc"])}{zh(p.get("zh"), p.get("zh_lang"))}', p["folio"]))
                src = ROOT / c["folder"] / p["file"]
                if src.suffix == ".html":
                    for m in re.finditer(r'<div class="sect">Basic technique: (.*?)</div>', src.read_text(encoding="utf-8")):
                        techniques.append((m.group(1), m.group(1)[0].upper() + m.group(1)[1:], p["folio"]))
    dishes.sort(key=lambda x: sort_key(x[0]))
    techniques.sort(key=lambda x: sort_key(x[0]))
    d = "".join(f'<div class="ix"><span>{h}</span><span class="pg">{n}</span></div>' for _, h, n in dishes)
    t = "".join(f'<div class="ix"><span>{h}</span><span class="pg">{n}</span></div>' for _, h, n in techniques)
    html = (ROOT / "shared" / "index-template.html").read_text(encoding="utf-8")
    html = html.replace("{{dishes}}", d).replace("{{techniques}}", t)
    out = ROOT / "99-back" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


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
    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir()

    sheets = [ROOT / book["cover"]]
    for src, folio in contents_pages(book):
        out = BUILD / f"{folio:03d}-contents.pdf"
        render_html(src, folio, out)
        sheets.append(out)
    for fp in book["front_pages"]:
        out = BUILD / f'{fp["folio"]:03d}-front.pdf'
        render_html(ROOT / fp["file"], fp["folio"], out)
        sheets.append(out)
    for part in book["parts"]:
        for ip in part["intro_pages"]:
            out = BUILD / f'{ip["folio"]:03d}-intro.pdf'
            render_html(ROOT / ip["file"], ip["folio"], out)
            sheets.append(out)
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
    for bp in book["back_pages"]:
        out = BUILD / f'{bp["folio"]:03d}-back.pdf'
        render_html(ROOT / bp["file"], bp["folio"], out)
        sheets.append(out)
    out = BUILD / f'{book["index_folio"]:03d}-index.pdf'
    render_html(write_index(book), book["index_folio"], out)
    sheets.append(out)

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
