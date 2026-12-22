# Matt's Cookbook

Recipes from the eight great cuisines of China, and beyond. The finished book is
[`Matts_Cookbook.pdf`](Matts_Cookbook.pdf).

## Layout

Each cuisine has its own folder, so recipes can be added or revised one at a time:

```
book.json                   order of the parts and folders; part intros; back pages; contents note
00-front/                   cover.pdf; contents-N.html (generated)
00-china/                   the introduction to part one
01-shandong/ … 08-anhui/   the eight great cuisines of China (part one; Hainan is in Guangdong)
21-southeast-asia/ … 25-sandwiches-salads/   other kitchens (part two)
99-back/                    glossary-1.html, glossary-2.html; index.html (generated)
shared/                     book.css and the contents and index templates
build.py                    assembles the PDFs
```

Inside a cuisine folder, `cuisine.json` gives the cuisine's glyph, name and style, and lists
its pages in order. Each page is one A4 sheet: an HTML file styled by `shared/book.css`
(a finished single-page PDF also works). Pictures go in the folder's `img/`; every picture in
the book is either the author's own photograph or a drawing made for the book.
A folder whose `pages` list is empty appears in the contents as "to come".

```json
{
  "glyph": "粤", "name": "Guangdong", "style": "Yue cuisine",
  "pages": [
    {"file": "00-opener.html"},
    {"file": "02-tomato-egg-beef-rice.html", "toc": "Tomato, egg and beef on rice",
     "zh": "番茄炒蛋牛肉飯", "zh_lang": "hk"}
  ]
}
```

The first page is the cuisine's opener and takes the cuisine's line in the contents;
later pages appear under it with their `toc` title and optional Chinese name
(`zh_lang: "hk"` sets it in traditional characters). A dish that runs to
several pages is grouped: its first page carries `"head": {"toc": …, "zh": …}`,
which prints the dish as a bold heading, and every page in the group has
`"grp": true` so it is indented beneath it; `toc_short` (e.g. "The recipe")
replaces the `toc` title in the contents only. Ungrouped dishes print bold.
A box headed
`Basic technique: …` on any page is picked up by the index.

## House style

- Singapore and Australian English: spring onion, coriander, prawns, cornflour, wombok,
  cling wrap, baking paper, mince, chilli. Metric quantities; the glossary covers the
  20 ml Australian tablespoon and fan-forced ovens.
- Every recipe page has the same parts in the same order: kicker, title and Chinese or
  original name, lede, four facts (serves, prep, cook, serve with), ingredients, method,
  one box, and a source line: "Adapted from …" for a recipe taken from one source,
  "A traditional recipe in the … style" otherwise.
- Every recipe serves two as a main dish ("2 as a main"); components such as the wonton
  broth, wontons and skins make enough for two main-course bowls.
- Body text 11 pt; nothing on a page smaller than 10 pt except captions, footers and sources.
- No page leaves more than about a fifth of itself empty.

## Adding a recipe

1. Copy a recipe page in the same or another folder (for example
   `03-guangdong/02-tomato-egg-beef-rice.html`) and rewrite it. Leave `{{folio}}` in the footer.
2. Add the file to the folder's `cuisine.json`.
3. For a new cuisine, make a folder with an opener page and add it to `book.json`.

## Building the PDF

```
python3 build.py
```

The build numbers every page, regenerates the contents page, renders the HTML pages with
headless Chrome, restamps the page numbers on the PDF pages, and writes
`Matts_Cookbook.pdf`. It stops if any HTML page runs to more than one sheet.
To render one cuisine on its own, numbered as its pages are in the book:

```
python3 build.py --section 23-tex-mex     # writes 23-tex-mex/Tex-Mex.pdf
python3 build.py --sections               # one PDF in every cuisine folder that has pages
```

A folder's `original/` holds source recipes as they were first written; they are not part of the book.

It needs `google-chrome` (or `chromium`), `poppler-utils`, and the Python packages
`pypdf`, `reportlab` and `Pillow`, with the Crimson Text, Lora, Inter and Noto Serif CJK fonts installed.
