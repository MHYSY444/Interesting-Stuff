#!/bin/sh
# Rebuilds the book. Run from this directory; needs pdflatex, makeindex and python3.
cd "$(dirname "$0")"
python3 mksnip.py
for i in 1 2 3; do pdflatex -interaction=batchmode book.tex >/dev/null; makeindex -q book.idx 2>/dev/null; done
pdflatex -interaction=batchmode book.tex >/dev/null
echo "book.pdf: $(pdfinfo book.pdf | awk '/Pages/{print $2}') pages"
