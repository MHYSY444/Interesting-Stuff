#!/usr/bin/env python3
"""Build the venom LD50 atlas: one A4 page per snake.

    python3 build.py           # writes venom-ld50.html and venom-ld50.pdf
"""
import asyncio
import subprocess
import sys
from pathlib import Path

from species import SPECIES as _SPECIES_RAW, REFERENCES
from species_extra import TIGER_GROUP, NEW_ENTRIES, CASES, STUDIES, EXTENSION
from human import HUMAN
from ledger import LEDGER
from jars import JARS_NOTE
from annot import ANNOT
from fry import FRY, BOOKS
from derive import DERIVED, K, CLASSES, SP, BODY_KG, DELIVERY_FRACTION

# The four Notechis forms the 1979 series resolved separately are merged into one
# entry (TIGER_GROUP, which carries its own second page), and the three next
# species on that series fill the list back out to twenty.
_RETIRED = {"Mainland tiger snake", "Reevesby Island tiger snake",
            "Western tiger snake", "Chappell Island tiger snake",
            # the Central Ranges taipan is now carried on the inland taipan's entry
            "Central Ranges taipan"}

# New murine order, by subcutaneous saline figure across the merged list.
_MURINE_ORDER = [
    "Inland taipan", "Dubois' sea snake", "Eastern brown snake",
    "Yellow-bellied sea snake", "Peron's sea snake", "Many-banded krait",
    "Coastal taipan", "Malayan krait", "Black-banded sea krait",
    "Beaked sea snake", "Tiger snakes", "Russell's viper", "Monocled cobra",
    "Black mamba", "Common krait", "Common death adder", "Cape cobra",
    "Gwardar", "Lowland copperhead", "Indian cobra", "Dugite",
    "Rough-scaled snake", "King cobra", "Spotted black snake", "Mulga snake",
    "Collett's snake", "Banded krait", "Red-bellied black snake",
    "Saw-scaled viper", "Eastern diamondback rattlesnake",
]


def _compose_species():
    pool = [s for s in _SPECIES_RAW if s["name"] not in _RETIRED]
    pool += [TIGER_GROUP] + list(NEW_ENTRIES) + list(EXTENSION)
    by_name = {s["name"]: s for s in pool}
    missing = [n for n in _MURINE_ORDER if n not in by_name]
    if missing:
        raise SystemExit(f"species missing from pool: {missing}")
    out = []
    for i, n in enumerate(_MURINE_ORDER, start=1):
        s = dict(by_name[n])
        s["rank"] = i
        # a species' own further pages, then its case record if one is written
        extra = list(s.get("extra", []))
        if n in CASES:
            extra.append(CASES[n])
        extra.extend(STUDIES.get(n, []))
        s["extra"] = extra
        out.append(s)
    return out


SPECIES = _compose_species()
from essays import MECHANISM_PAGES, FALSE_FATALITY_PAGES, ESSAY_REFERENCES
from coralsnakes import CORAL_PAGES, CORAL_REFERENCES

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "snake-myths-busted.html"
PDF = ROOT / "snake-myths-busted.pdf"

TITLE = "snake myths - busted"
SUBTITLE = "Two things everyone knows about venomous snakes, and why neither is true"
BYLINE = "Matt Henricksen and Claude Opus 5.0"
DATED = "December 2026"

ARROW = "\u2192"

CSS = """
@page { size: A4; margin: 0; }
:root {
  --ink: #1A1410; --ink2: #3A2E24; --muted: #6B5D50; --rule: #DED6CA; --paper: #FBF9F5;
  --moss: #4A6B4F; --moss-l: #E8EFE7; --rust: #A6442E; --rust-l: #F6E6E0;
  --ochre: #B8862F; --ochre-l: #F7EEDA; --slate: #44586B; --slate-l: #E6EDF2;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Inter", "DejaVu Sans", sans-serif; color: var(--ink); font-size: 11.4pt;
       line-height: 1.56; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; background: var(--paper);
        padding: 20mm 18mm 18mm 18mm; page-break-after: always; break-after: page; }
.page:last-child { page-break-after: auto; break-after: auto; }
.page::after { content: "SPECULATIVE"; position: absolute; left: 50%; top: 50%;
               transform: translate(-50%, -50%) rotate(-32deg); white-space: nowrap;
               font-family: "Inter", "DejaVu Sans", sans-serif; font-weight: 800;
               font-size: 62pt; letter-spacing: .12em; color: #C62828; opacity: .13;
               mix-blend-mode: multiply; pointer-events: none; z-index: 5; }
.run { position: absolute; top: 8mm; left: 18mm; right: 18mm; display: flex;
       justify-content: space-between; font-size: 6.8pt; letter-spacing: .14em;
       text-transform: uppercase; color: var(--muted); }
.run b { color: var(--ink); font-weight: 600; }
.foot { position: absolute; bottom: 8mm; left: 18mm; right: 18mm; display: flex;
        justify-content: space-between; font-size: 6.8pt; color: var(--muted);
        border-top: 0.5pt solid var(--rule); padding-top: 2mm; }
.foot .pn { font-weight: 700; color: var(--ink); font-size: 8.2pt; }
body { counter-reset: pg; } .page { counter-increment: pg; }
.foot .pn::after { content: counter(pg); }
h1, h2, h3, h4 { font-family: "Inter", "DejaVu Sans", sans-serif; margin: 0; color: var(--ink); }
h1 { font-size: 44pt; line-height: 1.02; font-weight: 800; letter-spacing: -0.025em; }
h2 { font-size: 26.5pt; line-height: 1.06; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 1mm; }
h3 { font-size: 10.9pt; font-weight: 700; margin: 4.1mm 0 1.5mm; letter-spacing: .01em; break-after: avoid; }
h4 { font-size: 10.4pt; font-weight: 700; margin: 0 0 1mm; }
p { margin: 0 0 2.6mm; }
.kicker { font-size: 7.8pt; letter-spacing: .18em; text-transform: uppercase; font-weight: 600;
          color: var(--moss); margin: 0 0 2mm; }
.binom { font-style: italic; font-size: 12pt; color: var(--ink2); margin: 0 0 1mm; font-weight: 500; }
.meta { font-size: 8.8pt; color: var(--muted); margin: 0 0 4mm; }
.small { font-size: 9.5pt; line-height: 1.48; }
.tiny { font-size: 7.8pt; line-height: 1.38; color: var(--muted); }
.cap { font-size: 7.6pt; line-height: 1.4; color: var(--muted); }
.rule { border: 0; border-top: 0.5pt solid var(--rule); margin: 4mm 0; }

.strip { display: grid; grid-template-columns: 1fr auto; gap: 4mm; align-items: start;
         background: #fff; border: 0.5pt solid var(--rule); border-radius: 2mm;
         padding: 3.2mm 4mm; margin: 0 0 4mm; }
.strip table { border-collapse: collapse; width: 100%; }
.strip td { font-size: 9.6pt; padding: 0.65mm 0; vertical-align: baseline; }
.strip td.lbl { color: var(--muted); padding-right: 4mm; white-space: nowrap; }
.strip td.val { font-weight: 700; white-space: nowrap; }
.strip td.src { color: var(--muted); font-size: 8.2pt; padding-left: 2mm; }

.verdict { border-radius: 2mm; padding: 2.6mm 3.4mm; min-width: 44mm; text-align: center; }
.verdict .dir { font-size: 13.2pt; font-weight: 800; letter-spacing: -0.01em; line-height: 1.1; }
.verdict .shift { font-size: 8.4pt; margin-top: 1mm; line-height: 1.3; }
.v-up { background: var(--rust-l); border: 0.5pt solid #E3BDB1; }
.v-up .dir { color: var(--rust); }
.v-down { background: var(--slate-l); border: 0.5pt solid #BFD0DD; }
.v-down .dir { color: var(--slate); }
.v-hold { background: var(--moss-l); border: 0.5pt solid #C3D5C1; }
.v-hold .dir { color: var(--moss); }

.cols2 { column-count: 2; column-gap: 7.5mm; }
.cols2 h3:first-child { margin-top: 0; }
ul.pts { list-style: none; padding: 0; margin: 1mm 0 0; }
ul.pts li { position: relative; padding-left: 5.4mm; margin-bottom: 1.9mm; font-size: 9.5pt;
            line-height: 1.45; break-inside: avoid; }
ul.pts li::before { content: "\\2192"; position: absolute; left: 0; top: 0; color: var(--moss);
                    font-weight: 700; }
.fry { break-inside: avoid; margin-bottom: 3.1mm; }
.fryhead { display: flex; justify-content: space-between; align-items: baseline;
           border-bottom: 0.3pt solid #c9c2b4; padding-bottom: 0.5mm; margin-bottom: 0.9mm; }
.pips { letter-spacing: 0.3pt; font-size: 7.4pt; line-height: 1; }
.pip { color: #cfc8ba; }
.pip.on { color: #8a6a2f; }
.fryyear { font-size: 7pt; color: #7a7466; font-variant-numeric: tabular-nums; }
.frycite { font-size: 7.1pt; line-height: 1.26; margin: 0 0 0.9mm 0; color: #2b2b2b; }
.rubric { display: block; font-weight: 400; font-style: italic; font-size: 7pt;
          color: #6f6a5e;}
.refs { font-size: 9.2pt; line-height: 1.45; }
.pagerefs { position: absolute; left: 18mm; right: 18mm; bottom: 13.5mm;
            border-top: 0.5pt solid var(--rule); padding-top: 1.6mm;
            font-size: 6.9pt; line-height: 1.32; color: var(--muted);
            column-count: 2; column-gap: 7.5mm; }
.pagerefs div { break-inside: avoid; margin-bottom: 1mm; }
.pagerefs b { color: var(--ink2); font-weight: 700; }
.chead { break-inside: avoid; margin-bottom: 1.6mm; margin-top: 4mm; }
.chead:first-child { margin-top: 0; }
.ci { break-inside: avoid; }
.csec { font-size: 7.4pt; letter-spacing: .25em; text-transform: uppercase; color: var(--muted);
        font-weight: 700; margin: 3mm 0 2mm; padding-bottom: 1mm;
        border-bottom: 0.5pt solid var(--rule); break-inside: avoid; }
.csec:first-child { margin-top: 0; }
.cnum { font-size: 7pt; letter-spacing: .18em; text-transform: uppercase; color: var(--moss);
        font-weight: 600; }
.cname { font-size: 13pt; font-weight: 800; letter-spacing: -0.01em; margin: 0.5mm 0 0.6mm; }
.cpn { font-size: 7.6pt; color: var(--muted); font-variant-numeric: tabular-nums;
  margin-bottom: 2mm; }
.cbox { break-inside: avoid; border: 0.5pt solid var(--rule); border-left: 1.8pt solid var(--moss);
  background: #FAF8F3; padding: 2.6mm 3.2mm 2.4mm; margin: 0 0 3.4mm; }
.cboxlab { font: 600 6.6pt/1 "Inter", sans-serif; letter-spacing: .22em; text-transform: uppercase;
  color: var(--moss); margin-bottom: 1.8mm; }
.cbox p { margin: 0; font-size: 8.6pt; line-height: 1.5; }
.cbox .pn { color: var(--muted); font-variant-numeric: tabular-nums; font-size: 7.8pt; }
.cdot { color: #B9AE9E; }
.cspec { break-inside: avoid; margin-bottom: 2.7mm; }
.cspechead { display: flex; justify-content: space-between; gap: 3mm; align-items: baseline;
  font-size: 11.2pt; font-weight: 700; letter-spacing: -0.005em; }
.cspechead .pn { font-size: 8.4pt; font-weight: 400; color: var(--muted);
  font-variant-numeric: tabular-nums; }
.csub { font-size: 8.3pt; line-height: 1.45; color: var(--muted); margin-top: 0.6mm;
  padding-left: 2.8mm; }
.csub .pn { font-variant-numeric: tabular-nums; }
.ci { display: flex; justify-content: space-between; gap: 3mm; font-size: 8.6pt;
      line-height: 1.5; border-bottom: 0.25pt dotted var(--rule); padding-bottom: 0.4mm;
      margin-bottom: 0.9mm; }
.ci .pn { color: var(--muted); font-variant-numeric: tabular-nums; }
.divider { background: var(--ink); }
/* multiply blend disappears on the dark dividers; screen it back in instead */
.divider::after { mix-blend-mode: screen; color: #FF6B5A; opacity: .16; }
.divider .run, .divider .foot { color: #8899AA; }
.divider .foot { border-top-color: #2A3A4A; }
.divider .foot .pn { color: #E8EDF5; }
.dwrap { display: flex; flex-direction: column; justify-content: center; height: 100%; }
.dnum { font-size: 8pt; letter-spacing: .22em; text-transform: uppercase; color: var(--ochre);
        font-weight: 600; margin-bottom: 4mm; }
.dsec { font-size: 7.4pt; letter-spacing: .25em; text-transform: uppercase; color: #8FA0B0;
        font-weight: 600; margin-bottom: 7mm; }
.dtitle { font-size: 40pt; line-height: 1.04; font-weight: 800; letter-spacing: -0.025em;
          color: #FBF9F5; margin-bottom: 6mm; }
.dblurb { font-size: 12.4pt; line-height: 1.5; color: #C9D4DE; max-width: 140mm;
          margin-bottom: 10mm; }
.dlist { border-top: 0.5pt solid #33465A; padding-top: 4mm; max-width: 150mm; }
.dlist .ci { border-bottom: 0.25pt dotted #33465A; color: #D8E0E8; font-size: 9.6pt;
             padding-bottom: 1.2mm; margin-bottom: 1.6mm; }
.refs div { display: grid; grid-template-columns: 12.5mm 1fr; gap: 1.4mm; margin-bottom: 1.9mm;
            break-inside: avoid; }
.refs .key { font-weight: 700; color: var(--moss); }
table.rank { border-collapse: collapse; width: 100%; font-size: 8.8pt; }
table.rank th { text-align: left; font-size: 6.8pt; letter-spacing: .12em; text-transform: uppercase;
                color: var(--muted); border-bottom: 0.5pt solid var(--rule); padding: 0 2mm 1.4mm 0;
                font-weight: 600; }
table.rank td { padding: 1.15mm 2mm 1.15mm 0; border-bottom: 0.25pt solid var(--rule);
                vertical-align: baseline; }
table.rank td.n { color: var(--muted); width: 8mm; }
table.rank td.sp { font-weight: 600; }
table.rank td.mv { white-space: nowrap; font-weight: 700; }
table.rank.rank2 td { padding: 0.75mm 2mm 0.75mm 0; }
table.rank .bi { font-style: italic; font-weight: 400; color: var(--muted); font-size: 7.2pt; }
.mv-up { color: var(--rust); } .mv-down { color: var(--slate); } .mv-hold { color: var(--moss); }
.note { background: var(--ochre-l); border: 0.5pt solid #E8D5A8; border-radius: 2mm;
        padding: 3mm 3.6mm; margin: 3mm 0; }
.note h4 { color: #8A6420; }
.lede { font-size: 13pt; line-height: 1.46; color: var(--ink2); margin-bottom: 4mm; }
/* Species pages stack as a flex column so the human block and the footnotes
   land at the foot of the page instead of colliding with the absolute refs. */
.sp { display: flex; flex-direction: column; }
/* species pages carry the most prose; tighten just enough that the arrow points
   and the human block both fit above the footnotes */
.sp .small { font-size: 8.55pt; line-height: 1.36; }
.sp ul.pts li { font-size: 8.55pt; line-height: 1.32; margin-bottom: 0.9mm; }
.sp ul.pts { margin-top: 0.6mm; }
.sp .strip { margin-bottom: 2.6mm; padding: 2.4mm 3.2mm; }
.sp h2 { font-size: 23pt; }
.sp .binom { font-size: 11pt; margin-bottom: 0.6mm; }
.sp .meta { font-size: 8.4pt; margin-bottom: 2.8mm; }
.sp .kicker { margin-bottom: 1.4mm; }
.sp .strip td { padding: 0.5mm 0; }
.sp .verdict { padding: 2.2mm 3mm; }
.sp h3 { margin: 2.5mm 0 0.9mm; }
.sp p { margin: 0 0 1.75mm; }
.sp .cols2 { flex: 1 1 auto; min-height: 0; overflow: hidden; }
.sp .hum { flex: 0 0 auto; }
.sp .pagerefs { position: static; left: auto; right: auto; bottom: auto;
                margin-top: 2.2mm; flex: 0 0 auto; }
table.ledger { width: 100%; border-collapse: collapse; margin-top: 2.2mm; font-size: 6.6pt;
  line-height: 1.18; }
table.ledger th { text-align: left; font-size: 6.6pt; letter-spacing: .1em;
  text-transform: uppercase; color: var(--muted); font-weight: 700;
  border-bottom: 0.8pt solid var(--ink); padding: 0 1.2mm 1mm 0; }
table.ledger td { padding: 0.62mm 0.95mm 0.62mm 0; white-space: nowrap; border-bottom: 0.3pt solid var(--rule);
  vertical-align: baseline; }
table.ledger .lr { font-weight: 700; color: var(--ink); width: 6mm; }
table.ledger .lnm { font-weight: 600; white-space: normal; }
table.ledger .lm { color: var(--muted); white-space: nowrap; }
table.ledger .lp { font-variant-numeric: tabular-nums; white-space: nowrap; }
table.ledger .lh { white-space: normal; color: var(--muted); }
table.ledger .up { color: var(--moss); font-weight: 700; }
table.ledger .down { color: var(--rust); font-weight: 700; }
table.ledger .hold { color: var(--muted); }
.stdentry { border-top: 0.5pt solid var(--rule); padding-top: 2.2mm;
  margin-bottom: 3.6mm; break-inside: avoid; }
.stdentry:first-child { border-top: 0.8pt solid var(--ink); }
.stdhead { display: flex; align-items: baseline; gap: 2.6mm;
  flex-wrap: wrap; margin-bottom: 1mm; }
.stdcalc { display: flex; flex-wrap: wrap; gap: 0 3.2mm; margin-bottom: 1.4mm;
  font-size: 7.4pt; color: var(--muted); font-variant-numeric: tabular-nums;
  align-items: baseline; }
.stdcalc b { color: var(--ink); font-weight: 700; }
.stdcalc .stdratio { color: var(--moss); font-weight: 700; }
.stdrank { font-size: 15pt; font-weight: 800; color: var(--moss);
  min-width: 8mm; font-variant-numeric: tabular-nums; }
.stdname { font-size: 12.4pt; font-weight: 800; letter-spacing: -0.01em; }
.stdfig { font-size: 7.6pt; color: var(--muted); font-variant-numeric: tabular-nums; }
.stdmove { font-size: 6.6pt; letter-spacing: .1em; text-transform: uppercase;
  font-weight: 700; padding: 0.5mm 1.8mm; border-radius: 1mm; margin-left: auto; }
.stdmove.up { background: #E7EFE6; color: var(--moss); }
.stdmove.down { background: #FBEBE7; color: var(--rust); }
.stdmove.hold { background: #EFEFEC; color: var(--muted); }
.stdentry .small { font-size: 9pt; line-height: 1.46; margin: 0; }
.wip { display: inline-block; margin-left: 2.5mm; padding: 0.5mm 1.8mm;
  background: var(--rust); color: #fff; border-radius: 1mm; font-size: 6.4pt;
  letter-spacing: .12em; vertical-align: 1px; }
.wipnote { border: 0.5pt solid var(--rust); border-left: 1.8pt solid var(--rust);
  padding: 1.8mm 2.4mm; margin-top: 2.2mm; background: #FDF4F2;
  font-size: 8.2pt; line-height: 1.34; }
.sp .jarnote { border-left: 1.6pt solid var(--moss); padding-left: 2.2mm;
  margin-bottom: 1.8mm; }
.hum { border: 0.5pt solid var(--rule); border-left: 1.4pt solid var(--ochre);
       border-radius: 1.4mm; background: #FFFDF8; padding: 1.6mm 2.4mm; margin-top: 2.2mm; }
.humhead { display: flex; justify-content: space-between; align-items: baseline;
           margin-bottom: 1.1mm; }
.humttl { font-size: 6.9pt; letter-spacing: .16em; text-transform: uppercase;
          font-weight: 700; color: #8A6420; }
.tier { font-size: 6.2pt; letter-spacing: .1em; text-transform: uppercase; font-weight: 700;
        padding: 0.4mm 1.5mm; border-radius: 1mm; }
.t-brk { background: var(--moss-l); color: var(--moss); border: 0.4pt solid #C3D5C1; }
.t-inf { background: var(--ochre-l); color: #8A6420; border: 0.4pt solid #E8D5A8; }
.t-non { background: var(--slate-l); color: var(--slate); border: 0.4pt solid #BFD0DD; }
.hl { font-size: 6.4pt; letter-spacing: .13em; text-transform: uppercase;
      color: var(--muted); font-weight: 700; }
.hn { font-size: 6.6pt; color: var(--muted); font-style: italic; }
.humtxt { font-size: 7.8pt; line-height: 1.32; margin: 0 0 0.8mm; }
.humtxt:last-child { margin-bottom: 0; }
.humtxt b { color: var(--ink); }
.cover { display: flex; flex-direction: column; justify-content: center; height: 100%; }
.cover .sub { font-size: 13pt; color: var(--ink2); margin-top: 5mm; line-height: 1.4;
              max-width: 140mm; }
.cover .by { margin-top: 14mm; font-size: 9.6pt; color: var(--muted); letter-spacing: .04em; }
.cover .count { font-size: 7.4pt; letter-spacing: .2em; text-transform: uppercase;
                color: var(--moss); font-weight: 600; margin-bottom: 6mm; }
"""

# murine rank -> human-adjusted rank. One bijection; every page reads it.
# murine rank -> human-adjusted rank, on the merged twenty.
# Burden: how many people the species kills. This was the book's ordering until
# the question was sharpened, and it is kept because the disagreement between the
# two is the chapter's point.
BURDEN = {
    12:1,  3:2, 15:3, 29:4, 20:5,  6:6, 13:7,  8:8,  7:9, 10:10,
    11:11, 14:12, 23:13,  1:14, 17:15, 30:16, 22:17, 18:18, 25:19, 21:20,
    28:21, 16:22, 27:23, 26:24, 24:25, 19:26,  2:27,  9:28,  4:29,  5:30,
}

# The primary order, and it is now derived rather than judged. Thirty snakes in
# thirty jars; one of them will bite you, the bite is a wet one, and the question
# is which is most likely to kill you. That quantity is lethal doses per bite:
# the dose a wet bite delivers, divided by the human lethal dose derived in
# derive.py. Toxicity and volume trade off against each other, and the published
# ranking reports only the first of them. Generated from DERIVED, not written by
# hand: see derive.py for the calibration.
JARS = {
     1: 1,  2:16,  3:17,  4:21,  5:22,  6:18,  7: 2,  8: 6,  9:24, 10: 9,
    11:11, 12: 8, 13: 4, 14: 3, 15:12, 16:13, 17: 5, 18:25, 19:23, 20: 7,
    21:26, 22:29, 23:10, 24:28, 25:20, 26:30, 27:19, 28:27, 29:15, 30:14,
}
BY_JARS = sorted(JARS.items(), key=lambda kv: kv[1])

# Sources cited across many pages stay in the back matter; the rest sit on their own page.
GENERIC_REFS = {"Bro79", "Wik26", "Sil18", "Sil22", "Isb10"}
REFMAP = None  # filled at build time


def shift_text(murine):
    new = JARS[murine]
    if new == murine:
        return f"Murine rank {murine} unchanged"
    return (f"Murine rank {murine} rises to {new}" if new < murine
            else f"Murine rank {murine} falls to {new}")


def attach_refs(html):
    """Append a footnote-grade reference block for the non-generic keys cited on this page."""
    import re
    keys = []
    for k in re.findall(r"\[([A-Z][a-z]{2}\d{2}[a-z]?)\]", html):
        if k not in GENERIC_REFS and k not in keys:
            keys.append(k)
    if not keys:
        return html
    items = "".join(f"<div><b>[{k}]</b> {REFMAP[k]}</div>" for k in keys if k in REFMAP)
    if not items:
        return html
    return html.replace("</section>", f'<div class="pagerefs">{items}</div></section>')


CHAPTERS = [
    dict(
        section_num=1, section_title="LD50 is not accurate",
        title="Thirty snakes in thirty jars",
        blurb="One of them is going to bite you, and you do not get to choose which. Because "
              "each bites exactly once, how often a species is met in the world cancels out, "
              "and the only question left is what the bite does. Each page keeps the published "
              "murine figure and asks where the species sits once the recipient is a human "
              "being, counting what survivors are left with as well as who dies."),
    dict(
        section_num=2, section_title="False danger",
        title="Wagler's pit viper",
        blurb="The best-documented case of a venom tuned to a mouse in the entire literature. "
              "A toxin selective for the adult mammalian endplate, within that selective for "
              "residues specific to the laboratory mouse, carried by a snake that mostly eats "
              "lizards, birds and frogs."),
    dict(
        section_num=2, section_title="False danger",
        title="New and Old World coral snakes",
        blurb="Coral snake is a description, not a lineage. Two elapid radiations converged on "
              "the banding and only one converged on the venom. The Asian genera, why Calliophis "
              "in particular is nothing like its reputation, and the New World control case."),
]


def chapter_plan():
    """The running order, grouped into three chapters.

    Each chapter has sections, each section is (running-header label, [(page title, render callable)])."""
    def _species_items(seq):
        items = []
        for s in seq:
            items.append((s["name"], (lambda s=s: species_page_with_refs(s))))
            for e in s.get("extra", []):
                items.append((e["title"], (lambda s=s, e=e: species_extra_pages(s)[
                    [x["title"] for x in s["extra"]].index(e["title"])])))
        return items
    epage = lambda e: (lambda: essay_page(e))
    _by_name = {s["name"]: s for s in SPECIES}
    _named = lambda names: [_by_name[n] for n in names]
    # Chapter 1: species pages run in the JARS-rank order, 1 to 20
    by_adj = sorted(SPECIES, key=lambda s: JARS[s["rank"]])
    ch1 = [
        ("The measurement", [
            ("What LD50 measures", method),
            ("The paper the whole list comes from", the_route),
            ("What the assay does in a rat, and in you", four_bloods),
            ("What a species name is hiding", one_name_two_venoms),
            *_std_pages(),
            ("In defence of the list, and against it", standard_list_notes),
            ("What a person is worth in mice", derive_method),
            ("The model predicts more deaths than happen", derive_check),
            ("How often a bite is a bite at all", dry_bite),
            ("What a human figure would have to be built from", human_estimate),
            ("What actually kills people", what_kills),
            ("Why elapids crowd the list and vipers are missing", why_elapids)]),
        ("The top ten", [("Ten snakes, in order", open_top_ten)]
                        + _species_items(_named(TOP_TEN))),
        ("Just outside the ten", [("Dangerous, and not in the ten", open_outside)]
                        + _species_items(_named(OUTSIDE_TEN))),
        ("Potent in a mouse, mild in a person",
                        [("Snakes with low murine LD50s that are not extremely "
                          "dangerous to humans", open_lowld50)]
                        + _species_items(_named(LOW_LD50_MILD))),
        ("Bad reputations that rarely kill", [
            ("The snakes nobody has been killed by", reputation_1),
            ("The model promotes them anyway", reputation_2)]
                        + _species_items(_named(BAD_REPUTATION))),
        ("Too little known to place",
                        [("Four that the record cannot rank", open_unknown)]
                        + _species_items(_named(TOO_LITTLE_KNOWN))),
        ("Mechanisms", [(e["title"], epage(e)) for e in MECHANISM_PAGES]
                        + [("Ours is not the receptor the assay used", the_receptor),
                           ("Trading one paralysis for another", traded_paralysis)]),
        ("The answer", [
            ("Which one do you least want it to be", ledger_page),
            ("Three orderings, one list of snakes", summary)]),
    ]
    # Chapter 2: Wagler's pit viper alone
    ch2 = [
        ("Wagler's pit viper", [(e["title"], epage(e)) for e in FALSE_FATALITY_PAGES]),
    ]
    # Chapter 3: coral snakes
    ch3 = [
        ("Coral snakes", [(e["title"], epage(e)) for e in CORAL_PAGES]),
    ]
    return [(CHAPTERS[0], ch1), (CHAPTERS[1], ch2), (CHAPTERS[2], ch3)]


VERDICT_WORD = {"up": "Understated", "down": "Overstated", "hold": "Holds"}
VERDICT_CLASS = {"up": "v-up", "down": "v-down", "hold": "v-hold"}


def run(left, right):
    return f'<div class="run"><span>{left}</span><span>{right}</span></div>'


def foot(label):
    return (f'<div class="foot"><span>{label}</span>'
            f'<span class="pn"></span></div>')


def cover():
    return f"""<section class="page">
<div class="cover">
  <div class="count">Two myths &middot; the evidence against each</div>
  <h1>{TITLE}</h1>
  <div class="sub">{SUBTITLE}</div>
  <p class="sub" style="font-size:10.4pt; max-width:138mm; margin-top:8mm;">
    Two claims are repeated as fact: that the published rankings of the world's most venomous
    snakes describe how dangerous those snakes are to people, and that the Old World coral snakes
    are uniformly deadly. The first rests on a dose that kills mice; the second on a single
    undocumented death. These pages take each in turn and ask what the evidence actually shows.</p>
  <div class="by">{BYLINE} &middot; {DATED}</div>
</div>
{foot(TITLE)}
</section>"""


def method():
    return attach_refs(f"""<section class="page">
{run('Method', TITLE)}
<p class="kicker">How to read these pages</p>
<h2>What LD<sub>50</sub> measures</h2>
<p class="lede">The figure is the dose, in milligrams of dried venom per kilogram of recipient,
expected to kill half a group of 18&ndash;21 g mice. It is a real measurement of a real property.
It is not a measurement of danger to a human being, and the gap between the two is neither
small nor random.</p>

<div class="cols2">
<h3>Four routes, one ranking</h3>
<p class="small">Mice take the injection five different ways. The published rankings use one of
them. In order from most to least lethal, the routes are intracerebral, intravenous,
intraperitoneal, intramuscular and subcutaneous [Rou24]. The same venom on the same animal
reaches different figures across them because the route decides how much, and how fast, the
toxin gets into the circulation.</p>
<p class="small">The eastern brown snake is the cleanest worked example. Intravenously the
murine LD<sub>50</sub> is about 0.01 mg/kg, intraperitoneally the published figures run around
0.04 mg/kg, and subcutaneously 0.053 mg/kg in saline and 0.041 mg/kg in 0.1% bovine serum
albumin [Wik26, Bro79]. A fivefold spread from the same venom, decided by where the needle went.
For the sharp-nosed pit viper the published subcutaneous figure is 9 to 10 mg/kg against 0.04
intravenously [Wik26] &mdash; a two-hundred-fold spread.</p>

<h3>Which route a bite most resembles</h3>
<p class="small">A real strike deposits venom under the skin and between muscle fibres &mdash;
subcutaneous and intramuscular, with some fraction ending inside connective tissue. Direct
intravenous delivery takes a fang landing inside a vein, which is a matter of luck and is not the
usual case. Fenn, Coulter and Sutherland used subcutaneous dosing in saline for exactly this
reason, as does the toxinology reference literature: subcutaneous is the most applicable to
actual bites [Lod24, Bro79].</p>
<p class="small">The ranking here is the subcutaneous saline column of Broad, Sutherland and
Coulter's 1979 series [Bro79], extended with the sea snake and krait figures that later
compilations added [Wik26]. Where a species has both a saline and a bovine-serum-albumin figure,
the saline one is used, because mixing the columns is how most published lists go wrong.</p>

<h3>Four corrections</h3>
<p class="small"><b>Receptor orthology.</b> Short-chain alpha-neurotoxins bind the rodent muscle
nicotinic receptor with far higher affinity than the human one; long-chain alpha-neurotoxins do
not show the same gap [Sil18]. Venoms whose lethality rests on the short-chain subclass are
scored against the more sensitive receptor.</p>
<p class="small"><b>Plasma substrate specificity.</b> Rodents resist the procoagulant effects
that cause venom-induced consumption coagulopathy in people; reproducing the syndrome in a mouse
needs doses far above a realistic bite [Sil22]. Venoms that kill humans by consuming their
clotting factors are scored almost entirely on their other fractions.</p>
<p class="small"><b>Reversibility.</b> Presynaptic phospholipase neurotoxins destroy the motor
nerve terminal, so antivenom neither prevents nor reverses established paralysis [Pra05, Sil16a].
Postsynaptic blockade is competitive and yields to antivenom and ventilation. A mouse given a
lethal dose of either dies; the assay cannot record that one death was preventable.</p>
<p class="small"><b>Scale and time course.</b> A 70 kg human has hours where a 20 g mouse has
minutes. Rhabdomyolysis, myoglobinuric renal failure, consumptive coagulopathy &mdash; mechanisms
that kill slowly &mdash; are invisible to a 24-hour endpoint, and so is every outcome short of
death.</p>
</div>
{foot('Method')}
</section>""")


CURRENT_PART = [""]


TIER_CLASS = {"Bracketed": "t-brk", "Inferred": "t-inf", "No basis": "t-non"}


def human_block(s):
    h = HUMAN.get(s["name"])
    if not h:
        return ""
    cls = TIER_CLASS.get(h["tier"], "t-non")
    return f"""<div class="hum">
  <div class="humhead">
    <span class="humttl">Speculative human estimate</span>
    <span class="tier {cls}">{h['tier']}</span>
  </div>
  <p class="humtxt"><span class="hl">Circulating figure</span> {h['naive']}
     <span class="hn">(LD<sub>50</sub> &times; 70 kg, not a measurement)</span>
     &nbsp;&middot;&nbsp; <span class="hl">Yield</span> {h['yield_']}</p>
  <p class="humtxt"><b>Record.</b> {h['record']} <b>Supports.</b> {h['bracket']}</p>
</div>"""


def derive_method():
    rows = ""
    for cls, meta in CLASSES.items():
        if not meta.get("anchor"):
            continue
        a = meta["anchor"]; murine = SP[a][0]; hld = SP[a][4]
        rows += (f'<tr><td class="lnm">{meta["desc"]}</td><td>{a}</td>'
                 f'<td class="lp">{murine * BODY_KG:.1f} mg</td>'
                 f'<td class="lp">{hld:g} mg</td>'
                 f'<td class="lp"><b>{K[cls]:.2f}</b></td></tr>')
    import math
    anch = [K[c] for c, m in CLASSES.items() if m.get("anchor")]
    g = math.exp(sum(math.log(x) for x in anch) / len(anch))
    return attach_refs(f"""<section class="page">
{run('Deriving a human figure', CURRENT_PART[0])}
<p class="kicker">The correction factor, measured rather than asserted</p>
<h2>What a person is worth in mice</h2>
<p class="lede">The circulating human figures are the murine dose multiplied by seventy. That
assumes a person is a large mouse. The assumption can be tested, because for six species in
this book the literature gives both a murine figure and an estimated human lethal dose. Divide
one by the other and the correction factor falls out.</p>

<div class="cols2">
<h3>The six anchors</h3>
<table class="ledger">
<thead><tr><th>Mechanism</th><th>Anchor species</th><th>Naive &times;70</th>
<th>Human dose</th><th>k</th></tr></thead>
<tbody>{rows}</tbody></table>
<p class="small" style="margin-top:2mm;">k is the ratio of the published human lethal dose to
the figure obtained by scaling the murine dose to seventy kilograms. A k below one means a
person is more easily killed than the scaling predicts.</p>

<h3>Two results</h3>
<p class="small">The geometric mean of k across the six anchors is <b>{g:.2f}</b>. Taken at
face value that says a human being is about five times more susceptible, milligram for
milligram of body weight, than multiplying the mouse figure suggests. Every circulating
"human lethal dose" built by simple scaling is therefore too large, and in the same direction
for almost every species.</p>
<p class="small">The second result matters more. The six values run from {min(anch):.3f} to
{max(anch):.2f}, a spread of {max(anch)/min(anch):.0f} times. There is no single number that
converts a murine ranking into a human one. A correction factor that varies sixty-fold with
mechanism is not a correction factor; it is a statement that the quantity being corrected was
never measuring the right thing.</p>
<p class="small">The two extremes are both vipers. Russell's viper comes out at
{K['viper_fast']:.2f}, so for that species the naive scaling is very nearly right. The
saw-scaled viper comes out at {K['viper_slow']:.3f}, because its deaths arrive over weeks and
a twenty-four-hour assay cannot see them [Ahm08]. Same family, same kind of venom, same
assay, and a factor of sixty between them.</p>
</div>
{foot('Deriving a human figure')}
</section>""")


def derive_table():
    rows = ""
    for name, d in sorted(DERIVED.items(), key=lambda kv: -kv[1]["ratio"]):
        if d["anchored"]:
            mark, cls_ = "clinical", "t-brk"
        elif not d["borrowed"]:
            mark, cls_ = "anchored k", "t-inf"
        else:
            mark, cls_ = "borrowed k", "t-non"
        rows += (f'<tr><td class="lnm">{name}</td>'
                 f'<td class="lp">{d["murine"]:g}</td>'
                 f'<td class="lp">{d["naive"]:.1f}</td>'
                 f'<td class="lp">{d["k"]:.2f}</td>'
                 f'<td class="lp"><b>{d["hld"]:.2f}</b></td>'
                 f'<td class="lp">{d["delivered"]:.1f}</td>'
                 f'<td class="lp"><b>{d["ratio"]:.1f}</b></td>'
                 f'<td><span class="tier {cls_}">{mark}</span></td></tr>')
    return attach_refs(f"""<section class="page">
{run('The derived figures', CURRENT_PART[0])}
<p class="kicker">Thirty human lethal doses, and what a bite carries</p>
<h2>How many lethal doses are in one bite</h2>
<p class="lede">Human lethal dose is the published clinical figure where one exists, and
otherwise the murine dose scaled to seventy kilograms and multiplied by the correction factor
for that mechanism. Delivered dose is the measured figure where one exists, and otherwise
{int(DELIVERY_FRACTION*100)} per cent of the milking yield, because a defensive bite is not a
milking. The last column is the ratio, and it is the only quantity in this book that is both
about human beings and arithmetically derived rather than judged.</p>
<table class="ledger">
<thead><tr><th>Species</th><th>Murine<br>mg/kg</th><th>Naive<br>&times;70</th><th>k</th>
<th>Human<br>dose mg</th><th>Delivered<br>mg</th><th>LD per<br>bite</th>
<th>Basis</th></tr></thead>
<tbody>{rows}</tbody></table>
<p class="tiny" style="margin-top:2.2mm;">"Clinical" means the human lethal dose is published
for that species [Ahm08, Asp14, Tan15, Wik26h]. "Anchored k" means the correction factor was
calibrated on a species of the same mechanism. "Borrowed k" means it was taken from a related
mechanism and scaled, and those rows carry the least weight. Milking yields are from [She93,
Sut01, Str26, Wik26]; several of the smaller species have no published yield and are
estimated, which is noted on their pages.</p>
{foot('The derived figures')}
</section>""")


def derive_check():
    import re as _re
    from ledger import LEDGER as _L
    def mid(s):
        s = s.replace("%", "").replace("~", "").replace("<", "").strip()
        if "unknown" in s or " of " in s:
            return None
        n = [float(x) for x in _re.findall(r"\d+\.?\d*", s)]
        return sum(n) / len(n) / 100 if n else None
    rows, over = "", []
    for name, d in sorted(DERIVED.items(), key=lambda kv: -kv[1]["ratio"]):
        pc = mid(_L[name][2])
        if pc is None:
            continue
        pm = d["ratio"] ** 2 / (1 + d["ratio"] ** 2)
        over.append(pm / pc)
        if pm / pc < 2.0:
            continue
        rows += (f'<tr><td class="lnm">{name}</td><td class="lp">{pm:.2f}</td>'
                 f'<td class="lp">{pc:.2f}</td><td class="lp"><b>{pm/pc:.1f}&times;</b></td></tr>')
    over.sort()
    med = over[len(over) // 2]
    return attach_refs(f"""<section class="page">
{run('Checking the derivation', CURRENT_PART[0])}
<p class="kicker">Where the arithmetic fails, and why</p>
<h2>The model predicts more deaths than happen</h2>
<p class="lede">A derived figure that is never checked is just a confident one. Turning lethal
doses per bite into a probability of death, and setting that against what the clinical record
says actually happens to untreated people, the model comes out too high in {sum(1 for x in over if x > 1.5)}
of the {len(over)} species where the comparison can be made. The median overshoot is
{med:.1f} times.</p>

<div class="cols2">
<h3>The worst overshoots</h3>
<table class="ledger">
<thead><tr><th>Species</th><th>Model</th><th>Clinical</th><th>Over</th></tr></thead>
<tbody>{rows}</tbody></table>

<h3>Why</h3>
<p class="small">Two reasons, and neither is a rounding error.</p>
<p class="small">The delivered doses in the literature are <i>averages</i>, and the
distribution they average is heavily skewed. A few bites deliver a great deal and most deliver
much less, so the mean bite is not the typical bite. Any calculation that multiplies an average
delivered dose by anything will overstate what happens to the median patient.</p>
<p class="small">More seriously, "estimated human fatal dose" is not defined to a common
standard anywhere in the clinical literature. Some authors mean the smallest dose known to
have killed somebody; others mean a dose at which death is likely. Those differ by a large
factor, and treating a conservative threshold as though it were a median lethal dose inflates
every probability built on it.</p>

<h3>What survives</h3>
<p class="small">The ordering survives better than the absolute numbers. Ranked by lethal
doses per bite, the derivation agrees with the ranking reached independently from the clinical
record at a Spearman correlation of +0.83, and it puts the same three species at the top.</p>
<p class="small">So the honest claim is narrow and worth making anyway: a human lethal dose can
be bounded, it is roughly five times smaller than the circulating scaled figures, the
correction varies sixty-fold with mechanism, and the resulting order of species is reproducible
from two independent directions. What it cannot do is tell you your odds.</p>
</div>
{foot('Checking the derivation')}
</section>""")


PER_STD_PAGE = 4


def standard_list(lo, hi, part, nparts):
    entries = ""
    for s in sorted(SPECIES, key=lambda x: x["rank"])[lo:hi]:
        d = DERIVED[s["name"]]
        new_r = JARS[s["rank"]]
        move = new_r - s["rank"]
        if move == 0:
            badge = '<span class="stdmove hold">holds at ' + str(new_r) + '</span>'
        elif move < 0:
            badge = f'<span class="stdmove up">&uarr; rises to {new_r}</span>'
        else:
            badge = f'<span class="stdmove down">&darr; falls to {new_r}</span>'
        if d["anchored"]:
            basis, bcls = "clinical", "t-brk"
        elif not d["borrowed"]:
            basis, bcls = "anchored k", "t-inf"
        else:
            basis, bcls = "borrowed k", "t-non"
        entries += f"""<div class="stdentry">
<div class="stdhead"><span class="stdrank">{s['rank']}</span>
<span class="stdname">{s['name']}</span>
<span class="stdfig">{d['murine']:g} mg/kg murine</span>{badge}</div>
<div class="stdcalc">
<span><b>{d['naive']:.1f}</b> mg naive &times;70</span>
<span>&times; k <b>{d['k']:.2f}</b></span>
<span>= <b>{d['hld']:.2f}</b> mg human lethal dose</span>
<span>{d['delivered']:.1f} mg delivered</span>
<span class="stdratio">{d['ratio']:.1f} lethal doses a bite</span>
<span class="tier {bcls}">{basis}</span></div>
<p class="small">{ANNOT[s['name']]}</p></div>"""
    if part == 1:
        head = ('<p class="kicker">The ranking as it is usually published</p>\n'
                '<h2>The list this book is arguing with</h2>\n'
                '<p class="lede" style="font-size:10pt;">Ordered by murine subcutaneous LD50, '
                'smallest first, which is how every version of the "most venomous snakes" list '
                'is built. Under each entry is what that position captures, what it misses, and '
                'why the species moves once delivered dose and human mechanism are admitted. '
                'Each entry carries the whole derivation: the murine figure, what it gives when '
                'scaled naively to seventy kilograms, the mechanism correction, the human '
                'lethal dose that falls out, the dose a wet bite delivers, and the ratio of '
                'the last two. None of it appears in any published version of this list.</p>')
    else:
        head = (f'<p class="kicker">The ranking as it is usually published, '
                f'{part} of {nparts}</p>\n<h2>Ranks {lo+1} to {hi}</h2>')
    return attach_refs(f"""<section class="page">
{run('The standard list', CURRENT_PART[0])}
{head}
<div class="stdlist">{entries}</div>
{foot('The standard list')}
</section>""")


def _std_pages():
    n = len(SPECIES)
    nparts = -(-n // PER_STD_PAGE)
    out = []
    for i in range(nparts):
        lo, hi = i * PER_STD_PAGE, min((i + 1) * PER_STD_PAGE, n)
        out.append((f"Ranks {lo+1} to {hi}" if i else "The list this book is arguing with",
                    (lambda lo=lo, hi=hi, pt=i + 1, np=nparts:
                     standard_list(lo, hi, pt, np))))
    return out


def standard_list_notes():
    return attach_refs(f"""<section class="page">
{run('The standard list', CURRENT_PART[0])}
<p class="kicker">What is right and wrong with it</p>
<h2>In defence of the list, and against it</h2>
<p class="lede">The murine ranking is not a hoax and the people who made the measurements were
not careless. It is a good answer to a question almost nobody is asking. Both halves of that
sentence need stating, because a book that only argued one of them would be the mirror image
of the error it is complaining about.</p>

<div class="cols2">
<h3>What it gets right</h3>
<p class="small"><b>It is a real measurement.</b> The figures come from controlled assays with
a stated route, a stated vehicle and a stated endpoint. Nothing else in this field is
measured that carefully, including most of what this book puts in its place.</p>
<p class="small"><b>It is consistent.</b> One protocol applied across many species is what
makes any comparison possible at all. The alternative is thirty clinical literatures of wildly
differing quality, which is exactly what the later chapters have to work with.</p>
<p class="small"><b>It holds encounter rate constant.</b> For the question this book settles
on &mdash; one wet bite, which snake &mdash; that is the right thing to do, and it is why the
murine list is not absurd here even though it is useless for predicting who dies in the
world.</p>
<p class="small"><b>It gets the top roughly right.</b> The taipans come first on the murine
figure and they come first on the derived one. A method that is wrong about everything does
not do that.</p>

<h3>What it gets wrong</h3>
<p class="small"><b>It omits the dose.</b> This is the largest single fault. Potency per
milligram says nothing without the number of milligrams, and the two trade off: the eastern
diamondback is thirtieth on potency and delivers around {DERIVED['Eastern diamondback rattlesnake']['delivered']:.0f}
mg, while the eastern brown is third and delivers about {DERIVED['Eastern brown snake']['delivered']:.0f}
mg [Asp14, Str26]. A list with one of those two columns is not half right.</p>
<p class="small"><b>It measures mice.</b> The correction factor between murine and human
lethality varies sixty-fold with mechanism, so the ranking cannot be repaired by scaling.</p>
<p class="small"><b>Its clock stops too early.</b> A twenty-four-hour endpoint cannot score
Russell's viper at three days or the saw-scaled viper at forty-one [Ahm08].</p>
<p class="small"><b>Its membership is an accident.</b> Species appear because a laboratory had
their venom, which is why Australian elapids crowd the list and Russell's viper is absent from
it.</p>
<p class="small"><b>It scores only death.</b> Amputation, dialysis and endocrine failure are
not lethal, so they are not on it.</p>
</div>
{foot('The standard list')}
</section>""")


def dry_bite():
    rows = [
        ("Brown snakes", "4,416", "2,008", "45%", "Australia, hospitalisations [Avi25]"),
        ("Brown snakes", "149", "136", "88%", "Australia, <i>definite</i> bites only [Asp14]"),
        ("Tiger snakes", "1,187", "736", "62%", "Australia, hospitalisations [Avi25]"),
        ("Taipans", "151", "95", "63%", "Australia, hospitalisations [Avi25]"),
        ("Death adders", "279", "151", "54%", "Australia, hospitalisations [Avi25]"),
        ("Black snakes", "1,548", "668", "43%", "Australia, hospitalisations [Avi25]"),
        ("Sea snakes", "106", "55", "52%", "Australia, hospitalisations [Avi25]"),
        ("All Australian", "10,291", "4,529", "44%", "Australia, hospitalisations [Avi25]"),
    ]
    body = "".join(f'<tr><td class="lnm">{a}</td><td class="lp">{b}</td>'
                   f'<td class="lp">{c}</td><td class="lp"><b>{d}</b></td>'
                   f'<td class="lh">{e}</td></tr>' for a, b, c, d, e in rows)
    return attach_refs(f"""<section class="page">
{run('The dry bite', CURRENT_PART[0])}
<p class="kicker">The variable the jars question removes</p>
<h2>How often a bite is a bite at all</h2>
<p class="lede" style="font-size:10.4pt;">Thirty snakes in thirty jars assumes the bite is a
wet one, which is the only way to compare venoms rather than temperaments. In the world that
assumption is wrong a great deal of the time, and the proportion varies more between species
than almost anything else in this book. This page puts the variable back.</p>

<div class="cols2">
<h3>The general figure</h3>
<p class="small">The World Health Organization gives dry bites as ranging from 5 to 80 per
cent depending on species, and notes that about half of all venomous snakebites produce no
envenoming at all [Who16]. The mechanism is partly mechanical and partly behavioural: a snake
may fail to engage both fangs, or may meter what it releases. Adults inject on average about
45 per cent of the gland's contents in a first bite [Who16].</p>
<p class="small">By broad group, the proportions that are dry run near 50 per cent for coral
snakes, around 25 per cent for pit vipers, and as high as 80 per cent for some sea snakes
[Gol02]. Roughly 45 to 50 per cent of bites by most cobras deliver nothing. At the other
extreme the black mamba is reported as very nearly always envenoming, with dry bites almost
unknown, which is consistent with a large gland, long fangs and a defensive strike that
commits.</p>
<p class="small">Those numbers run in the opposite direction to potency. The sea snakes carry
some of the most toxic venoms measured and deliver nothing most of the time; the mamba's venom
is unremarkable by Australian standards and arrives on almost every occasion.</p>

<h3>The denominator problem</h3>
<p class="small">Australian figures are the best in the world and they disagree with each
other, because they count different things.</p>
<table class="ledger" style="font-size:7.4pt;">
<thead><tr><th>Group</th><th>Bites</th><th>Envenomed</th><th>Rate</th><th>Source</th></tr>
</thead><tbody>{body}</tbody></table>
<p class="small" style="margin-top:2mm;">The two brown snake rows are the same animal. The 88
per cent comes from bites confirmed to species by an expert or by venom assay; the 45 per cent
comes from every hospitalisation coded as contact with a brown snake. The registry's own
authors say identification is unlikely to be definitive and that their data include dry bites,
stick bites and contact with non-venomous snakes [Avi25].</p>
<p class="small">Neither figure is wrong. A bite confirmed by venom in the blood is a bite that
delivered venom, so the high number is partly a definition. The honest statement is that
somewhere between two and nine of every ten brown snake bites envenom the patient, and that the
spread is a fact about record-keeping rather than about snakes.</p>
</div>
{foot('The dry bite')}
</section>""")


def ledger_page():
    CONF = {"Good": "t-brk", "Moderate": "t-inf", "Weak": "t-inf", "None": "t-non"}
    rows = ""
    for s in sorted(SPECIES, key=lambda x: JARS[x["rank"]]):
        j, b = JARS[s["rank"]], BURDEN[s["rank"]]
        bites, deaths, untx, tx6, harm, conf = LEDGER[s["name"]]
        move = j - s["rank"]
        arrow = ("&uarr;" if move < 0 else "&darr;" if move > 0 else "&ndash;")
        cls = "up" if move < 0 else "down" if move > 0 else "hold"
        rows += (f'<tr><td class="lr">{j}</td>'
                 f'<td class="lnm">{s["name"]}</td>'
                 f'<td class="lp"><b>{DERIVED[s["name"]]["ratio"]:.1f}</b></td>'
                 f'<td class="lm"><span class="{cls}">{arrow}</span>&nbsp;{s["rank"]}</td>'
                 f'<td class="lm">{b}</td>'
                 f'<td class="lp">{untx}</td><td class="lp">{tx6}</td>'
                 f'<td class="lh">{harm}</td>'
                 f'<td><span class="tier {CONF[conf]}">{conf}</span></td></tr>')
    return f"""<section class="page">
{run('The ledger', TITLE)}
<p class="kicker">The chapter, in one table <span class="wip">Work in progress</span></p>
<h2 style="font-size:26pt; margin-bottom:1.6mm;">Which one do you least want it to be</h2>
<p class="lede" style="font-size:10.1pt; margin-bottom:0;">Thirty species have now been taken
one at a time, with the reasons for each. This is where they come out. The bite is a wet one
and you do not get to choose the jar, so how often a species is met in the world drops out and
what is left is the bite itself: the dose it delivers divided by the human lethal dose derived
earlier, which lets toxicity and volume trade against each other. The murine column reports
only the first of those two, and the burden column is the order these same thirty take when
ranked by how many people they actually kill. All three disagree, and the disagreement is the
argument of the chapter.</p>\n<p class="small wipnote"><b>This list is in progress.</b> The order is generated from the derivation in the preceding pages rather than written by hand, and several of its inputs are not yet on a sourced footing: a third of the venom yields are estimates, the correction factor for half the mechanisms is borrowed rather than anchored, and the model is known to over-predict death where it can be checked. Individual positions should be treated as provisional. The method, and where it fails, are set out on pages before this one.</p>
<table class="ledger">
<thead><tr><th>#</th><th>Species</th><th>LD per<br>bite</th><th>Murine</th><th>Burden</th>
<th>Death,<br>untreated</th><th>Treated<br>&lt;6 h</th>
<th>What survivors keep</th><th>Confidence</th></tr></thead>
<tbody>{rows}</tbody></table>
<p class="tiny" style="margin-top:2.2mm;">Every figure right of the species name is
speculative. Species with no documented human bite are ranked on venom mechanism and delivered
dose rather than on outcome, and are marked at no confidence; their untreated probability is
left unknown rather than guessed. Treatment within six hours assumes antivenom where one exists
and ventilation where the mechanism requires it, which for the presynaptic venoms is doing
almost all of the work.</p>
{foot('The ledger')}
</section>"""


def human_estimate():
    return attach_refs(f"""<section class="page">
{run('A human figure', TITLE)}
<p class="kicker">Why the number in circulation is not one</p>
<h2>What a human figure would have to be built from</h2>
<p class="lede">Popular sources quote a lethal dose for a human as though it were measured. It is
not. In almost every case it is the murine LD<sub>50</sub> multiplied by seventy kilograms, which
is a calculation that assumes a person is a large mouse &mdash; the one assumption this whole
volume exists to dispute.</p>

<div class="cols2">
<h3>The arithmetic, and what it produces</h3>
<p class="small">For the inland taipan the subcutaneous figure is 0.025 mg/kg. Multiply by 70 and
the answer is 1.75 mg, which is exactly the number that circulates as the lethal dose for an
adult [Str26]. Other sources give 3 mg and 12 mg for the same species [Fad26, Str26b]. The same
venom, the same assay, three incompatible human figures, and no measurement behind any of
them.</p>
<p class="small">The derived claims inherit the spread. One bite is said to hold enough venom to
kill about a hundred adults on one page and more than two hundred on another, from the same 44 mg
average yield [Str26, Str26b]. A quantity divided by an unmeasured quantity.</p>

<h3>Why the scaling fails</h3>
<p class="small">Every correction in this book attacks that multiplication. The receptor is not
the same protein; the plasma substrates are not the same; the time course is not the same; and
antivenom and a ventilator exist for a human and not for a mouse. Scaling by mass assumes the
only difference between the two animals is how much of them there is.</p>

<h3>The delivered dose is not the yield</h3>
<p class="small">The second error is larger and less noticed. Milking yields describe what a
snake can produce under manual extraction, not what it injects. Prospective Australian work found
venom concentrations in bitten patients implying a much smaller typical venom load than milking
suggests, and that only a small proportion of what is injected reaches the central circulation
[Asp14]. Venom deposited subcutaneously moves largely by lymph, slowly and incompletely.</p>
<p class="small">The scale of that gap is easy to miss. In 118 envenomed brown snake patients the
median peak venom concentration was 1.6 ng/mL [Asp14]. Across a few litres of plasma that is a
circulating burden measured in micrograms, from a snake whose bite has killed more Australians
than any other.</p>

<h3>What would actually constrain a figure</h3>
<p class="small">Three things, none of them a mouse. Documented untreated deaths, which put a
ceiling on the dose a person survives. Documented untreated survivals of full bites, which put a
floor under it. And the antivenom standards, which are quantitative: one unit is defined as
neutralising 0.01 mg of dried venom, and a 1,000-unit vial of brown snake antivenom was built to
cover the average yield of one milking [Asp14].</p>
<p class="small">Those three give a bracket, not a point. Every speculative human figure on the
species pages that follow is a bracket of that kind, carrying the confidence it has earned and no
more. Where the record will not support even a bracket, the entry says so.</p>
</div>
{foot('A human figure')}
</section>""")


def what_kills():
    return attach_refs(f"""<section class="page">
{run('The death ledger', TITLE)}
<p class="kicker">The empirical test of the whole argument</p>
<h2>What actually kills people</h2>
<p class="lede">Australia keeps the best snakebite record in the world, prospectively, across
more than a hundred hospitals. It is the closest thing to a controlled comparison between the
murine ranking and human outcomes, and it does not reproduce the ranking.</p>

<div class="cols2">
<h3>The ledger</h3>
<p class="small">Over 2005 to 2015 the Australian Snakebite Project recorded 23 deaths, a median
of two a year. Seventeen were attributed to brown snakes, four to tiger snakes and two to
unidentified snakes [Asp20]. The decade 1981 to 1991 is similar in shape: eleven deaths from
brown snakes, four from tiger snakes, two from the coastal taipan and one from a death adder
[Sut92].</p>
<p class="small">The inland taipan, which heads every published ranking, appears in neither
ledger. No modern Australian death is attributed to it. Nor to any sea snake on this list.</p>

<h3>What the deaths were</h3>
<p class="small">Not the paralysis the rankings imply. Venom-induced consumption coagulopathy
occurred in 73 per cent of envenomings, myotoxicity in 17 and acute kidney injury in 12. Ten of
the 23 deaths followed out-of-hospital cardiac arrest and six followed intracranial haemorrhage
[Asp20]. The killing mechanism in the Australian record is haemostatic, and it is the mechanism
the murine assay is worst at seeing [Sil22].</p>

<h3>The confound, stated plainly</h3>
<p class="small">This ledger is not a potency ranking either, and it would be a bad mistake to
substitute one for the other. Brown snakes live in the paddocks, gardens and outer suburbs where
Australians live; the inland taipan lives in the Channel Country where almost nobody does. A
death count measures venom, encounter rate, first aid, distance to a hospital and antivenom
supply, all at once.</p>
<p class="small">What it does establish is narrower and still decisive. Where a venom's lethal
mechanism in humans is coagulopathic, the murine figure understates it, and the species that
actually kills people sits well down the murine list. The brown snake is third on the murine
ranking and seventeenth once the question is what a single wet bite delivers. On the only
ledger that counts bodies, it is first by a distance, and the gap between those three numbers
is made of encounter rate rather than venom.</p>

<h3>And where treatment decides it</h3>
<p class="small">The krait makes the opposite point from outside Australia. In Myanmar, onset of
neurotoxic signs came 2.5 to 6 hours after the bite and death followed at 12 to 30 hours, by
respiratory failure; cobra antivenom did not reverse it, and one severely envenomed patient
survived after eight days of intensive respiratory care [Myn97]. In Vietnamese series respiratory
failure reached 87 per cent of many-banded krait envenomings [Kra24]. Untreated, that is a very
high lethality. With a ventilator it is a long admission.</p>
<p class="small">No LD<sub>50</sub> can carry that distinction, because the mouse has no
ventilator.</p>
</div>
{foot('The death ledger')}
</section>""")


# ---------------------------------------------------- the revised arrangement
# The ordering built in chapter one is defensible for about ten species and is
# noise below that, so only the ten are numbered.  The rest are grouped by what
# is actually wrong with their murine figure.
TOP_TEN = [
    "Coastal taipan", "Black mamba", "Inland taipan", "Many-banded krait",
    "King cobra", "Malayan krait", "Common krait", "Cape cobra",
    "Eastern brown snake", "Common death adder",
]
OUTSIDE_TEN = [
    "Beaked sea snake", "Tiger snakes", "Eastern diamondback rattlesnake",
    "Saw-scaled viper",
]
LOW_LD50_MILD = [
    "Dubois' sea snake", "Yellow-bellied sea snake", "Peron's sea snake",
    "Black-banded sea krait", "Monocled cobra", "Indian cobra", "Russell's viper",
]
BAD_REPUTATION = [
    "Red-bellied black snake", "Mulga snake", "Lowland copperhead", "Gwardar", "Dugite",
]
TOO_LITTLE_KNOWN = [
    "Banded krait", "Rough-scaled snake", "Spotted black snake", "Collett's snake",
]

SECTION_OF = {}
for _i, _n in enumerate(TOP_TEN, start=1):
    SECTION_OF[_n] = ("top", _i)
for _n in OUTSIDE_TEN:
    SECTION_OF[_n] = ("outside", None)
for _n in LOW_LD50_MILD:
    SECTION_OF[_n] = ("lowld50", None)
for _n in BAD_REPUTATION:
    SECTION_OF[_n] = ("reputation", None)
for _n in TOO_LITTLE_KNOWN:
    SECTION_OF[_n] = ("unknown", None)

SECTION_LABEL = {
    "top":        "The top ten",
    "outside":    "Just outside the ten",
    "lowld50":    "Potent in a mouse, mild in a person",
    "reputation": "Bad reputations that rarely kill",
    "unknown":    "Too little known to place",
}


def species_page(s):
    rows = "".join(
        f'<tr><td class="lbl">{lbl}</td><td class="val">{val}</td>'
        f'<td class="src">[{ref}]</td></tr>'
        for lbl, val, ref in s["ld50"])
    adj = JARS[s["rank"]]
    direction = ("hold" if adj == s["rank"] else "up" if adj < s["rank"] else "down")
    shift = shift_text(s["rank"])
    sec, pos = SECTION_OF[s["name"]]
    if pos is not None:
        kicker = f"Number {pos} of ten (murine rank {s['rank']} of 30)"
        head = f"{pos:02d} &middot; {s['name']}"
    else:
        kicker = f"{SECTION_LABEL[sec]} (murine rank {s['rank']} of 30)"
        head = s["name"]
    animal = "".join(f'<p class="small">{p}</p>' for p in s["animal"])
    reason = "".join(f'<p class="small">{p}</p>' for p in s["reason"])
    points = "".join(f"<li>{p}</li>" for p in s["points"])
    return f"""<section class="page sp">
{run(head, CURRENT_PART[0])}
<p class="kicker">{kicker}</p>
<h2>{s['name']}</h2>
<p class="binom">{s['binomial']}</p>
<p class="meta">{s['region']} &middot; {s['length']}</p>

<div class="strip">
  <table>{rows}</table>
  <div class="verdict {VERDICT_CLASS[direction]}">
    <div class="dir">{VERDICT_WORD[direction]}</div>
    <div class="shift">{shift}</div>
  </div>
</div>

<div class="cols2">
<h3>The animal</h3>
{animal}
<h3>Toxicity reputation</h3>
<p class="small">{s['rep']}</p>
<h3>In the jar</h3>
<p class="small jarnote">{JARS_NOTE[s['name']]}</p>
<h3>Adjusted for human biochemistry</h3>
{reason}
<h3>The venom</h3>
<ul class="pts">{points}</ul>
</div>
{human_block(s)}
{foot(s['name'])}
</section>"""


def species_page_with_refs(s):
    return attach_refs(species_page(s))


def species_extra_pages(s):
    """Optional further pages belonging to one species entry."""
    out = []
    for e in s.get("extra", []):
        binom = (f'<p class="binom">{e["binomial"]}</p>' if e.get("binomial") else "")
        stand = (f'<p class="lede" style="font-size:11.4pt; margin-top:2mm;">'
                 f'{e["standfirst"]}</p>' if e.get("standfirst") else "")
        out.append(attach_refs(f"""<section class="page">
{run(e['kicker'].replace('&middot;', '-'), CURRENT_PART[0])}
<p class="kicker">{e['kicker']}</p>
<h2>{e['title']}</h2>
{binom}
{stand}
<div class="cols2">{e['body']}</div>
{foot(e['title'])}
</section>"""))
    return out


def species_pages(s):
    return [species_page_with_refs(s)] + species_extra_pages(s)


def adjusted_ranking():
    name = {sp["rank"]: sp["name"] for sp in SPECIES}
    binom = {sp["rank"]: sp["binomial"] for sp in SPECIES}
    rows = ""
    for murine, new in BY_JARS:
        d = murine - new
        if d > 0:
            mv, cls = f"&uarr;&nbsp;{d}", "mv-up"
        elif d < 0:
            mv, cls = f"&darr;&nbsp;{-d}", "mv-down"
        else:
            mv, cls = "&ndash;", "mv-hold"
        rows += (f'<tr><td class="n">{new}</td><td class="sp">{name[murine]}'
                 f'<br><span class="bi">{binom[murine]}</span></td>'
                 f'<td class="n">{murine}</td><td class="mv {cls}">{mv}</td></tr>')
    half = len(BY_JARS) // 2
    body = rows
    return f"""<section class="page">
{run('The adjusted ranking', TITLE)}
<p class="kicker">The result, before the reasoning</p>
<h2>Thirty snakes, reordered for a human</h2>
<p class="lede" style="font-size:11pt; margin-bottom:2.5mm;">The standard ranking rescored
against human rather than murine physiology. Thirteen of the twenty move; the reasoning for each
is on that species' page.</p>
<div class="cols2">
<table class="rank rank2">
<tr><th>Adj</th><th>Species</th><th>Murine</th><th>Move</th></tr>
{body}
</table>
</div>
<div class="note" style="position:absolute; bottom:12mm; left:18mm; right:18mm;">
<h4>What the verdicts mean</h4>
<p class="small" style="margin:0;">Each species page carries a direction, not a corrected number.
<b>Overstated</b> means the murine figure flatters the venom relative to its effect on a human;
<b>understated</b> means the reverse; <b>holds</b> means the corrections cancel or the evidence
will not support a direction. No human LD<sub>50</sub> exists for any snake and none can be
determined. Every movement here is argued from toxin class, clinical record and route of
delivery, and should be read as a hypothesis about rank order rather than a measurement.</p>
</div>
{foot('The adjusted ranking')}
</section>"""


def why_elapids():
    return attach_refs(f"""<section class="page">
{run('Elapids and vipers', TITLE)}
<p class="kicker">A bias built into the method</p>
<h2>Why elapids crowd the list and vipers are missing</h2>
<p class="lede">Nineteen of these twenty are elapids. The twentieth is also an elapid. No viper
appears at all, though vipers cause the great majority of the world's snakebite deaths and
disability. That is not a fact about venom. It is a fact about how the assay is built.</p>
<div class="cols2">
<h3>The route decides the answer</h3>
<p class="small">Elapid three-finger toxins are small, around 6,000 to 8,000 daltons, and move
out of subcutaneous tissue into the circulation quickly. Viper venoms are dominated by
metalloproteinases and phospholipases several times that size, which absorb slowly and do much
of their damage locally before any of it reaches the blood.</p>
<p class="small">The consequence is enormous. For the sharp-nosed pit viper the reported murine
figures are 0.04 mg/kg intravenously, 4.0 intraperitoneally and 9.2 to 10.0 subcutaneously
[Wik26] &mdash; a spread of more than two hundredfold for one venom, decided entirely by where
the needle went. Subcutaneous injection is the route most like a real bite, and it is the route
that penalises vipers hardest. The eastern diamondback rattlesnake, a snake that kills people,
sits at 11.4 mg/kg in the 1979 series [Bro79], below almost every Australian elapid tested.</p>

<h3>Death is the only endpoint</h3>
<p class="small">An elapid neurotoxin kills a mouse by respiratory arrest, often within
minutes, comfortably inside a twenty-four hour observation window. Viper venoms work through
coagulopathy, haemorrhage, renal failure and tissue necrosis &mdash; processes that take hours
to days in a human and that a small rodent may not survive long enough to express, or may
survive outright.</p>
<p class="small">Rodents are also specifically resistant to the procoagulant effects that
produce consumption coagulopathy in people; reproducing that syndrome in a mouse requires doses
far above a realistic bite [Sil22]. The single mechanism that defines viper envenoming is the
one the assay is worst at seeing.</p>

<h3>Everything short of death is invisible</h3>
<p class="small">The viper burden is not only mortality. It is amputation, chronic ulceration,
contracture and lost livelihood from local necrosis, and permanent renal impairment in
survivors. An LD<sub>50</sub> has one endpoint and no capacity to record any of it. A venom that
destroys a limb and spares a life scores zero.</p>

<h3>And the sample was Australian</h3>
<p class="small">The dataset most of these rankings rest on is Broad, Sutherland and Coulter's
1979 series, run at the Commonwealth Serum Laboratories on the venoms an Australian antivenom
programme had to hand [Bro79]. Of twenty-five species tested, twenty-one were Australian; the
others were the black mamba, the Indian cobra, the king cobra and one rattlesnake. The list
inherits that sample, which is why it resolves three tiger snake subspecies inside its top
fifteen and omits Russell's viper and the saw-scaled viper entirely.</p>
<p class="small">None of this makes the Australian elapids less dangerous. The inland taipan's
venom really is extraordinary. It means the ranking answers a narrower question than the one it
is usually quoted for: which venoms kill a mouse most efficiently when injected under its skin.</p>
</div>
{foot('Elapids and vipers')}
</section>""")


def essay_page(e):
    binom = (f'<p class="binom">{e["binomial"]}</p>' if e.get("binomial") else "")
    return attach_refs(f"""<section class="page">
{run(e['kicker'].replace('&middot;', '-'), CURRENT_PART[0])}
<p class="kicker">{e['kicker']}</p>
<h2>{e['title']}</h2>
{binom}
<p class="lede" style="font-size:11.4pt; margin-top:2mm;">{e['standfirst']}</p>
<div class="cols2">{e['body']}</div>
{foot(e['title'])}
</section>""")


def chapter_divider(num, title, blurb, sections, section_num, section_title):
    # Several sections -> list the section labels; a single section -> list its pages.
    if len(sections) == 1:
        listed = [t for _, items in sections for t, _ in items]
    else:
        listed = [label for label, _ in sections]
    rows = "".join(f'<div class="ci"><span>{t}</span></div>' for t in listed)
    sec_line = f'<div class="dsec">Section {section_num} &middot; {section_title}</div>'
    return f"""<section class="page divider">
{run(f'Chapter {num}', TITLE)}
<div class="dwrap">
  {sec_line}
  <div class="dnum">Chapter {num}</div>
  <h1 class="dtitle">{title}</h1>
  <p class="dblurb">{blurb}</p>
  <div class="dlist">{rows}</div>
</div>
{foot(title)}
</section>"""


def contents():
    """Species get a heading of their own; everything else is grouped in a box."""
    CAP = 84                         # line-equivalents per page, two columns

    def assemble(n_contents):
        plan = chapter_plan()
        names = {sp["name"] for sp in SPECIES}
        pagenum = n_contents + 1     # cover = 1, then the contents pages
        items = []                   # (html, weight)
        last_section = None

        def box(label, entries):
            if not entries:
                return
            inner = " <span class=\"cdot\">&middot;</span> ".join(
                f'{ti}&nbsp;<span class="pn">{pn}</span>' for ti, pn in entries)
            items.append((f'<div class="cbox"><div class="cboxlab">{label}</div>'
                          f'<p>{inner}</p></div>',
                          2 + max(1, round(sum(len(a) + 4 for a, _ in entries) / 52))))

        for ci, (ch, sections) in enumerate(plan, start=1):
            if ch["section_num"] != last_section:
                items.append((f'<div class="csec">Section {ch["section_num"]} &middot; '
                              f'{ch["section_title"]}</div>', 2))
                last_section = ch["section_num"]
            pagenum += 1             # this chapter's divider page
            items.append((f'<div class="chead"><div class="cnum">Chapter {ci}</div>'
                          f'<div class="cname">{ch["title"]}</div>'
                          f'<div class="cpn">{pagenum}</div></div>', 3))
            for label, sec_items in sections:
                if any(ti in names for ti, _ in sec_items):
                    # a run of species, each with its own pages under it
                    pending_name, pending_pn, subs = None, None, []

                    def flush():
                        if pending_name is None:
                            return
                        sub = ""
                        if subs:
                            sub = ('<div class="csub">' + " <span class=\"cdot\">&middot;"
                                   "</span> ".join(
                                       f'{a}&nbsp;<span class="pn">{b}</span>'
                                       for a, b in subs) + "</div>")
                        items.append((f'<div class="cspec"><div class="cspechead">'
                                      f'<span>{pending_name}</span>'
                                      f'<span class="pn">{pending_pn}</span></div>{sub}</div>',
                                      1 + max(1, round(sum(len(a) + 4 for a, _ in subs) / 46))
                                      if subs else 1))
                    for ti, _ in sec_items:
                        pagenum += 1
                        if ti in names:
                            flush()
                            pending_name, pending_pn, subs = ti, pagenum, []
                        else:
                            subs.append((ti, pagenum))
                    flush()
                else:
                    entries = []
                    for ti, _ in sec_items:
                        pagenum += 1
                        entries.append((ti, pagenum))
                    box(label, entries)
        # Count the tail from the builders themselves.  This was hardcoded at five
        # pages and silently went wrong as the appendices grew.
        n_prob = len(problem_pages())
        n_fry = len(fry_pages())
        n_back = back_matter().count('<section class="page"')
        bm = []
        for i in range(n_prob):
            bm.append(("Known problems" if i == 0 else "Known problems, continued",
                       pagenum + 1 + i))
        pagenum += n_prob
        bm.append(("A study that has not been done", pagenum + 1))
        pagenum += 1
        for i in range(n_fry):
            bm.append(("Bryan Fry, rated" if i == 0 else "Bryan Fry, rated, continued",
                       pagenum + 1 + i))
        pagenum += n_fry
        for i in range(n_back):
            bm.append(("Cited throughout" if i == 0 else "Open questions, continued",
                       pagenum + 1 + i))
        pagenum += n_back
        items.append(('<div class="csec">End matter</div>', 2))
        box("Appendices and references", bm)
        return items, pagenum

    n = 1
    for _ in range(5):               # settle the page count against itself
        items, total_pages = assemble(n)
        need = max(1, -(-sum(w for _, w in items) // CAP))
        if need == n:
            break
        n = need

    total_w = sum(w for _, w in items)
    target = total_w / n                 # balance the pages instead of filling the first
    pages, cur, load = [], [], 0
    for html, w in items:
        if cur and len(pages) < n - 1 and load + w / 2 > target:
            pages.append(cur); cur, load = [], 0
        cur.append(html); load += w
    if cur:
        pages.append(cur)
    while len(pages) < n:
        pages.append([])

    out = []
    for i, chunk in enumerate(pages):
        head = (f'<p class="kicker">{total_pages} pages in three chapters, '
                f'two sections</p>\n<h2>Contents</h2>' if i == 0 else
                '<p class="kicker">Contents, continued</p>')
        out.append(f"""<section class="page">
{run('Contents', TITLE)}
{head}
<div class="cols2" style="margin-top:4mm;">{''.join(chunk)}</div>
{foot('Contents')}
</section>""")
    return "".join(out)


def summary():
    """Why the three orderings disagree. This is the chapter's conclusion."""
    rows = ""
    for sp in sorted(SPECIES, key=lambda x: JARS[x["rank"]]):
        j, b, m = JARS[sp["rank"]], BURDEN[sp["rank"]], sp["rank"]
        spread = max(j, b, m) - min(j, b, m)
        if spread < 9:
            continue
        rows += (f'<tr><td class="lnm">{sp["name"]}</td>'
                 f'<td class="lp">{m}</td><td class="lp">{b}</td><td class="lp">{j}</td>'
                 f'<td class="lp"><b>{spread}</b></td></tr>')
    return attach_refs(f"""<section class="page">
{run('Three orderings', CURRENT_PART[0])}
<p class="kicker">The conclusion of the chapter</p>
<h2>Three orderings, one list of snakes</h2>
<p class="lede">Thirty species have now been ranked three times: by potency in a mouse, by how
many people they kill, and by what one bite does to one person. The three orderings are not
variations on a theme. They are answers to three different questions, and the book's original
complaint was too blunt to see that.</p>

<div class="cols2">
<h3>The three questions</h3>
<p class="small"><b>The murine ranking</b> asks how little venom it takes to kill half a
cage of mice by subcutaneous injection. It is a real measurement, carefully made, and it is
about mice.</p>
<p class="small"><b>The burden ordering</b> asks how many people a species kills. It is
dominated by how often the snake and the person are in the same field, which is a fact about
agriculture and footwear as much as about venom.</p>
<p class="small"><b>The jars ordering</b> asks what one bite does to one person. It holds
encounter rate at one by construction, which strips out everything the burden ordering is
mostly made of.</p>

<h3>What that costs the argument</h3>
<p class="small">The jars question is the one the murine ranking is least bad at, because
holding encounter rate constant removes the single largest thing the assay ignores. It would
be convenient for this book if that were not so, and it is so.</p>
<p class="small">What survives, and what the preceding pages are about, is narrower and
better founded. The assay still cannot see delivered dose, or route, or a fatal period measured
in weeks, or a mechanism that human physiology meets differently from a rodent's, or any harm
short of death. Those are enough to move most of the thirty, and they move several of them a
very long way.</p>

<h3>The species that move furthest</h3>
<table class="ledger" style="font-size:7.4pt;">
<thead><tr><th>Species</th><th>Murine</th><th>Burden</th><th>Jar</th><th>Spread</th></tr></thead>
<tbody>{rows}</tbody></table>
<p class="small" style="margin-top:2mm;">Russell's viper is the clearest case. It is first in
the world for deaths caused, tenth for what a single bite does, and twelfth on the published
potency list. All three figures are defensible. Only one of them is usually quoted, and it is
the one that answers no question anybody asked.</p>
</div>
{foot('Three orderings')}
</section>""")


def refs_pages():
    return ""


PROBLEMS = [
 ("The ranking", [
  ("The model over-predicts death wherever it can be checked",
   "Converted to a probability, lethal doses per bite comes out too high in 13 of the 23 "
   "species where a clinical figure exists to compare it with, median 1.6 times and worst at "
   "six. Two causes: published delivered doses are means of a badly skewed distribution, so "
   "the mean bite is not the typical bite; and &ldquo;estimated human fatal dose&rdquo; has no "
   "common definition in the clinical literature, some authors meaning the smallest dose known "
   "to have killed and others a dose at which death is likely."),
  ("A third of the venom yields are estimates",
   "Ten of the thirty species have no published milking yield that could be found, and carry "
   "a figure chosen by analogy with a related species. Since the ranking is delivered dose "
   "divided by lethal dose, those ten positions rest on a number nobody measured. The monocled "
   "cobra is fourth on the list and has the worst-sourced yield in the table."),
  ("Half the correction factors are borrowed rather than anchored",
   "Six mechanism classes have a k calibrated against a species with a published human lethal "
   "dose. The other six take the k of a related class, scaled by a judgement. Every species in "
   "a borrowed class inherits that judgement."),
  ("The eastern brown anchors its own correction factor",
   "It supplies the k for group C procoagulant venoms, and is then ranked using it. Its ratio "
   "of almost exactly one is therefore partly an artefact of the calibration rather than an "
   "independent result."),
  ("A catalytic procoagulant does not obey a dose threshold",
   "The model assumes death is a dose phenomenon. A prothrombin activator is not consumed as "
   "it works, so a quantity below a nominal lethal dose can still strip the circulation of "
   "fibrinogen. For the brown snakes and the taipans the arithmetic is probably too kind, and "
   "no mechanism-specific adjustment has been made."),
  ("Four species are ranked on mechanism with no clinical record at all",
   "Dubois&rsquo;, Peron&rsquo;s, the yellow-bellied sea snake and the black-banded sea krait "
   "have no documented human envenoming between them. They are placed on venom composition and "
   "estimated yield, and marked at no confidence, but they are placed."),
 ]),
 ("The evidence", [
  ("Seven references have not been checked against the originals",
   "[Tnk16], [Tnk19], [Tak91], [Scn25] and [Cha19] are carried over from the calliotoxin "
   "analysis and marked &ldquo;as cited in&rdquo;. [Arr] has authors and title but no journal "
   "or year. [Kra24] carries an unverified author list. They are listed in the open questions "
   "as well as here."),
  ("Published murine figures disagree with each other by up to fivefold",
   "The common krait is given as 0.09 and as 0.50 mg/kg subcutaneous by different sources, on "
   "one of the most medically important snakes alive. The book picks one figure per species "
   "and the ranking inherits that choice."),
  ("One LD50 is applied to species spanning continents",
   "The saw-scaled viper figure is a single number for an animal whose Sri Lankan population "
   "killed nobody in an authenticated series of forty-eight bites, while populations in India "
   "and West Africa are among the leading causes of snakebite death. The authors of that "
   "series suggest it may not be the same subspecies [Gna12]."),
  ("Envenoming rates depend on who is counting",
   "The same Australian species returns 88 per cent envenoming on definite bites and 45 per "
   "cent on coded hospitalisations [Asp14, Avi25]. Earlier drafts of this book quoted the "
   "higher figure without its denominator."),
    ("The receptor correction has a direction but no measured size",
   "Primate receptors are resistant to cobra alpha-neurotoxins and the resistance is "
   "strongest in the clade containing humans [Har21b], which supports correcting a murine "
   "figure downwards for cobras and kraits. Neither that study nor the 148-vertebrate "
   "sequence screen [Kha20] tested a human receptor against a rodent one head to head, so the "
   "size of the correction remains a judgement. Six of the twelve mechanism classes already "
   "borrow their factor; this is the anchored half admitting it is anchored to a direction "
   "rather than to a number."),
  ("The Thai series was cited for a species it barely covers",
   "The chapter on the blue coral snake set a 52-patient Thai series against the one fatal "
   "case as though all 52 bore on that species. Thirty of the 52 were bitten by "
   "<i>Sinomicrurus macclellandi</i>, a different genus, and only seven by <i>Calliophis "
   "bivirgata flaviceps</i>; of the 52 patients only fourteen were envenomed at all, so the "
   "series holds about two wet bites by the species in question [Tan26]. This is the pooling "
   "the book objects to in the saw-scaled viper figure, committed here. Corrected in the "
   "text, where it weakens the rebuttal rather than the thesis."),
  ("The only clinical description of the fatal case is second-hand",
   "Local discoloration, difficulty breathing, frothing at the mouth and clenching of the "
   "bitten hand are attributed to the Institute for Medical Research annual report for 1956 "
   "by a later account of a different species. Lim and Abu Bakar, writing from that institute "
   "in 1970, describe no signs at all and cite no such report. The volume is in copyright and "
   "held search-only, so it has not been read in the original [Imr56, Lim70]."),
  ("Membership of the list was decided in 1979",
   "The thirty are the species a Melbourne laboratory could obtain venom from, plus eleven "
   "added here. That is why Australian elapids crowd it. The additions are chosen by the "
   "author and are no more principled a selection."),
 ]),
 ("The book", [
  ("Chapter one is the book",
   "Eighty-nine pages against three and twelve for chapters two and three. The division into "
   "two sections is a label rather than a structure, and the chapter dividers promise an "
   "architecture the book does not have."),
  ("Sixteen pages pass before the first snake",
   "And four complete enumerations of the same thirty species, across nine pages of table, "
   "before any of them is described."),
  ("The mechanism pages sit seventy pages after the argument that needs them",
   "Long-chain against short-chain, presynaptic against postsynaptic, and erabutoxin are the "
   "justification for the correction factors used near the front. They are placed near the "
   "back."),
  ("The criterion changed three times",
   "The ranking has been built on murine potency, then on burden, then on untreated outcome, "
   "and now on lethal doses per wet bite. Material written under earlier criteria has been "
   "revised in place rather than rewritten, and the seams show."),
 ]),
]


def four_bloods():
    """The prey-plasma work: the same venom doing different things in different bloods."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; the same venom in four bloods</p>
<h2>What the assay does in a rat, and in you</h2>
<p class="small" style="margin-bottom:3.5mm;">Everything so far in this chapter has argued from
the outside: that a murine figure ought not to transfer, because the receptors differ, because
the clotting factors differ, because the prey differs. The argument can be made from the inside
as well, by taking one venom and putting it into several bloods at the same dose.</p>

<div class="cols2">
<h3>Four plasmas, one venom</h3>
<p class="small">Thromboelastography measures not just how fast blood clots but how strong the
clot is, which a clotting time alone cannot see. Run across amphibian, avian, rodent and human
plasma, it shows that a venom is not one thing with one potency. Youngman and colleagues found
that <i>Bitis caudalis</i> accelerated clotting and produced strong stable clots in amphibian
plasma, accelerated clotting but produced weak unstable clots in lizard plasma, and did
different things again elsewhere &mdash; the same venom, the same dose, three descriptions
[You22].</p>

<p class="small">The authors drew the conclusion this book is built on, and drew it from their
own data rather than from first principles: that extrapolating animal results to human
envenoming is extremely limited, and that venom activity has to be studied on the model that
is actually relevant [You22].</p>

<h3>Not a difference of degree</h3>
<p class="small">A potency difference can be corrected with a factor, which is what this
chapter has tried to do. A difference of kind cannot. Work from the same laboratory on Asian
pit viper venoms found several that acted in a thrombin-like way on human plasma and, at the
same doses, did not act in a thrombin-like way on rodent, avian or amphibian plasma. What
looked procoagulant or anticoagulant in an animal behaved differently in human plasma, which
means the animal result was not a scaled version of the human one. It was a different
answer [Uq25].</p>

<h3>And in the Australian elapids</h3>
<p class="small">The same method applied to a taxonomically diverse panel of Australian elapids
against cane toad, chicken, rat and human plasma found the red-bellied black snake
proportionally much slower on rodent plasma than on the others, which fits an animal that
specialises in frogs [Mor25]. Its published murine figure is therefore a measurement taken in
the one prey class its venom is least refined against. The book ranks it twenty-seventh of thirty, one place higher than the published list put it. The clinical record agrees with the low rank, but the murine figure and the clinical
record agree here by accident rather than because the first predicts the second.</p>

<p class="small">This is the part of the argument that does not depend on the model built later
in this chapter. Whatever a human lethal dose is, it is not the murine figure times a constant,
because in at least some venoms the mechanism itself changes with the blood it is put into.</p>
</div>
{foot('The measurement')}
</section>""")


def traded_paralysis():
    """Antivenom that reverses one mechanism and reveals another."""
    return attach_refs(f"""<section class="page">
{run('Mechanisms', TITLE)}
<p class="kicker">Mechanisms &middot; what antivenom does and does not reach</p>
<h2>Trading one paralysis for another</h2>
<p class="small" style="margin-bottom:3.5mm;">This book has leaned on a distinction between
postsynaptic blockade, which antivenom reverses, and presynaptic damage, which it does not. The
distinction holds. What it does not do is guarantee that reversing the first leaves nothing
behind.</p>

<div class="cols2">
<h3>The mambas</h3>
<p class="small">Mamba venoms were understood to produce flaccid paralysis by postsynaptic
blockade, with the eastern green mamba the odd one out in causing spastic paralysis instead.
Testing five venoms against three African antivenoms found that the antivenoms neutralised the
postsynaptic flaccid component to some degree in every species, and consistently failed against
a presynaptic component that produces spastic paralysis &mdash; and that this second component
is present in the black mamba, the western green mamba and Jameson's mamba too, where it had
been masked by the first [Jon25].</p>

<p class="small">The authors put the clinical consequence plainly: antivenom may trade one type
of paralysis for another. They connect it to a reported black mamba bite in which generalised
fasciculations persisted through two doses of antivenom [Jon25]. It accounts for a pattern
clinicians had no explanation for, in which a patient improves on antivenom, regains tone and
movement, and then begins to spasm.</p>

<h3>What it costs this book</h3>
<p class="small">The black mamba is third in the jars ordering, and it is there on delivered
dose against a lethal dose derived from a postsynaptic mechanism. If part of its venom acts
presynaptically and is not neutralised, the treated outcome is worse than the ledger in this
book records, and the untreated outcome is not what the treated one implies.</p>

<p class="small">The geography is worse again. Neutralisation differed between Kenyan and South
African black mamba venom, and no antivenom fully protected against the South African sample
[Jon25]. One species name, two venoms, and an antivenom raised on a mixture of unstated
composition &mdash; which is the saw-scaled viper problem, in the snake this book places
third.</p>

<h3>Spastic paralysis is not exotic</h3>
<p class="small">The coral snake chapter treats calliotoxin's spastic paralysis as an anomaly,
a toxin doing something the assay has no category for. Three mamba species do spastic paralysis
too, by a different route, and nobody noticed until an antivenom was used to strip the louder
mechanism away.</p>
</div>
{foot('Mechanisms')}
</section>""")


def one_name_two_venoms():
    """Species whose single published figure covers more than one venom."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; one name, two venoms</p>
<h2>What a species name is hiding</h2>
<p class="small" style="margin-bottom:3.5mm;">A murine LD50 is one number per species, which
assumes a species is one thing. Four of the thirty are now known not to be, and in each case
the split was found after the figure this book uses had been in circulation for decades.</p>

<div class="cols2">
<h3>The eastern brown snake</h3>
<p class="small">Thromboelastography across every Australian brown snake species found a deep
geographic divide inside <i>Pseudonaja textilis</i>. Snakes from the temperate south build a
strong, stable clot &mdash; the authors call it taipan-like. Those from Queensland, and every
other brown snake species, build clots that form with remarkable speed and then shred almost
at once [Mor25]. Both kill. They do not kill the same way, and the southern populations eat
more reptiles than the northern ones, which is where the divergence appears to have come
from.</p>

<p class="small">Three things follow for this book. The figure the eastern brown is ranked on
is a figure for two venoms. The antivenom is raised on a pool of unstated geographic origin.
And the Australian series that supply this book's envenoming and collapse rates record brown
snake bites together, without locality, so the difference is invisible in precisely the data
the eastern brown's pages rely on [Mor25].</p>

<h3>The saw-scaled viper</h3>
<p class="small">One figure covers an animal whose Sri Lankan population killed nobody in an
authenticated series of forty-eight bites, while populations in India and West Africa are among
the leading causes of snakebite death on earth. The authors of that series suggest it may not
be the same subspecies [Gna12], and procoagulant effects differ across the genus with
antivenoms that work only across narrow taxonomic ranges [Rog17].</p>

<h3>The black mamba</h3>
<p class="small">Antivenom neutralisation differs between Kenyan and South African venom, and
no antivenom tested fully protected against the South African sample [Jon25].</p>

<h3>The beaked sea snake</h3>
<p class="small">The deadliest sea snake is two species that converged on the same appearance
[Uku13]. Every yield figure, every LD50 and every death attributed to it is pooled across two
lineages that were not distinguished until 2013.</p>

<h3>What it does to a ranking</h3>
<p class="small">In each case the direction of the error is unknown, because the published
figure is a measurement of whichever population the venom came from, and that is rarely
recorded. The honest position is that four of the thirty positions have a second number that
nobody has measured, and that the list cannot show it.</p>
</div>
{foot('The measurement')}
</section>""")


def the_receptor():
    """What is actually known about the human end of the alpha-neurotoxin problem."""
    return attach_refs(f"""<section class="page">
{run('Mechanisms', TITLE)}
<p class="kicker">Mechanisms &middot; the receptor at the other end</p>
<h2>Ours is not the receptor the assay used</h2>
<p class="small" style="margin-bottom:3.5mm;">The correction this book applies to cobra and
krait venoms rests on a claim about receptors: that an alpha-neurotoxin shaped to bind a
rodent's muscle receptor does not bind ours as well. Until now that claim has been an inference
from potency differences. There is direct evidence for it, and it is more interesting and less
conclusive than the inference.</p>

<div class="cols2">
<h3>Four ways to stop binding a neurotoxin</h3>
<p class="small">Alpha-neurotoxins bind the alpha-1 nicotinic acetylcholine receptor at the
neuromuscular junction. Resistance to them has evolved repeatedly, by four known routes:
N-glycosylated asparagines at positions 187 or 189, which get in the way; an arginine at 187;
proline replacements at 194 or 197, which change the shape of the binding pocket; and a fourth
route found only in 2021 [Kha20, Har21a].</p>

<p class="small">The fourth is the elegant one. Alpha-neurotoxins carry strongly positive
surfaces, which is how they find a negatively charged target. Replace a negative residue in the
receptor with a positive one and the two repel, like magnets held the wrong way round. It has
evolved at least ten separate times, including in snakes that are eaten by other snakes
[Har21a].</p>

<h3>Where primates sit</h3>
<p class="small">Tested by biolayer interferometry against five cobra venoms, including the
monocled cobra, and two New World coral snakes, primate receptors fall into a clean pattern.
Lemurs in Madagascar, where there are no venomous snakes, bind the toxins most readily. New
World monkeys bind them readily too, which fits: the coral snakes they share a continent with
are small, nocturnal and burrowing. African and Asian primates are resistant. And the
resistance is amplified further in the last common ancestor of chimpanzees, gorillas and
humans, the strongest in the study, with substitutions at positions 187 and 189 accounting for
most of it [Har21b].</p>

<p class="small">Human receptors bind alpha-neurotoxins weakly. The reason appears to be that
our ancestors came down from the trees, walked upright into Asia, and spent several million
years being bitten by cobras [Har21b].</p>

<h3>What this does and does not license</h3>
<p class="small">It gives the correction a mechanism instead of an assumption, and it predicts
the direction: a murine figure should overstate the danger of a cobra to a person. It does not
give the size. Neither study tested a human receptor against a rodent one head to head. The
sequence screen that looked across 148 vertebrates found few resistance mutations among mammals
at all, and reported none in mouse or rat [Kha20], which is consistent with the rodent being
susceptible but is not the same as measuring the gap.</p>

<p class="small">So the cobra and krait entries in this book carry a correction whose direction
is now supported and whose magnitude is still a judgement. That is an improvement on what it
was, and it is not the same as knowing.</p>
</div>
{foot('Mechanisms')}
</section>""")


def the_route():
    """Broad 1979, and what changes when you change the needle."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; Broad, Sutherland and Coulter, 1979</p>
<h2>The paper the whole list comes from</h2>
<p class="small" style="margin-bottom:3.5mm;">Almost every ranking of the world's most
venomous snakes traces to four pages in <i>Toxicon</i> in 1979 [Bro79]. Three workers at the
Commonwealth Serum Laboratories in Melbourne measured the lethality in mice of the venoms they
had, which is why the list that followed is mostly Australian. Two choices they made have
governed every list since, and neither was forced on them.</p>

<div class="cols2">
<h3>The route</h3>
<p class="small">Venom can be put into a mouse five ways: under the skin, into a vein, into a
muscle, into the abdominal cavity, or into the brain. Each gives a different number for the
same venom. Subcutaneous is the one that resembles a bite, and it is the column the famous
rankings use; intravenous injection is almost unknown in real envenoming, and a truly
intramuscular bite takes a very large viper.</p>

<p class="small">The size of the route effect is not a constant, so there is no conversion
between the columns. Some venoms barely move: a krait has been reported at roughly 0.09 to
0.11 mg/kg subcutaneous, 0.11 intravenous and 0.08 intraperitoneal, which is no difference
worth the name. Others move severalfold. The route is not a scaling factor applied to a true
value underneath. It is part of what is being measured.</p>

<h3>The carrier</h3>
<p class="small">The second choice is what the venom is dissolved in. Saline alone gives one
answer; saline with a tenth of a per cent of bovine serum albumin gives another, and a more
reproducible one, because albumin stops the venom sticking to glass. For the inland taipan the
two carriers differ by a factor of two and a half. For the eastern brown they differ by about
a third. For the beaked sea snake they differ in the opposite direction, the venom appearing
more lethal in plain saline than in albumin. A reader comparing two published figures for the
same snake has no way of knowing whether the difference is biology or a buffer.</p>

<h3>The ranking depends on the column</h3>
<p class="small">This is the part that should be better known. By subcutaneous LD50 the order
at the top is inland taipan, eastern brown snake, coastal taipan, and that order is the entire
basis of the claim that the inland taipan is the most venomous snake in the world.</p>

<p class="small">By the intravenous column the order is not the same. The eastern brown comes
in at about 0.01 mg/kg, the inland taipan and the coastal taipan at about 0.013. The most
venomous snake in the world, measured in the same laboratory on the same animals in the same
paper, is the eastern brown snake &mdash; if you use a different needle.</p>

<p class="small">Both numbers are correct. Neither is a fact about snakes alone. The title has
been awarded on a methodological preference, defensible but unstated, and the book that follows
from it inherits the preference without inheriting the caveat. The paired route and carrier figures quoted here are as compiled in the standard listings of this data; the 1979 paper itself has not been read, and verifying the table against it is listed in the open questions.</p>
</div>
{foot('The measurement')}
</section>""")


def reputation_1():
    return attach_refs(f"""<section class="page">
{run('Fearsome reputation, mild reality', TITLE)}
<p class="kicker">Fearsome reputation, mild reality &middot; one</p>
<h2>The snakes nobody has been killed by</h2>
<p class="small" style="margin-bottom:3.5mm;">Five of the thirty carry a public reputation out
of all proportion to their clinical record, and they are not the ones with thin data. These are
the best-evidenced species in the book. The record says they are not dangerous, and it says so
with a denominator.</p>

<div class="cols2">
<h3>Red-bellied black snake</h3>
<p class="small">About a hundred documented bites and no deaths [Hen26]. One to two per cent
untreated, which is a figure derived from a real series rather than inferred from mechanism. It
is large, common across populated eastern Australia, conspicuously coloured and well known to
everyone who lives there. It is also reluctant to bite and delivers a venom that is myotoxic
and anticoagulant rather than neurotoxic or procoagulant. The lasting harm in survivors is
weeks of muscle pain.</p>

<h3>Mulga snake</h3>
<p class="small">Still widely called the king brown, which is the source of most of the
trouble: it is not a brown snake, and the name borrows a reputation built by a different genus.
It yields more venom than any other Australian snake, 180 mg in a milking, and that yield is
why it is feared and why this book's model ranks it where it does. Tens of recorded bites, no
deaths, five to ten per cent untreated.</p>

<h3>Lowland copperhead</h3>
<p class="small">The name is imported. American copperheads are a different genus on a
different continent, and the association does the Australian animal's reputation no favours.
About one per cent untreated, a few recorded bites, no deaths, and survivors usually make a
full recovery.</p>

<h3>Gwardar and dugite</h3>
<p class="small">Both are brown snakes, and both inherit the eastern brown's standing without
having earned it. Each sits at about ten per cent untreated against the eastern brown's thirty
to fifty. The dugite has tens of recorded bites and at most one death. Their clinical problem
is kidney injury in a minority, not sudden collapse.</p>

<h3>What they have in common</h3>
<p class="small">Not harmlessness &mdash; every one of them can put a person in hospital, and
the mulga snake can put them on dialysis. What they share is that the gap between what people
expect of them and what they do is the widest on the list, and that the gap is measured rather
than assumed.</p>
</div>
{foot('Fearsome reputation, mild reality')}
</section>""")


def reputation_2():
    return attach_refs(f"""<section class="page">
{run('Fearsome reputation, mild reality', TITLE)}
<p class="kicker">Fearsome reputation, mild reality &middot; two</p>
<h2>The model promotes them anyway</h2>
<p class="small" style="margin-bottom:3.5mm;">This is the uncomfortable part. The ranking built
in chapter one does not demote these animals. It promotes two of them, and it does so for a
reason that is structural rather than accidental.</p>

<div class="cols2">
<h3>What moved, and by how much</h3>
<p class="small">The published murine list put the mulga snake twenty-fifth. This book's
ordering puts it twentieth, a gain of five places. The published list put the red-bellied black
snake twenty-eighth; this book puts it twenty-seventh. Both snakes have a clinical record
running to tens or hundreds of bites with no deaths in it, and both were moved up.</p>

<h3>Why</h3>
<p class="small">The ranking quantity is delivered dose divided by human lethal dose. Low
potency can be compensated by large volume, which is the correct principle and the reason the
ordering is worth building at all. But these two species are exactly the case where the
principle misfires: their potency is low and their yield is very large &mdash; 180 mg for the
mulga snake, 37 mg for the red-bellied black &mdash; so the volume term carries them upward
past snakes with smaller glands and worse venom.</p>

<p class="small">Nothing in the arithmetic is wrong. What is wrong is the assumption underneath
it, that a milligram of myotoxic anticoagulant venom and a milligram of procoagulant or
presynaptic venom are commensurable once each has been divided by its own lethal dose. The
clinical record says they are not. A mulga snake bite is a long, painful, sometimes
kidney-damaging illness that people survive. The model has no term for that distinction and so
it prices the two the same.</p>

<h3>The honest conclusion</h3>
<p class="small">When a model disagrees with a hundred documented bites, the model is wrong.
These five species are not evidence that the murine list needs a better correction factor. They are evidence that delivered dose over lethal dose is the wrong shape of answer for the
bottom third of the list, where the question stops being whether a bite can kill and becomes
what kind of illness it is.</p>

<h3>The sixth case, which does not belong here</h3>
<p class="small">The snake with the widest gap of all between reputation and recorded harm is
the inland taipan. It is first on every list, it is routinely called the most venomous snake in
the world, and it has killed nobody: about twelve bites are on record and all twelve patients
lived.</p>

<p class="small">It is kept out of this section deliberately, because its record is the
opposite kind. The five above have been bitten into tens or hundreds of times and have not
killed anyone, which is a measurement. The inland taipan has twelve bites, every one of them
treated, in a remote part of Australia where almost nobody encounters it. Zero deaths out of
twelve treated bites is not evidence of mildness. It is evidence of scarcity and of good
antivenom, and the honest reading is that nobody knows what this animal does to an untreated
person.</p>

<p class="small">That distinction is the one worth holding on to. A reputation can outrun the
evidence in two directions: by being contradicted by a record, which is what has happened to
the red-bellied black snake, or by never having been tested against one, which is what has
happened to the snake at the top of the list.</p>
</div>
{foot('Fearsome reputation, mild reality')}
</section>""")


def _opener(kicker, title, standfirst, blocks, head):
    body = "".join(f'<h3>{h}</h3><p class="small">{t}</p>' for h, t in blocks)
    return attach_refs(f"""<section class="page">
{run(head, TITLE)}
<p class="kicker">{kicker}</p>
<h2>{title}</h2>
<p class="small" style="margin-bottom:3.5mm;">{standfirst}</p>
<div class="cols2">{body}</div>
{foot(head)}
</section>""")


def open_top_ten():
    return _opener(
        "The top ten &middot; the question answered as far as it can be",
        "Ten snakes, in order",
        "Thirty jars, one bite, no treatment: these are the ten you least want to open. "
        "They are ordered by the proportion of untreated bites that end in death where that "
        "is on record, with delivered dose and mechanism deciding where it is not. Below "
        "about the tenth the evidence stops supporting an order at all, so the remaining "
        "twenty are grouped rather than ranked.",
        [("What puts a snake here",
          "Either a documented untreated case fatality above roughly a third, or a venom "
          "that delivers many lethal doses by a mechanism that kills fast and does not "
          "reverse. Most of the ten satisfy both."),
         ("Why the order stops at ten",
          "Ranked against untreated outcome, the arrangement built in chapter one holds "
          "near the top and falls apart below it. Positions eleven to thirty are separated "
          "by differences smaller than the error in the venom yields they are computed "
          "from, and several of them invert the clinical record outright."),
         ("The one placed without a record",
          "The inland taipan is third on inference rather than evidence. About twelve bites "
          "are on record and every patient was treated and lived. It is here because its "
          "venom architecture is the coastal taipan&rsquo;s, which kills 80 to 90 per cent "
          "of untreated patients, and because it delivers more lethal doses in a wet bite "
          "than anything else on the list. Nobody knows what it does untreated."),
                  ("What this ordering is not",
          "It is not a ranking of which snakes kill the most people. Russell&rsquo;s viper "
          "and the saw-scaled viper kill more human beings than everything in this top ten "
          "combined, and neither appears in it, because killing many people is a matter of "
          "how often a snake meets one."),
         ("Why three kraits are here",
          "The kraits deliver less venom than almost anything else in the ten &mdash; the "
          "many-banded krait manages about one lethal dose in a wet bite, against the "
          "coastal taipan&rsquo;s twenty-one. They are here because presynaptic blockade "
          "destroys the nerve terminal rather than occupying a receptor. Nothing recovers "
          "on its own, antivenom does not reverse what has already happened, and an "
          "untreated patient suffocates. Dose is the wrong axis for this mechanism."),
         ("What the ordering leaves out",
          "Everything about meeting the snake. How common it is, whether it lives where "
          "people do, how readily it bites, and how often it bites without injecting are "
          "all held constant by the thirty-jars question, and all four are the reasons "
          "actual death tolls look nothing like this list."),
         ("What would move a species in or out",
          "A documented series of untreated bites, which exists for almost none of them. "
          "Most of the untreated percentages here come from old case material, from regions "
          "without access to antivenom, or from the author&rsquo;s own reading of what "
          "happens before treatment arrives. Any one of the ten could move several places "
          "on a single good study.")],
        "The top ten")


def open_outside():
    return _opener(
        "Just outside the ten",
        "Dangerous, and not in the ten",
        "Four species that kill people reliably enough to be taken seriously and sit just "
        "below the line. In each case something specific keeps them out, and it is worth "
        "saying what.",
        [("Beaked sea snake",
          "Thirty to fifty per cent untreated, which would place it inside the ten. It is "
          "excluded because the figure is pooled across what are now known to be two "
          "convergent species, so nobody can say which animal it describes."),
         ("Tiger snakes",
          "Thirty to forty per cent untreated on a good Australian record. The entry merges "
          "four forms whose published potencies span nearly threefold, so the single "
          "position is an average of animals that differ."),
         ("Eastern diamondback rattlesnake",
          "Ten to twenty per cent untreated, with by far the largest venom yield of any "
          "species here. Its harm is tissue destruction and amputation more often than "
          "death, which is exactly the distinction the ranking quantity cannot see."),
                  ("Saw-scaled viper",
          "Ten to twenty per cent untreated, and probably the deadliest snake alive by body "
          "count. One published figure covers populations whose clinical behaviour ranges "
          "from an authenticated series with no deaths to a leading cause of snakebite "
          "mortality."),
         ("What the four have in common",
          "Each is excluded for a defect in the evidence rather than for mildness. Two are "
          "single names covering more than one animal, one merges four forms, and one does "
          "its worst damage to tissue rather than to life. None of them is excluded because "
          "a bite is safe."),
         ("How firm the line is",
          "Not very. The beaked sea snake and the common death adder are both recorded at "
          "thirty to fifty per cent untreated; one is inside the ten and one is outside it, "
          "separated by the quality of the record rather than by the venom. Read the ten as "
          "a group of roughly fourteen with four of them flagged."),
         ("Where the deaths actually are",
          "Two of these four, the saw-scaled viper and, just below them, Russell&rsquo;s "
          "viper, account for more human deaths than everything in the top ten put "
          "together. That is the clearest demonstration in the book that per-bite lethality "
          "and body count are different quantities measured on different things.")],
        "Just outside the ten")


def open_lowld50():
    return _opener(
        "Potent in a mouse, mild in a person",
        "Snakes with low murine LD50s that are not extremely dangerous to humans",
        "Seven species whose venom is among the most potent ever measured in a mouse and "
        "which do not kill people at anything like the rate that implies. This is the "
        "book&rsquo;s argument in its purest form: the assay is not wrong about the mouse.",
        [("The four sea snakes",
          "Dubois&rsquo; sea snake has the second lowest murine LD50 on the entire list, "
          "0.044 mg/kg. Peron&rsquo;s, the yellow-bellied sea snake and the black-banded "
          "sea krait are all below 0.12. Between the four of them there is no documented "
          "human envenoming at all. Their venoms are refined against fish."),
         ("The cobras",
          "The monocled cobra and the Indian cobra have potent venoms and deliver many "
          "lethal doses in a wet bite, and both kill only twenty to thirty per cent of "
          "untreated patients. Much of the delivered venom is cytotoxic and destroys tissue "
          "rather than killing, and human receptors are specifically resistant to the "
          "alpha-neurotoxin fraction."),
         ("Russell&rsquo;s viper",
          "Potent, abundant and responsible for an enormous share of the world&rsquo;s "
          "snakebite deaths, and still only fifteen to twenty-five per cent fatal "
          "untreated. It kills through the kidneys and the pituitary, over days. Slow "
          "deaths are survivable deaths."),
                  ("The distinction being drawn",
          "Not dangerous and rarely encountered are different claims, and so are not "
          "dangerous and kills few people. Russell&rsquo;s viper is in this section and is "
          "one of the most lethal animals on earth. What it is not is a snake whose single "
          "bite is usually fatal."),
         ("The pattern underneath",
          "Three different reasons produce the same result. The sea snakes carry venom "
          "shaped for fish, which a mammal is not. The cobras spend most of their venom "
          "mass on tissue, and the one fraction aimed at the nervous system meets a human "
          "receptor that has evolved to resist it. Russell&rsquo;s viper kills by a "
          "mechanism slow enough to be outlived. None of these is visible in a figure that "
          "records how much venom kills half a cage of mice."),
         ("What it does to the 1979 list",
          "Of the ten most potent venoms in that paper measured by the subcutaneous route, "
          "several belong to animals with no human death on record anywhere. That is not a "
          "flaw in the measurement. It is a measurement of something else, read as though "
          "it were a measurement of danger to us."),
         ("The one that does not fit here",
          "The inland taipan has the lowest murine LD50 of all and has killed nobody, which "
          "is the shape of every entry on this page. It is in the top ten instead, because "
          "its twelve recorded bites were all treated and because its venom is built like "
          "the coastal taipan&rsquo;s. That is an argument from mechanism, and it is the "
          "weakest placement in the book.")],
        "Potent in a mouse, mild in a person")


def open_unknown():
    return _opener(
        "Too little known to place",
        "Four that the record cannot rank",
        "These four are on the list because a Melbourne laboratory held their venom in "
        "1979. The clinical literature on them is too thin to place them anywhere, and the "
        "positions the model computes for them are arithmetic rather than knowledge.",
        [("Banded krait",
          "Twenty to thirty per cent untreated on weak evidence. The largest krait and the "
          "least potent, markedly reluctant to bite even when handled roughly."),
         ("Rough-scaled snake",
          "Ten to twenty per cent untreated, which is comparable to the saw-scaled viper, "
          "and the model places it twenty-ninth of thirty. That inversion is not a close "
          "call; it is a yield estimate overwhelming a clinical figure."),
         ("Spotted black snake and Collett&rsquo;s snake",
          "A handful of recorded bites between them, fewer than five for Collett&rsquo;s. "
          "No deaths, which given those denominators means nothing in either direction."),
                  ("Why they are not simply cut",
          "Because their presence is the evidence. A list of the world&rsquo;s most "
          "venomous snakes that contains four animals nobody can say anything about is a "
          "list assembled by venom availability, and removing them would hide that."),
         ("What would settle any of them",
          "Very little, and that is the point. A few dozen documented bites with recorded "
          "outcomes would place all four within a year. None of these species is rare in "
          "the sense of being endangered; they are rare in the sense of living where few "
          "people are bitten and fewer are written up."),
         ("The same defect, higher up",
          "The inland taipan has about twelve bites on record and sits third in this "
          "book&rsquo;s ordering. Collett&rsquo;s snake has fewer than five and sits here. "
          "The difference in the evidence is a factor of two or three. The difference in "
          "treatment is the whole structure of the list, and it comes from the potency "
          "figure rather than from anything anyone has observed in a person."),
         ("Absence of deaths is not evidence of safety",
          "Nor is it evidence of danger. With denominators this small the correct answer is "
          "that nothing is known, and the discipline this section is trying to keep is "
          "saying so rather than letting an arithmetic rank stand in for an observation.")],
        "Too little known to place")


def problems(groups, part, nparts):
    def block(items):
        return "".join(f'<h3>{t}</h3><p class="small">{b}</p>' for t, b in items)
    secs = ""
    for head, items in groups:
        secs += f'<div class="sect" style="margin-top:3.4mm;">{head}</div>{block(items)}'
    if part == 1:
        head = ('<p class="kicker">Appendix &middot; what is wrong with this book</p>\n'
                '<h2>Known problems</h2>\n'
                '<p class="small" style="margin-bottom:0;">Every one of these is a reason to '
                'trust some part of this book less. They are collected here rather than left '
                'scattered through it, so that a reader can find them without taking the '
                'author&rsquo;s word for where they are.</p>')
    else:
        head = (f'<p class="kicker">Appendix &middot; what is wrong with this book, '
                f'{part} of {nparts}</p>\n<h2>Known problems, continued</h2>')
    return attach_refs(f"""<section class="page">
{run('Appendix', TITLE)}
{head}
<div class="cols2" style="margin-top:3mm;">{secs}</div>
{foot('Appendix')}
</section>""")


def problem_pages():
    """Flow the problem entries across pages by weight, repeating a group heading
    when a group is split.  Fixed budget calibrated the same way as the Fry appendix."""
    BUDGET = 3000
    pages, cur, w, head = [], [], 0, None
    for gname, items in PROBLEMS:
        first = True
        for t, body in items:
            weight = len(t) + len(body) + 70 + (200 if first else 0)
            if w + weight > BUDGET and cur:
                pages.append(cur); cur, w = [], 0; first = True
            if first:
                cur.append((gname, [])); first = False
            cur[-1][1].append((t, body))
            w += weight
        head = gname
    if cur:
        pages.append(cur)
    n = len(pages)
    return [problems(p, i, n) for i, p in enumerate(pages, start=1)]


def appendix():
    """The research programme and the caveats, from the calliotoxin analysis."""
    return attach_refs(f"""<section class="page">
{run('Appendix', TITLE)}
<p class="kicker">Appendix &middot; what would settle the Calliophis question</p>
<h2>A study that has not been done</h2>
<p class="small" style="margin-bottom:3.5mm;">The coral snake chapter ends with a question
rather than an answer: whether the creatine kinase seen after <i>Calliophis</i> bites comes
from the phospholipase fraction or from calliotoxin at the muscle sodium channel. What follows
is what it would take to find out, and what should be held against any answer. It is set out
here rather than in the chapter because it is a research agenda, not an argument.</p>

<div class="cols2">
<h3>The study</h3>
<p class="small">A prospective cohort at a Malaysian or Thai centre. Serial creatine kinase
with the cardiac isoenzyme, renal function, potassium and urine myoglobin; needle
electromyography near the bite site where it is feasible; all of it stratified by species
rather than pooled across the genus.</p>
<p class="small">The limiting factor is numbers. Thailand recorded seven confirmed
<i>C. bivirgatus</i> bites in ten years [Tan26], so this needs several centres collaborating
rather than one. The retrospective half &mdash; comparing <i>C. intestinalis</i> against
<i>C. bivirgatus</i> in records that already exist &mdash; could be done now, by one person,
without seeing a patient.</p>

<h3>What is still unexplained</h3>
<p class="small">The transcriptome and the proteome do not agree about calliotoxin. It is
around 40 per cent of toxin transcripts and a minor share of the secreted protein [Pal21,
Hen26]. Post-transcriptional regulation, differential secretion and poor peptide recovery are
all possible. None has been investigated.</p>
<p class="small">The 1957 death remains unexplained, and probably always will. There is no
clinical description, no species confirmation beyond the report itself, and no autopsy on
record.</p>

<h3>What should be held against all of it</h3>
<p class="small">The <i>Handbook</i> observation that CK is raised in some patients is a
personal communication: no case count, no values, no species breakdown, no treatment of
confounders [Hen26].</p>
<p class="small">Creatine kinase is non-specific. It rises after exertion, injections and
trauma, all of which attend a snakebite.</p>
<p class="small">Mechanism B is unevidenced in humans. Calliotoxin's subtype selectivity is
unknown, because only Na<sub>V</sub>1.4 was ever tested.</p>
<p class="small">The cytotoxin critique has limits of its own. It establishes that maticotoxin
was characterised and found not cytotoxic, and that the label persisted regardless. It does
not establish that maticotoxin has no membrane activity under conditions nobody has tested,
nor that the minor three-finger components are innocent. Crude venom cytotoxicity and
myotoxicity are real measured findings; what is unresolved is which components produce
them.</p>
<p class="small">The 23 per cent maticotoxin figure rests on one source, and that source is a
commentary on another paper rather than a primary analysis of this venom [Tas20]. It is
consistent with the published proteome, and it is worth verifying against the source data
before more weight is put on it.</p>
</div>
{foot('Appendix')}
</section>""")


# ---------------------------------------------------------------- Fry appendix
STARS_PER_PAGE_BUDGET = 3900   # calibrated against rendered page fill by tune_fry.py


def _fry_entry(e):
    stars, auth, year, title, journal, summary = e
    pips = ('<span class="pip on">&#9733;</span>' * stars
            + '<span class="pip">&#9734;</span>' * (5 - stars))
    yr = f'{year}' if year else '&mdash;'
    jr = f' <i>{journal}</i>.' if journal != "various" else ''
    return (f'<div class="fry">'
            f'<div class="fryhead"><span class="pips">{pips}</span>'
            f'<span class="fryyear">{yr}</span></div>'
            f'<p class="frycite">{auth}. {title}.{jr}</p>'
            f'<p class="small">{summary}</p></div>')


def _fry_groups():
    """Entries in descending star order, each group with its own rubric line."""
    LABEL = {
        5: ("Five stars", "A species in this book, and the paper gives case studies or "
                          "mechanism."),
        4: ("Four stars", "A species in this book, but not bearing directly on the argument."),
        3: ("Three stars", "Not a species in this book, but the method or the principle "
                           "transfers."),
        2: ("Two stars", "Venom work on other animals."),
        1: ("One star", "Outside venom entirely."),
    }
    out = []
    for s in (5, 4, 3, 2, 1):
        items = [e for e in FRY if e[0] == s]
        if items:
            out.append((LABEL[s], items))
    return out


def fry_pages():
    """Paginate the rated publication list by measured character weight.

    Weights are calibrated against rendered page fill by tune_fry.py; the book's
    own whitespace check measures the running footer and cannot see slack here.
    """
    flat = []   # (html, weight)
    for (lab, rubric), items in _fry_groups():
        flat.append((f'<div class="sect" style="margin-top:0;">{lab}'
                     f'<span class="rubric">{rubric}</span></div>', 240))
        for e in items:
            flat.append((_fry_entry(e), len(e[3]) + len(e[5]) + len(e[1]) // 2 + 60))

    star = lambda st: ('<span class="pip on">&#9733;</span>' * st
                       + '<span class="pip">&#9734;</span>' * (5 - st))
    books = "".join(
        f'<div class="fry"><div class="fryhead">'
        f'<span class="pips">{star(st)}</span>'
        f'<span class="fryyear">{yr}</span></div>'
        f'<p class="frycite">{au}. <i>{ti}</i>. {pub}.</p>'
        f'<p class="small">{note}</p></div>'
        for au, yr, ti, pub, st, note in BOOKS)
    flat.append((f'<div class="sect" style="margin-top:0;">Books'
                 f'<span class="rubric">Two, one of them a reference work this book leans '
                 f'on.</span></div>', 240))
    for au, yr, ti, pub, st, note in BOOKS:
        flat.append((None, len(note) + len(ti) + 60))     # weight placeholder
    flat[-len(BOOKS):] = [(books, sum(len(n) + 90 for *_, n in BOOKS))]

    pages, cur, w = [], [], 0
    for html, weight in flat:
        if w + weight > STARS_PER_PAGE_BUDGET and cur:
            pages.append(cur); cur, w = [], 0
        cur.append(html); w += weight
    if cur:
        pages.append(cur)

    n = len(pages)
    out = []
    for i, body in enumerate(pages, start=1):
        if i == 1:
            head = ('<p class="kicker">Appendix &middot; the Venom Evolution Lab</p>\n'
                    '<h2>Bryan Fry, rated</h2>\n'
                    '<p class="small" style="margin-bottom:0;">Fry&rsquo;s lab has published '
                    'about 180 journal articles since 1999, two books and 27 book chapters. '
                    'More of this book&rsquo;s mechanism rests on that output than on any '
                    'other single source, so it is listed here and rated for what it is worth '
                    '<i>to this book</i> rather than for its quality, which is not in '
                    'question. Papers on animals other than snakes, and on conservation and '
                    'policy, are grouped rather than listed one by one. The summaries are '
                    'written from the titles, author lists and journals as the lab publishes '
                    'them, not from reading every paper; where a summary states a finding, '
                    'that finding is stated in the title.</p>')
        else:
            head = (f'<p class="kicker">Appendix &middot; the Venom Evolution Lab, '
                    f'{i} of {n}</p>\n<h2>Bryan Fry, rated &mdash; continued</h2>')
        out.append(attach_refs(f"""<section class="page">
{run('Appendix', TITLE)}
{head}
<div class="cols2" style="margin-top:3mm;">{''.join(x for x in body if x)}</div>
{foot('Appendix &middot; Fry publications')}
</section>"""))
    return out


def back_matter():
    items = "".join(
        f'<div><span class="key">[{k}]</span><span>{v}</span></div>'
        for k, v in REFERENCES if k in GENERIC_REFS)
        # Flow the open questions by weight; a fixed 4/rest split dropped the last
    # entry once the list grew past twelve.
    def block(items_):
        return "".join(f'<h3>{t}</h3><p class="small">{bd}</p>' for t, bd in items_)
    FIRST_BUDGET, PAGE_BUDGET = 1500, 4600
    chunks, cur, w = [], [], 0
    for t, bd in OPEN_QUESTIONS:
        wt = len(t) + len(bd) + 70
        cap = FIRST_BUDGET if not chunks else PAGE_BUDGET
        if w + wt > cap and cur:
            chunks.append(cur); cur, w = [], 0
        cur.append((t, bd)); w += wt
    if cur:
        chunks.append(cur)
    first, rest_pages = chunks[0], chunks[1:]
    p1 = f"""<section class="page">
{run('References', TITLE)}
<p class="kicker">Vancouver, cited inline by author-year key</p>
<h2>Cited throughout</h2>
<p class="small" style="margin-bottom:3.5mm;">These five sources are used on most pages and are
collected here. Every other reference sits in small type at the foot of the page that cites it.</p>
<div class="refs" style="margin-bottom:6mm;">{items}</div>
<hr class="rule">
<h2 style="font-size:18pt; margin-bottom:2mm;">Open questions</h2>
<div class="cols2">{block(first)}</div>
{foot('References and open questions')}
</section>"""
    later = "".join(f"""<section class="page">
{run('Open questions', TITLE)}
<p class="kicker">Unresolved at first draft</p>
<h2>Open questions, continued</h2>
<div class="cols2" style="margin-top:4mm;">{block(ch)}</div>
{foot('Open questions')}
</section>""" for ch in rest_pages)
    return p1 + later


OPEN_QUESTIONS = [
    ("Do the paired route and carrier figures match Broad 1979?",
     "The claim that the eastern brown snake outranks the inland taipan by the intravenous "
     "route rests on figures taken from standard compilations rather than from the original "
     "four pages in Toxicon. The paper is short and widely held. Reading it would confirm the "
     "reversal, the two carrier columns, and which species were tested by which routes."),

    ("Can the Institute for Medical Research annual report for 1956 be read?",
     "It is the apparent primary source for the only clinical description of the 1957 blue "
     "coral snake fatality, and it predates Harrison's own note. HathiTrust and Google Books "
     "hold it search-only; Cornell and Michigan hold print. A partner login or an interlibrary "
     "request would settle whether the description exists as quoted."),
    ("Was the 1957 snake correctly identified?",
     "A 2020 account of a mild <i>Calliophis maculiceps</i> envenoming calls the attribution "
     "of the fatal case to <i>C. bivirgatus</i> highly suspect. If it was another species the "
     "chapter's central example belongs elsewhere; if it was this species the identification "
     "needs a better source than repetition."),

    ("Erabutoxin itself has not been tested at a human receptor",
     "The six- to nineteen-fold human-rodent potency gap measured for short-chain neurotoxins "
     "[Sil18] was obtained with toxins from the red-bellied black snake and the coastal taipan, "
     "not from any sea krait. The extension to the erabutoxins is better grounded than it "
     "looks &mdash; their functional site binds the receptor alpha-subunit across residues 188 "
     "to 200, which is the same stretch in which human and rodent loop C differ, and single "
     "substitutions there are worth up to 780-fold in affinity [Mal02, Gau00, Sil18]. It is "
     "still an inference. Running erabutoxin b against human and rat muscle receptors in one "
     "assay would settle the sea krait pages either way, and it is a small experiment."),
    ("Author lists needing verification",
     "The ASP-10 reference [Isb10] is given with the first author and PMID only; the full "
     "author list and page range were not confirmed against the original. Zdenek 2025 "
     "[Zde25] is cited from its PubMed Central identifier pending the journal citation."),
    ("The 1985 human receptor observation",
     "The finding that human and chimpanzee muscle acetylcholine receptors have "
     "exceptionally low affinity for erabutoxin b is reported here via Silva 2018 [Sil18] "
     "rather than the 1985 Brain Research primary, whose author list was not recoverable. "
     "That primary is worth retrieving: it is the earliest clean statement of the "
     "sea krait argument on the black-banded sea krait page."),
    ("Whether the sea snakes should keep top-twenty places at all",
     "The myotoxicity argument rescues Hydrophis schistosus convincingly and Aipysurus "
     "duboisii adequately. It does not obviously rescue Hydrophis platurus or H. peronii, "
     "whose myotoxic fractions are weaker. An alternative treatment would drop both out of "
     "the twenty and bring in the common krait and Philippine cobra, which have far stronger "
     "human clinical literatures. That would be a more useful document and a less faithful "
     "one."),
    ("Quantifying the procoagulant discount",
     "The claim that rodents under-report consumption coagulopathy rests on [Sil22], which "
     "states it qualitatively. A fold-difference, if one has been estimated, would let the "
     "brown snake and taipan adjustments be stated as magnitudes rather than directions."),
    ("The short-chain premise does not generalise",
     "An earlier draft asserted that sea snake and sea krait lethality rests on short-chain "
     "alpha-neurotoxins as a group. The proteomes refute it: short-chain dominates in "
     "Aipysurus laevis and Laticauda semifasciata, long-chain dominates in L. colubrina and "
     "Hydrophis cyanocinctus, and the ratio in H. curtus shifts with season and age class "
     "[Cal15, Tan17, Cal12, Tan19, Nea17]. The pages are rewritten accordingly, but no "
     "proteome is cited for H. platurus or H. peronii, whose demotions now rest on ecology "
     "rather than toxin class and are weaker for it. If a ratio that varies seasonally "
     "within one species can swing the adjusted rank, a single LD50 per species was never "
     "measuring a fixed property."),
    ("Three references were wrong at first draft",
     "An audit of the reference list found one entry fabricated outright and one carrying the "
     "wrong authors. The fatal sea snake case was cited to a non-existent 1994 paper and is in "
     "fact Tiemensma and Byard 2021 [Tie21]; the western desert taipan neurotoxin was "
     "attributed to the wrong group and is Barber, Ahmad Rusmili and Hodgson 2016 [Bar16]. "
     "Both are corrected. Zde19 was checked and is right. Every reference in this document "
     "should be verified against the original before any of it is published; the entries "
     "below are the ones still outstanding."),
    ("Author lists shortened to et al.",
     "Cal12, Cal15, Tam72 and Tan19 are given with the first author and an identifier "
     "because their full author lists were not confirmed from primary sources. A reported "
     "Laticauda semifasciata proteome giving 55.8% short-chain against 14.7% long-chain "
     "was encountered but could not be traced to a citable paper, so those figures are "
     "deliberately absent from the black-banded sea krait page. The Central Ranges taipan "
     "likewise holds its rank on congenerity alone; any venom work on Oxyuranus temporalis "
     "since 2007 should replace it."),
    ("Venom yield is excluded throughout",
     "Every page here ranks potency per milligram, because that is what the source data "
     "measures. Yield is mentioned in the prose but never applied. A second ordering "
     "weighted by deliverable dose would move the mamba, the coastal taipan and the Indian "
     "cobra further up and would push the eastern brown snake down, since its procoagulant "
     "is the only mechanism on the list that acts catalytically enough not to care. Whether "
     "that belongs in this document or a companion one is undecided."),
    ("The diluent spread is never quantified",
     "Page 15 uses the western tiger snake to show that saline and albumin figures for one "
     "subspecies differ by over fifty per cent. The same comparison could be run across "
     "every species in the 1979 series that has both columns, which would give a figure for "
     "how much of the published ranking is laboratory technique rather than biology. That "
     "calculation has not been done here and would strengthen the argument considerably."),
]


def build_html():
    global REFMAP
    REFMAP = dict(REFERENCES) | dict(ESSAY_REFERENCES) | dict(CORAL_REFERENCES)
    pages = [cover(), contents()]
    for ci, (ch, sections) in enumerate(chapter_plan(), start=1):
        pages.append(chapter_divider(ci, ch["title"], ch["blurb"], sections,
                                     ch["section_num"], ch["section_title"]))
        for label, items in sections:
            CURRENT_PART[0] = label
            for title, render in items:
                pages.append(render())
    CURRENT_PART[0] = TITLE
    pages += problem_pages() + [appendix()] + fry_pages() + [back_matter()]
    doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>{TITLE} &mdash; {SUBTITLE}</title>
<style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>"""
    HTML.write_text(doc, encoding="utf-8")
    return doc


async def render():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--no-sandbox"])
        page = await browser.new_page()
        await page.goto(HTML.as_uri())
        await page.wait_for_timeout(600)
        await page.pdf(path=str(PDF), format="A4", print_background=True,
                       margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        await browser.close()


if __name__ == "__main__":
    build_html()
    print(f"wrote {HTML.name}")
    try:
        asyncio.run(render())
        print(f"wrote {PDF.name}")
    except Exception as e:
        print(f"PDF render failed: {e}", file=sys.stderr)
        sys.exit(1)
