"""Render only the Fry appendix at a given budget and report true content fill.

The book's own whitespace check was measuring the running footer, which sits at
the foot of every page, so it reported every page as full.  This measures ink in
the content band only (10.5% to 92.5% of page height).
"""
import re, subprocess, glob, os, sys, asyncio
import numpy as np
from PIL import Image
import build

BAND = (0.105, 0.925)

async def _pdf(html_path, pdf_path):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox"])
        pg = await b.new_page()
        await pg.goto("file://" + html_path)
        await pg.wait_for_timeout(500)
        await pg.pdf(path=pdf_path, format="A4", print_background=True,
                     margin={"top":"0","bottom":"0","left":"0","right":"0"})
        await b.close()

def fills_of(pdf_path, prefix):
    for f in glob.glob(prefix + '-*.png'):
        os.remove(f)
    subprocess.run(['pdftoppm','-r','40','-gray','-png',pdf_path,prefix],
                   capture_output=True)
    out=[]
    for f in sorted(glob.glob(prefix+'-*.png'),
                    key=lambda p:int(re.search(r'-(\d+)\.png',p).group(1))):
        a=np.array(Image.open(f)); H=a.shape[0]
        band=a[int(H*BAND[0]):int(H*BAND[1])]
        ink=np.where((band<200).any(axis=1))[0]
        out.append(0.0 if len(ink)==0 else (ink.max()+1)/band.shape[0])
    return out

def measure(budget):
    build.STARS_PER_PAGE_BUDGET = budget
    doc = build.build_html()
    css = re.search(r'<style>(.*?)</style>', doc, re.S).group(1)
    pages = build.fry_pages()
    open('/tmp/fry.html','w',encoding='utf-8').write(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style>"
        f"</head><body>{''.join(pages)}</body></html>")
    asyncio.run(_pdf('/tmp/fry.html','/tmp/fry.pdf'))
    f = fills_of('/tmp/fry.pdf','/tmp/fry')
    return len(pages), f

if __name__ == "__main__":
    for b in [int(x) for x in sys.argv[1:]] or [2500]:
        n, f = measure(b)
        over = sum(1 for x in f if x > 0.995)
        print(f"budget {b:5d} -> {n:2d} pages | fill min {min(f):.0%} mean "
              f"{sum(f)/len(f):.0%} | at-or-over limit: {over}")
