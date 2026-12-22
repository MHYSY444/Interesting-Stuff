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
import broad79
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
.twolists { display: grid; grid-template-columns: 1fr 1fr; gap: 7mm; margin-top: 2mm; }
.twolists table { width: 100%; border-collapse: collapse; }
.tlhead { font-weight: 600; font-size: 8.4pt; letter-spacing: 0.4pt;
          text-transform: uppercase; color: var(--muted);
          border-bottom: 0.6pt solid var(--ink); padding-bottom: 1mm; margin-bottom: 1.2mm; }
.tlrank { width: 7mm; font-size: 7.2pt; color: #8a8375; text-align: right;
          padding: 0.42mm 1.6mm 0.42mm 0; font-variant-numeric: tabular-nums;
          vertical-align: baseline; }
.tlrank.on { color: var(--rust); font-weight: 700; }
.tlname { font-size: 7.6pt; line-height: 1.22; padding: 0.42mm 0; vertical-align: baseline; }
.tlwas { font-size: 6.2pt; color: #9a9385; margin-left: 2.2mm; }
.tlsea { color: var(--slate); font-style: italic; }
.tlsec { font-size: 6.9pt; font-weight: 600; letter-spacing: 0.2pt; color: var(--moss);
         padding: 1.9mm 0 0.7mm 0; border-top: 0.3pt solid var(--rule); }
.rdg { break-inside: avoid; margin-bottom: 3.2mm; }
.rdgkey { font-size: 7.6pt; font-weight: 700; color: var(--rust); letter-spacing: 0.2pt;
          border-bottom: 0.3pt solid #c9c2b4; padding-bottom: 0.5mm; margin-bottom: 1mm; }
table.broad { width: 100%; border-collapse: collapse; margin-top: 1mm;
              table-layout: fixed; }
table.broad col.c1 { width: 6mm; }
table.broad col.c2 { width: auto; }
table.broad col.c3, table.broad col.c4 { width: 33mm; }
table.broad th { font-size: 6.9pt; text-transform: uppercase; letter-spacing: 0.3pt;
                 color: var(--muted); text-align: left; border-bottom: 0.6pt solid var(--ink);
                 padding: 0 1.5mm 0.8mm 0; font-weight: 600; }
table.broad td { font-size: 6.5pt; padding: 0 1.5mm 0 0; line-height: 1.32; vertical-align: baseline;
                 border-bottom: 0.2pt solid #e8e2d6; }
.btn { width: 5mm; color: #9a9385; text-align: right; font-variant-numeric: tabular-nums; }
.bsp { line-height: 1.15; }
.bcom { font-size: 6.4pt; color: var(--muted); margin-left: 1.6mm; }
.bld { font-variant-numeric: tabular-nums; white-space: nowrap; }
.ci { font-size: 6.2pt; color: #9a9385; }
ul.tight { margin: 1mm 0 0 4mm; padding: 0; }
ul.tight li { margin-bottom: 0.3mm; }
table.meth { width: 100%; border-collapse: collapse; }
table.meth td { font-size: 7.2pt; padding: 0.5mm 0; border-bottom: 0.2pt solid #e8e2d6;
                vertical-align: baseline; }
.mk { width: 32mm; color: var(--muted); text-transform: uppercase; font-size: 6.6pt;
      letter-spacing: 0.3pt; }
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
        title="The most venomous snakes to a human",
        blurb="Not the most dangerous: whether anyone has died of a species tells you where it "
              "lives and who works there, not what its venom does. Each of the thirty is given "
              "an estimated human LD50 derived from its murine figure and from what is known "
              "about how its toxins act on us. Ten land snakes are ranked on it, five sea "
              "snakes are shown where they fall in the same sequence, and the remaining "
              "fifteen divide into those the mouse assay flatters and those carrying a name "
              "their venom does not support."),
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
            ("What Broad actually measured", broad_table),
            ("Saline or albumin", which_column),
            ("One snake, one laboratory", one_laboratory),
            ("The list nobody published", what_was_spliced),
            ("They said it first", broad_caveats),
            ("Table 2, and what was done with it", kill_n_men),
            ("What this book changes", two_lists),
            ("Six things called \u201cmost venomous\u201d", what_venomous_means),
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
        ("The ten most venomous land snakes",
                        [("Ten land snakes, and five at sea", open_top_ten)]
                        + _species_items(_named(SPINE))),
        ("Dangerous to mice not to men",
                        [("Seven the assay overstates", open_lowld50)]
                        + _species_items(_named(DANGEROUS_TO_MICE))),
        ("Reputations larger than their fangs", [
            ("The least venomous snakes on the list", reputation_1),
            ("Where potency and danger come apart", reputation_2)]
                        + _species_items(_named(BIG_REPUTATIONS))),
        ("Mechanisms", [(e["title"], epage(e)) for e in MECHANISM_PAGES]
                        + [("Ours is not the receptor the assay used", the_receptor),
                           ("Trading one paralysis for another", traded_paralysis),
                           ("Self-immunisation", self_immunisation)]),
        ("The answer", [
            ("What the list can and cannot be asked", chapter_close)]
            + [(f"What this chapter rests on{'' if i == 0 else ', continued'}",
                (lambda i=i: reading_pages()[i]))
               for i in range(len(reading_pages()))]),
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
<p class="lede" style="font-size:10.4pt;">Thirty jars and one bite assumes the bite is a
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
TOP_TEN = [     # the ten most venomous land snakes, by inferred human LD50
    "Inland taipan", "Eastern brown snake", "Many-banded krait", "Coastal taipan",
    "Malayan krait", "Tiger snakes", "Common krait", "Monocled cobra", "Black mamba",
    "Saw-scaled viper",
]
SEA_SNAKES = [         # shown in their true position in the sequence, but unnumbered
    "Dubois' sea snake", "Yellow-bellied sea snake", "Peron's sea snake",
    "Black-banded sea krait", "Beaked sea snake",
]
SPINE = [       # land and sea together, in order of venom to a human
    "Inland taipan", "Dubois' sea snake", "Yellow-bellied sea snake", "Peron's sea snake",
    "Black-banded sea krait", "Eastern brown snake", "Many-banded krait", "Beaked sea snake",
    "Coastal taipan", "Malayan krait", "Tiger snakes", "Common krait", "Monocled cobra",
    "Black mamba", "Saw-scaled viper",
]
DANGEROUS_TO_MICE = [
    "Cape cobra", "Gwardar", "Common death adder", "Indian cobra", "Dugite",
    "Russell's viper", "Lowland copperhead",
]
BIG_REPUTATIONS = [
    "King cobra", "Rough-scaled snake", "Banded krait", "Spotted black snake",
    "Eastern diamondback rattlesnake", "Mulga snake", "Collett's snake",
    "Red-bellied black snake",
]

SECTION_OF = {}
_rank = 0
for _n in SPINE:
    if _n in SEA_SNAKES:
        SECTION_OF[_n] = ("sea", _rank)      # sits just after land snake number _rank
    else:
        _rank += 1
        SECTION_OF[_n] = ("top", _rank)
for _n in DANGEROUS_TO_MICE:
    SECTION_OF[_n] = ("mice", None)
for _n in BIG_REPUTATIONS:
    SECTION_OF[_n] = ("reputation", None)

SECTION_LABEL = {
    "top":        "The ten most venomous land snakes",
    "sea":        "Sea snake, shown in sequence",
    "mice":       "Dangerous to mice not to men",
    "reputation": "Reputations larger than their fangs",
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
    if sec == "top":
        kicker = (f"Number {pos} of the ten most venomous land snakes "
                  f"(murine rank {s['rank']} of 30)")
        head = f"{pos:02d} &middot; {s['name']}"
    elif sec == "sea":
        after = f"after number {pos}" if pos else "ahead of the first land snake"
        kicker = (f"Sea snake, {after} on venom to a human "
                  f"(murine rank {s['rank']} of 30)")
        head = s["name"]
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
<h2>Ten in order, twenty in two groups</h2>
<p class="lede" style="font-size:11pt; margin-bottom:2.5mm;">The standard ranking rescored
against human rather than murine physiology, and then cut where the evidence stops supporting an
order. The reasoning for each species is on its own page.</p>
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
        names = set(TOP_TEN)   # only the ranked ten get their own heading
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
    venom_rank = {n: i + 1 for i, (n, _) in
                  enumerate(sorted(DERIVED.items(), key=lambda kv: kv[1]["hld"]))}
    rows = ""
    for sp in sorted(SPECIES, key=lambda x: venom_rank[x["name"]]):
        v = venom_rank[sp["name"]]
        j, bu, m = JARS[sp["rank"]], BURDEN[sp["rank"]], sp["rank"]
        spread = max(v, j, bu, m) - min(v, j, bu, m)
        if spread < 11:
            continue
        rows += (f'<tr><td class="lnm">{sp["name"]}</td>'
                 f'<td class="lp">{m}</td><td class="lp">{v}</td>'
                 f'<td class="lp">{j}</td><td class="lp">{bu}</td>'
                 f'<td class="lp"><b>{spread}</b></td></tr>')
    return attach_refs(f"""<section class="page">
{run('Three orderings', CURRENT_PART[0])}
<p class="kicker">The conclusion of the chapter</p>
<h2>Four orderings, one list of snakes</h2>
<p class="lede">The same thirty species have now been ranked four times: by potency in a
mouse, by potency against human biochemistry, by what one bite delivers, and by how many
people they kill. These are not variations on a theme. They are answers to four different
questions, and the book's original complaint was too blunt to see that.</p>

<div class="cols2">
<h3>The three questions</h3>
<p class="small"><b>The murine ranking</b> asks how little venom it takes to kill half a
cage of mice by subcutaneous injection. It is a real measurement, carefully made, and it is
about mice.</p>
<p class="small"><b>The burden ordering</b> asks how many people a species kills. It is
dominated by how often the snake and the person are in the same field, which is a fact about
agriculture and footwear as much as about venom.</p>
<p class="small"><b>The venom ordering</b>, which is the one this book ranks on, asks the
murine question again with a human on the receiving end. It is the ordering of the ten land
snakes in this chapter.</p>
<p class="small"><b>The delivered-dose ordering</b> asks what one bite does to one person,
folding venom yield in alongside potency. It holds encounter rate at one by construction,
which strips out everything the burden ordering is mostly made of. It appears once, on the
page before this one, and it is not the book's ranking.</p>

<h3>What that costs the argument</h3>
<p class="small">Correcting the mouse figure for human biochemistry barely reorders anything.
Seven of the thirty do not move at all and most of the rest move a place or two, because the
corrections are applied by toxin class and a few classes dominate the list, so a nearly
constant multiplier rescales every value and reorders none of them. It would be convenient for
this book if that were not so, and it is so.</p>
<p class="small">Only two species genuinely move on mechanism: the saw-scaled viper rises
fourteen places into the ten, and Russell's viper falls nine and out of it.</p>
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
  ("The ranking now mixes diluents",
   "Seventeen species take Broad\u2019s albumin figures, which is what the authors themselves "
   "used. The other thirteen are not in his paper and their figures come from compilations "
   "that do not record a diluent. Since albumin reads between 1.1 and 2.5 times more lethal "
   "than saline for most venoms, the seventeen have moved toward the top of the list against "
   "thirteen that did not move at all. The saw-scaled viper drops out of the top ten on this "
   "change alone. It is the error this book accuses the popular lists of, committed knowingly "
   "and recorded here rather than hidden."),
  ("Thirteen of the thirty are not in the paper the book credits",
   "Broad 1979 contains twenty-five venoms. The many-banded, Malayan, common and banded "
   "kraits, four sea snakes, Russell\u2019s viper, the monocled and Cape cobras, the black "
   "mamba and the saw-scaled viper appear in none of it. Their figures reach this book "
   "through a compilation that cites Broad, and until December 2026 so did several figures "
   "for species that are in the paper. The beaked sea snake was printed here at 0.1125 mg/kg "
   "in saline against the paper\u2019s 0.164."),
  ("The tiger snake entry averages four populations Broad kept apart",
   "He measured mainland, Reevesby Island, Western Australian and Chappell Island tiger "
   "snakes separately, and they take four of his top eight places across a nearly threefold "
   "span. This book has one tiger snake line, which is the same collapsing that lets modern "
   "lists free three places near the top for species that were never tested."),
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
{run('Reputations larger than their fangs', TITLE)}
<p class="kicker">Reputations larger than their fangs &middot; one</p>
<h2>The least venomous snakes on the list</h2>
<p class="small" style="margin-bottom:3.5mm;">Every species here has an estimated human LD50 of
0.55 mg/kg or worse, against 0.0067 for the inland taipan &mdash; a span of nearly two hundred
fold inside one list of the world&rsquo;s most venomous snakes. What they have instead of
potency is a name.</p>

<div class="cols2">
<h3>King cobra</h3>
<p class="small">The most surprising entry in the book. Measured as venom, it is among the
least potent snakes on the list, roughly eighty times weaker against human biochemistry than
the inland taipan. Its reputation is entirely a matter of delivery: it is the longest
venomous snake in the world and injects enough to overwhelm the deficit. Potency and danger
separate more cleanly here than anywhere else.</p>

<h3>Red-bellied black snake</h3>
<p class="small">Last of the thirty on venom, with about a hundred documented bites and no
deaths [Hen26]. Large, common across populated eastern Australia, unmistakable, reluctant to
bite, and myotoxic rather than neurotoxic. Survivors get weeks of muscle pain.</p>

<h3>Mulga snake</h3>
<p class="small">Still called the king brown, which is most of the trouble: it is not a brown
snake and the name borrows a reputation built by another genus. It yields more venom than any
other Australian snake, 180 mg in a milking, against venom near the bottom of this list.</p>

<h3>Banded krait</h3>
<p class="small">The largest krait and by some distance the least potent, carrying a genus
reputation its smaller relatives earned. The other three kraits in this book are all in the top
ten; this one is twenty-fifth.</p>

<h3>Eastern diamondback rattlesnake</h3>
<p class="small">The highest murine figure in the entire thirty, 11.4 mg/kg, and the largest
venom yield of any species here. Its harm is tissue destruction and amputation more often than
death.</p>

<h3>Rough-scaled, spotted black and Collett&rsquo;s snakes</h3>
<p class="small">Three Australian species with almost no clinical literature between them,
fewer than five recorded bites for Collett&rsquo;s, and venom in the bottom third of the list.
They are here because a Melbourne laboratory held their venom in 1979.</p>
</div>
{foot('Reputations larger than their fangs')}
</section>""")


def reputation_2():
    return attach_refs(f"""<section class="page">
{run('Reputations larger than their fangs', TITLE)}
<p class="kicker">Reputations larger than their fangs &middot; two</p>
<h2>Where potency and danger come apart</h2>
<p class="small" style="margin-bottom:3.5mm;">Ranking by venom rather than by harm puts eight
famous snakes at the bottom of the list. For most of them that is simply correct. For two it
is correct and deeply misleading at the same time, and the difference is worth stating
carefully.</p>

<div class="cols2">
<h3>The ones it gets right</h3>
<p class="small">The red-bellied black snake, the mulga, the banded krait and the three
thinly documented Australian species are at the bottom on venom and at the bottom on outcome.
A hundred bites and no deaths for the red-bellied black; tens of bites and no deaths for the
mulga. Potency and harm agree about them, and the only thing out of place is the public
estimate.</p>

<h3>The ones it does not</h3>
<p class="small">The king cobra is twenty-third of thirty on venom and kills fifty to
seventy-five per cent of untreated patients. The eastern diamondback has the weakest venom on
the entire list and remains one of the most medically serious snakes in North America. Neither
is a contradiction. Both deliver enough venom to make the deficit irrelevant: the king cobra is
the longest venomous snake alive, and the diamondback has the largest gland in this book.</p>

<p class="small">A lethal dose is a quantity. A bite is a quantity multiplied by a volume, and
a venom three hundred times weaker than the inland taipan&rsquo;s will still kill if enough of
it arrives. That is the whole of the king cobra.</p>

<h3>Why the list is still ordered this way</h3>
<p class="small">Because the alternative is worse. Ordering by delivered dose means ranking on
venom yields, a third of which nobody has measured, and it produced an arrangement that put the
mulga snake five places above where any clinical record supports. Ordering by potency uses the
one number that was actually measured, and leaves the yield to be stated in words on the page
where it matters.</p>

<p class="small">What the reader should carry away is not a number for any of these eight. It
is that the question &ldquo;which is the most venomous snake&rdquo; has an answer, the question
&ldquo;which is the most dangerous&rdquo; has a different one, and no list has ever been able
to be both.</p>

<h3>The span inside one list</h3>
<p class="small">From the inland taipan at 0.0067 mg/kg to the red-bellied black snake at
1.248, this book&rsquo;s own figures span a factor of about a hundred and eighty-six. Both
animals appear on every published list of the world&rsquo;s most venomous snakes, usually
within thirty places of each other, with nothing in the presentation to suggest that one
venom is two orders of magnitude weaker than the other.</p>

<p class="small">A ranking compresses that. It turns a quantity spanning more than two orders
of magnitude into thirty consecutive integers, and then invites the reader to care about the
difference between the twenty-seventh and the twenty-eighth. The gaps are where the
information is, and the gaps are precisely what a numbered list throws away.</p>
</div>
{foot('Reputations larger than their fangs')}
</section>""")


def two_lists():
    """Broad's real top ten beside this book's."""
    left = "".join(
        f'<tr><td class="tlrank">{i}</td>'
        f'<td class="tlname{" tlsea" if "sea snake" in cn.lower() else ""}">{cn}'
        f'<span class="tlwas">{sal:g}</span></td></tr>'
        for i, (bi, cn, sal, _c, _b, _bc) in enumerate(
            sorted(broad79.TABLE1, key=lambda r: r[2])[:10], start=1))

    rows, num = [], 0
    for n in SPINE:
        sp = next(s for s in SPECIES if s["name"] == n)
        if n in SEA_SNAKES:
            rows.append(f'<tr><td class="tlrank">~</td>'
                        f'<td class="tlname tlsea">{n}</td></tr>')
        else:
            num += 1
            rows.append(f'<tr><td class="tlrank on">{num}</td>'
                        f'<td class="tlname">{n}</td></tr>')
    right = "".join(rows)

    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; the two top tens</p>
<h2>What this book changes</h2>
<p class="small" style="margin-bottom:3mm;">On the left, the ten most lethal venoms in Broad,
Sutherland and Coulter&rsquo;s table, saline column, as they printed them [Bro79]. On the
right, the ten most venomous land snakes once figures are rescored for human biochemistry, with
the sea snakes that fall in the same range shown unnumbered where they belong.</p>

<div class="twolists">
  <div><div class="tlhead">Broad 1979, top ten</div><table>{left}</table></div>
  <div><div class="tlhead">This book</div><table>{right}</table></div>
</div>

<div class="cols2" style="margin-top:4mm;">
<h3>Four of his ten are tiger snakes</h3>
<p class="small">Mainland, Reevesby Island, Western Australian and Chappell Island, measured
separately and spanning 0.118 to 0.338 mg/kg. Every modern list collapses them into one entry,
which frees three places near the top. What fills those places is not in Broad.</p>

<h3>One of his ten is a sea snake</h3>
<p class="small">The beaked sea snake, sixth. The popular rankings put five sea snakes in their
top ten and cite this paper for all of them. Four of those five were never tested in it.</p>

<h3>Six of our ten were not measured by him</h3>
<p class="small">The many-banded krait, Malayan krait, common krait, monocled cobra, black
mamba and saw-scaled viper are all absent from the study. They are in this book on figures from
elsewhere, and their presence in a list headed by his name is the thing this chapter is
objecting to.</p>

<h3>What the comparison is really showing</h3>
<p class="small">Not a reordering. Two different sets of animals, one measured in a single
laboratory under one protocol in 1979, the other assembled over decades from whatever figures
were available, both circulating under the same citation.</p>
</div>
{foot('The measurement')}
</section>""")


def self_immunisation():
    """The hyperimmune donor, and what his antibodies did to the antivenom problem."""
    return attach_refs(f"""<section class="page">
{run('Mechanisms', TITLE)}
<p class="kicker">Mechanisms &middot; the myth that is almost true</p>
<h1 style="margin-bottom:2mm;">Self-immunisation</h1>
<p class="small" style="margin-bottom:3.5mm;">That a person can make themselves immune to
snakebite is one of the oldest claims in the subject and one of the most reliably ridiculed.
It is also, in a narrow and recent sense, correct.</p>

<div class="cols2">
<h3>What was actually done</h3>
<p class="small">Over eighteen years Tim Friede, an American snake keeper, self-immunised more
than 850 times with escalating doses of venom from nineteen species, and took 202 bites from
live snakes [Gla25]. Press accounts of the figures differ &mdash; sixteen species and some six
hundred doses are also reported &mdash; but the order of magnitude is not in dispute, and
neither is the fact that several of the species involved would reliably kill a horse.</p>

<p class="small">A vaccine company in San Francisco was looking for exactly such a person. Its
founder has said he had been telephoning vivaria in the hope of finding a researcher with
repeated accidental exposures, and found Friede instead.</p>

<h3>What came out of it</h3>
<p class="small">Two broadly neutralising antibodies isolated from his blood, combined with
varespladib &mdash; the small-molecule phospholipase inhibitor that appears elsewhere in this
book &mdash; protected mice against whole venom from thirteen of nineteen species tested,
among them the black mamba, the king cobra and the tiger snakes [Gla25]. All three are in this
book, two of them in the top ten.</p>

<p class="small">Antivenom manufacture has barely changed in a century: a horse or a sheep is
immunised with venom from one species, and its antibodies are harvested. The result is
protection across a narrow taxonomic range, which is why the saw-scaled viper has antivenoms
that work for some populations and not others, and why no antivenom tested fully protected
against South African black mamba venom. A single preparation covering thirteen species across
two continents is a different kind of object.</p>

<h3>The qualifications</h3>
<p class="small">It is not universal. Six of the nineteen were not protected, and the vipers
&mdash; which account for most of the world&rsquo;s snakebite deaths &mdash; are the stated
next problem rather than a solved one.</p>

<p class="small">And it was demonstrated in mice. A human-derived antibody, raised in the only
human who could have raised it, was validated by survival of laboratory rodents given laboratory
doses. The argument of this book is not that such experiments are worthless. It is that what
they measure has to be stated precisely, and that the step from a mouse surviving a measured
dose to a person surviving a bite is a step, not an identity.</p>

<h3>What the myth gets wrong</h3>
<p class="small">The folk version holds that exposure confers protection on the person. It does
not, dependably: the donor sustained serious injuries in the course of this, and the
investigators have been emphatic that nobody should repeat it and that nothing further is
needed from anyone. What his exposure produced was not personal invulnerability but a set of
molecules, and the molecules are the useful part.</p>
</div>
{foot('Mechanisms')}
</section>""")


def what_venomous_means():
    """The six quantities the phrase slides between, and which one this book uses."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; what the phrase has to mean first</p>
<h2>Six things called &ldquo;most venomous&rdquo;</h2>
<p class="small" style="margin-bottom:3mm;">Before a list can be built the phrase has to be
made to mean one thing. In ordinary use it slides between at least six, and the slide is where
most of the trouble in this subject comes from.</p>

<div class="cols2">
<h3>The six</h3>
<p class="small"><b>Potency per kilogram.</b> The LD50: milligrams of venom per kilogram of
recipient needed to kill half of them. This is what the published lists measure.</p>
<p class="small"><b>Venom carried.</b> What the animal holds in its glands. A weak venom in a
large gland is a different proposition from a strong one in a small gland.</p>
<p class="small"><b>Delivered dose.</b> What a bite actually injects, which is a fraction of
what is carried and varies with the bite.</p>
<p class="small"><b>Lethal doses per bite.</b> Delivered dose divided by lethal dose: how many
times over a single bite could kill. This folds potency and volume together.</p>
<p class="small"><b>Probability of death from a bite.</b> Which adds dry bites, the speed of
the mechanism, whether it reverses, and whether a hospital is reachable.</p>
<p class="small"><b>Deaths caused.</b> Which is mostly a fact about how many people a species
meets and what medicine is available to them.</p>

<h3>Which word covers which</h3>
<p class="small">Venomous is a property of the venom, so the first is the only literal reading
of it, and this book ranks on that. Dangerous is a property of the encounter, which is the
last two. A list cannot be both, and every argument about the most venomous snake in the world
is an argument between people using different entries on this list.</p>

<h3>An LD50 is not a property of a venom</h3>
<p class="small">It is an interaction: venom, recipient species, injection route, carrier
solution, the window in which death is counted, and the choice of the median as the statistic.
Change any one and the number changes. Route alone spans two hundredfold in one species on the
following page; the carrier moves the inland taipan by a factor of two and a half and moves
the beaked sea snake the other way [Bro79].</p>

<p class="small">Two further things hide inside the abbreviation. The 50 is a median, so the
figure says nothing about the slope either side of it, and a real bite almost never delivers
the median dose. And the endpoint is death within a fixed window, usually a day, which
systematically under-weights anything that kills slowly &mdash; renal failure, rhabdomyolysis,
pituitary infarction &mdash; and scores at zero everything that maims without killing. Cobra
necrosis and the amputations that follow it do not appear in any of these numbers at all.</p>

<h3>What the figure in this book means</h3>
<p class="small">An estimated dose per kilogram of human body mass that would kill half of a
hypothetical human population, inferred from mouse data and corrected for what is known about
how each toxin class acts on human targets. There is no human LD50 for any snake, there never
will be, and that is as it should be. Every number in the right-hand column of this book is a
construct built on a measurement taken in another animal.</p>

<p class="small">Which is why the claim made here is a narrow one. That the inland taipan's
venom is far more potent against human biochemistry than the red-bellied black snake's is
defensible. That the figure is 0.0067 mg/kg is not. The sequence is worth more than the
values, and the chapters that follow are written on that understanding.</p>
</div>
{foot('The measurement')}
</section>""")


def chapter_close():
    """The chapter's conclusion. Deliberately ranks nothing."""
    return attach_refs(f"""<section class="page">
{run('The answer', CURRENT_PART[0])}
<p class="kicker">The conclusion of the chapter</p>
<h2>What the list can and cannot be asked</h2>
<p class="lede">Ten land snakes have been put in order of how venomous they are to a human
being, with five sea snakes shown where they fall in the same sequence. The remaining fifteen
are in two groups, because below the tenth the evidence stops supporting an order and a
numbered list would be inventing one.</p>

<div class="cols2">
<h3>The question the ordering answers</h3>
<p class="small">How much of this venom, per kilogram of person, would it take to kill. Nothing
else. Not how likely a bite is, not how much venom arrives, not whether a hospital is
reachable, not what the survivors are left with.</p>

<h3>The result that was not wanted</h3>
<p class="small">Rescoring the mouse figure for human biochemistry barely reorders anything.
Seven of the thirty do not move at all; most of the rest move a place or two. The corrections
are applied by toxin class, a handful of classes dominate the list, and a nearly constant
multiplier rescales every value while reordering none of them.</p>
<p class="small">Two species move for real. The saw-scaled viper rises fourteen places into the
ten, because its mechanism meets human blood quite differently from a mouse's. Russell's viper
falls nine and drops out. Everything else is noise around where it already was.</p>

<h3>What that leaves standing</h3>
<p class="small">Not the claim this book began with. The murine assay turns out to be a
reasonable proxy for how venomous a snake is to a person, which was not the expected finding
and is reported here because it is what the numbers say.</p>
<p class="small">What it is not, and has never been, is a proxy for danger. The inland taipan
heads the ordering and has killed nobody. The saw-scaled viper is tenth and kills more people
than anything else alive. Both are consistent with the sequence, because the sequence is about
venom and dying of a snake is about geography, footwear, and how far the nearest ventilator
is.</p>

<h3>Why the other fifteen are not numbered</h3>
<p class="small">Seven of them are venoms the mouse assay flatters: potent by measurement, and
blunted in a person by a mechanism aimed at tissue, a receptor we evolved against, or a time
course slow enough to outlive. Eight are simply the bottom of the list, spanning a hundred and
eighty-six fold less venom than the species at the top while appearing on the same published
rankings.</p>
<p class="small">Putting numbers on those fifteen would mean ranking on venom yields that
nobody has measured, and the differences between consecutive places would be smaller than the
error in the figures. The grouping is the honest form of the answer.</p>
</div>
{foot('The answer')}
</section>""")


# The annotated reading for section 1. Key is the reference key; the note says what
# the work is for and, where it matters, how far it has actually been checked.
SECTION1_READING = [
 ("Bro79", "The source of everything in this chapter, and the one work in it nobody "
  "involved has read. A four-page short communication in which three workers at the "
  "Commonwealth Serum Laboratories measured subcutaneous lethality in mice for the venoms "
  "they held. Reproduced second-hand it runs to twenty-four species, topped by the inland "
  "taipan at 0.025 mg/kg and ending with the olive whip snake at 714.2. Every modern "
  "ranking credits it, including rankings containing sea snakes and Asian kraits that "
  "appear nowhere near the top of the table as it has been reprinted. Obtaining the "
  "original would settle the route columns, the carrier columns and the membership, and "
  "until it is obtained this book is citing a paper for numbers that mostly reached it by "
  "other hands."),
 ("Bus95", "Prior art, and the reason this book should not claim its argument is new. A "
  "Western Australian herpetologist making the same case thirty years earlier: that the "
  "LD50 favours venoms shaped for mammal-eating snakes, that testing against fish, frogs "
  "and birds would be needed before the figure meant anything ecologically, and that even "
  "then it would not transfer to a person. He notes that mouse tissue responds some fifty "
  "times less to Sydney funnelweb venom than human or monkey tissue, and that Russell\u2019s "
  "viper and the saw-scaled vipers do not appear on the list at all. His verdict is that "
  "the measure is scientifically indefensible for the purpose it is put to."),
 ("You22", "The prey-plasma method, and the clearest demonstration that a venom is not one "
  "thing with one potency. Run across amphibian, avian, rodent and human plasma, Bitis "
  "caudalis venom accelerates clotting and builds strong stable clots in one and weak "
  "unstable ones in another at the same dose. The authors draw the conclusion this chapter "
  "is built on from their own data rather than from first principles: extrapolating animal "
  "results to human envenoming is extremely limited."),
 ("Uq25", "Reported through a university release rather than from the paper, and flagged as "
  "such. Several Asian pit viper venoms acted in a thrombin-like way on human plasma and, "
  "at the same doses, did not act that way in rodent, avian or amphibian plasma. That is a "
  "difference of kind rather than degree, and no correction factor can absorb it. It is the "
  "single most damaging result for the idea that a murine figure can be scaled into a human "
  "one."),
 ("Mor25", "Thromboelastography across every Australian brown snake species, which found a "
  "geographic split inside Pseudonaja textilis: southern snakes build strong stable clots, "
  "Queensland snakes and all other brown snakes build fast fragile ones. One species name, "
  "two venoms, an antivenom pooled from unstated origin, and clinical series that record "
  "brown snake bites without locality. The same study found the red-bellied black snake "
  "proportionally slower on rodent plasma than on frog, which is what an amphibian "
  "specialist should look like."),
 ("Jon25", "Mamba venoms tested against three African antivenoms. The antivenoms neutralise "
  "the flaccid postsynaptic component and consistently fail against a presynaptic one that "
  "produces spastic paralysis, which had been masked by the first. The authors put it as "
  "antivenom trading one paralysis for another. It also found neutralisation differing "
  "between Kenyan and South African black mamba venom, with no antivenom fully protecting "
  "against the latter."),
 ("Har21a", "The mechanism behind this chapter\u2019s receptor correction. Alpha-neurotoxins "
  "carry strongly positive surfaces to find a negatively charged target; replace a negative "
  "residue in the receptor with a positive one and the two repel. The trait has evolved at "
  "least ten separate times. Together with the N-glycosylation and arginine routes it gives "
  "four known ways for a receptor to stop binding the toxin aimed at it."),
 ("Har21b", "Primate receptors tested against five cobra venoms and two coral snakes by "
  "biolayer interferometry. Lemurs in snake-free Madagascar bind the toxins most readily, "
  "New World monkeys nearly as readily, Afro-Asian primates resist them, and the resistance "
  "is amplified further in the clade containing chimpanzees, gorillas and humans, with "
  "substitutions at positions 187 and 189 doing most of the work. It is the best evidence "
  "that the human end of this problem is not the rodent end."),
 ("Kha20", "The resistance survey, across 148 vertebrate species, 89 sequenced for the study. "
  "It finds widespread convergent evolution of the N-glycosylation form of resistance, and "
  "relatively few resistance-related mutations among mammals, with none reported in mouse or "
  "rat. It is cited here for what it does not do: nobody has tested a human receptor against "
  "a rodent one head to head, so the correction this chapter applies has a supported "
  "direction and an unmeasured size."),
 ("Zde23", "Venoms from fifteen species tested against adult and paediatric plasma, the "
  "children aged 1.3 to 4.9 years. Most venoms were equipotent on both. Russell\u2019s viper "
  "was more potent on paediatric plasma; the mulga snake was about six times more potent on "
  "adult. The paper also supplies the figure this book uses for scaling a dose to a small "
  "child: blood volume rather than body mass, about a fifth of an adult\u2019s at three years "
  "old."),
 ("Rog17", "Differential procoagulant effects across the saw-scaled vipers measured on human "
  "plasma, with antivenoms that work across narrow taxonomic ranges. The strongest support "
  "for this book\u2019s treatment of a species whose single published figure spans populations "
  "ranging from an authenticated series with no deaths to a leading cause of snakebite "
  "mortality."),
 ("Gna12", "The Sri Lankan saw-scaled viper series: forty-eight authenticated bites, "
  "seventy-one per cent with coagulopathy, and no deaths. The authors suggest the population "
  "may not be the same subspecies as those elsewhere. It is the counterweight to the "
  "species\u2019 reputation and the reason its single LD50 cannot be read as a property of the "
  "species."),
 ("Uku13", "Molecular evidence that the beaked sea snake is two convergent species. Every "
  "yield figure, every LD50 and every death attributed to it is therefore pooled across two "
  "lineages that were not distinguished until 2013."),
 ("Asp14", "The Australian Snakebite Project\u2019s brown snake series: 136 of 149 definite "
  "bites envenomed, 88 per cent, with severe envenoming in 38 per cent. Read together with "
  "the next entry it is the clearest case in the book of a figure that changes with its "
  "denominator."),
 ("Avi25", "The same question counted the other way: across 4,416 Australian hospitalisations "
  "coded as brown snake contact, 2,008 showed envenoming, about 45 per cent. A definite bite "
  "is confirmed to species, often by venom assay, so it is by construction a bite that "
  "delivered venom. Earlier drafts of this book quoted the 88 per cent without its "
  "denominator."),
 ("Gla25", "Antibodies isolated from a donor who self-immunised more than 850 times across "
  "nineteen species over eighteen years, combined with a phospholipase inhibitor, protecting "
  "mice against thirteen of nineteen venoms. Included here partly for the result and partly "
  "because a human-derived antivenom was validated by the survival of laboratory rodents "
  "given laboratory doses, which is the whole of this chapter in one sentence."),
]


def section1_reading(part, nparts, items):
    body = "".join(
        f'<div class="rdg"><div class="rdgkey">[{k}]</div>'
        f'<p class="frycite">{REFMAP.get(k, "")}</p>'
        f'<p class="small">{note}</p></div>' for k, note in items)
    if part == 1:
        head = ('<p class="kicker">Section one &middot; the reading</p>\n'
                '<h2>What this chapter rests on</h2>\n'
                '<p class="small" style="margin-bottom:0;">Sixteen works, with what each is '
                'for and how far it has actually been checked. Where a note says a paper has '
                'not been read, the book\u2019s citations of it should be read with that in '
                'mind.</p>')
    else:
        head = (f'<p class="kicker">Section one &middot; the reading, {part} of {nparts}</p>\n'
                '<h2>What this chapter rests on, continued</h2>')
    return attach_refs(f"""<section class="page">
{run('The reading', TITLE)}
{head}
<div class="cols2" style="margin-top:3mm;">{body}</div>
{foot('Section one &middot; the reading')}
</section>""")


def reading_pages():
    BUDGET = 2500
    pages, cur, w = [], [], 0
    for k, note in SECTION1_READING:
        wt = len(note) + len(REFMAP.get(k, "")) + 90
        if w + wt > BUDGET and cur:
            pages.append(cur); cur, w = [], 0
        cur.append((k, note)); w += wt
    if cur:
        pages.append(cur)
    return [section1_reading(i, len(pages), p) for i, p in enumerate(pages, start=1)]


def broad_table():
    """Table 1 of Broad 1979, as printed."""
    rows = ""
    for i, (bi, cn, sal, salci, bsa, bsaci) in enumerate(broad79.TABLE1, start=1):
        bsa_txt = f'{bsa:g} <span class="ci">({bsaci})</span>' if bsa else '<span class="ci">not done</span>'
        sal_txt = (f'&gt;{sal:g}' if salci.startswith('>') else
                   f'{sal:g} <span class="ci">({salci})</span>')
        rows += (f'<tr><td class="btn">{i}</td>'
                 f'<td class="bsp"><i>{bi}</i><span class="bcom">{cn}</span></td>'
                 f'<td class="bld">{sal_txt}</td><td class="bld">{bsa_txt}</td></tr>')
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; the table everything comes from</p>
<h2>What Broad actually measured</h2>
<p class="small" style="margin-bottom:2mm;">Twenty-five venoms, subcutaneous, in 18&ndash;21 g
mice, in two diluents, with ninety-five per cent confidence limits: Table 1 of the paper, in
the order the authors printed it [Bro79]. Every published ranking of the world&rsquo;s most
venomous snakes descends from this one page.</p>
<table class="broad">
<colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"></colgroup>
<thead><tr><th></th><th>Snake</th><th>Saline</th><th>0.1% bovine serum albumin</th></tr></thead>
{rows}
</table>
{foot('The measurement')}
</section>""")


def what_was_spliced():
    """The gap between the paper and the lists that cite it."""
    miss = "".join(f'<li>{n}</li>' for n in broad79.NOT_IN_BROAD)
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; what was added later</p>
<h2>The list nobody published</h2>
<p class="small" style="margin-bottom:3.5mm;">Set the previous page beside any modern ranking
and the differences are not small. The modern lists are not Broad&rsquo;s list with better
numbers. They are a different list wearing his citation.</p>

<div class="cols2">
<h3>Thirteen of our thirty are not in it</h3>
<p class="small">This book ranks thirty species and credits [Bro79] on eighteen of them. These
thirteen appear nowhere in the paper:</p>
<ul class="small tight">{miss}</ul>

<h3>The sea snakes</h3>
<p class="small">Two popular rankings put five sea snakes in their top ten and cite Broad.
Broad tested one, the beaked sea snake, and it came sixth at 0.164 mg/kg. Dubois&rsquo; sea
snake, the yellow-bellied sea snake, Peron&rsquo;s sea snake and the black-banded sea krait are
not in the study. Their figures come from elsewhere, unattributed, and have been absorbed into
a table that was never theirs.</p>

<h3>The tiger snakes</h3>
<p class="small">Broad measured four tiger snake populations separately &mdash; mainland,
Reevesby Island, Western Australian and Chappell Island &mdash; and they occupy four of his top
eight places, spanning 0.118 to 0.338 mg/kg, nearly threefold. Modern lists collapse them into
one line and fill the three vacated places with something else. This book does the same thing,
and its tiger snake entry is an average of animals the original authors were careful to keep
apart.</p>

<h3>What this book got wrong</h3>
<p class="small">The beaked sea snake was given here as 0.1125 mg/kg in saline. Broad prints
0.164 in saline and 0.173 in albumin, and the figures on its page have now been corrected. Our
saline value was somebody else&rsquo;s number attributed to him, which is the error of this
whole genre reproduced inside a book written to object to it.</p>

<h3>Where the extra species came from</h3>
<p class="small">Nobody says. The compilations that carry them cite Broad for the Australian
figures and then print kraits, mambas and vipers alongside without a separate source, so a
reader following the citation arrives at a paper that does not contain them. Tracing those
thirteen species to primary measurements is the largest unfinished job in this book, and until
it is done their positions rest on authority that has been misattributed for decades.</p>

<h3>Why this strengthens the case rather than weakening it</h3>
<p class="small">The objection was never that Broad measured badly. He measured twenty-five
venoms under one protocol in one laboratory and printed his confidence limits. The objection is
to what was built afterwards: a global ranking of danger, assembled from mixed sources,
collapsing populations he separated, adding species he never saw, and carrying his name.</p>
</div>
{foot('The measurement')}
</section>""")


def broad_caveats():
    """The method, and what the authors said about it themselves."""
    M = broad79.METHOD
    rows = "".join(f'<tr><td class="mk">{k}</td><td class="mv">{v}</td></tr>' for k, v in [
        ("Mice", f"{M['strain']}, {M['weight']}"),
        ("Route", M["route"]),
        ("Stock", M["stock"]),
        ("Diluents", M["diluents"]),
        ("Dose levels", M["levels"]),
        ("Animals per level", M["per_level"]),
        ("Read at", M["read_at"]),
        ("Total", M["total_mice"]),
        ("Statistic", M["statistic"]),
    ])
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; the authors&rsquo; own caveats</p>
<h2>They said it first</h2>
<p class="small" style="margin-bottom:3mm;">The uncomfortable discovery in reading the paper is
that most of this book&rsquo;s objections are in it, stated plainly by the people who did the
work.</p>

<table class="meth">{rows}</table>

<div class="cols2" style="margin-top:3.5mm;">
<h3>Four mice</h3>
<p class="small">Five dose levels, four animals at each, twenty mice per venom, read at
forty-eight hours rather than twenty-four. About five thousand mice in all. It is a careful
study and a small one, and the confidence limits in Table 1 are wide enough to overlap across
neighbouring species. The difference between fourth and fifth place on that table is not a
difference the data can carry.</p>

<h3>Why albumin</h3>
<p class="small">Not a preference. A dilute <i>Pseudonaja textilis</i> neurotoxin was being lost
by adsorption onto glass and plastic, so saline gave inconsistent results. Albumin fixed it and
raised the measured lethality up to sixfold &mdash; 7.0 &micro;g/kg in saline against 2.5 in
albumin by the subcutaneous route, 3.0 against 0.5 intravenously. The two columns of Table 1 are
not two opinions. One of them is a correction for glassware.</p>

<h3>What they wrote about the taipan</h3>
<p class="small">That there had been only one proven envenomation by the small-scaled snake,
that the patient survived after weeks critically ill, and that the species inhabits an area with
little human settlement where case reports of bites are rare. The authors of the table that made
the inland taipan famous recorded, in the same four pages, that it had never killed anyone and
lived where nobody was.</p>

<h3>And the literature they cite</h3>
<p class="small">Russell&rsquo;s 1966 paper in the same journal, <i>To be, or not to be &hellip;
the LD50</i>, alongside the observation that little uniformity exists between laboratories when
parameters for toxicity studies are chosen. The argument this book has spent a chapter making
was, in 1979, the ordinary caution of the field.</p>
</div>
{foot('The measurement')}
</section>""")


def kill_n_men():
    """Table 2, and the arithmetic it licensed."""
    rows = ""
    for sp, avg, src, tot, mx, msrc, mtot in broad79.TABLE2:
        mx_txt = f"{mx}" if mx else "not known"
        rows += (f'<tr><td class="bsp"><i>{sp}</i></td>'
                 f'<td class="bld">{avg}</td><td class="bld">{tot:,}</td>'
                 f'<td class="bld">{mx_txt}</td><td class="bld">{mtot:,}</td></tr>')
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; where &ldquo;enough to kill 100 men&rdquo; comes from</p>
<h2>Table 2, and what was done with it</h2>
<p class="small" style="margin-bottom:2.5mm;">The authors divided milked venom yields by their
own lethal doses, and printed the result as counts of mice [Bro79]. Yields are in milligrams;
the counts are total mouse LD50 doses, computed on the albumin column.</p>
<table class="broad">
<thead><tr><th>Species</th><th>Average yield</th><th>Doses</th>
<th>Maximum yield</th><th>Doses</th></tr></thead>
{rows}
</table>

<div class="cols2" style="margin-top:3mm;">
<h3>What the numbers are</h3>
<p class="small">Two hundred and seventeen thousand mice for an average inland taipan milking;
five hundred and forty-four thousand for the largest recorded. The authors are explicit that
these are mice. The unit is in the table heading and in the footnote.</p>

<h3>What became of them</h3>
<p class="small">Divide by a seventy-kilogram man instead and the figure becomes the hundred
people that every popular account now quotes. Nothing in Table 2 licenses that substitution. It
requires a human lethal dose, which does not exist, and it requires venom to divide across
bodies like a liquid rather than act on a circulation.</p>

<h3>The brown snake line</h3>
<p class="small">Worth stopping on. The average yield given for <i>P. textilis</i> is two
milligrams &mdash; the smallest on the table by a factor of seventeen &mdash; against a maximum
of sixty-seven. The species second in potency delivers least, and the span between its average
and its maximum is thirty-fold. Any arithmetic resting on a mean yield for this animal is
resting on a number that describes almost no actual bite.</p>

<h3>And the one thing Table 2 does show</h3>
<p class="small">That potency and quantity pull in different directions. The king cobra is
seventeenth on Table 1 and fourth here on average yield, because it carries 421 mg. The eastern
diamondback is last but one on potency and third on yield. Broad printed both tables on facing
pages. The genre that followed kept the first and forgot the second.</p>

<h3>The yields are not his</h3>
<p class="small">Every figure in the yield columns is attributed to somebody else, and the
attributions span half a century: Fairley and Splatt in 1929, Kellaway in 1931, Kellaway and
Thomson in 1932, Freeman and Kellaway in 1934, Campbell in 1967, Ganthavorn in 1969, Worrell in
1970, Deoras in 1971, Brown in 1973. Table 2 is a careful laboratory measurement multiplied by
numbers collected from nine sources across forty-four years, and the authors say so in the
table itself.</p>

<h3>What a count of mice is for</h3>
<p class="small">It is a ratio, and ratios are useful. It says that an inland taipan carries
roughly twenty times the mouse-lethal payload of an Indian cobra, which is a real statement
about two animals. What it cannot do is cross species. The moment the denominator changes from
a mouse to a person the numerator has to change too, and nobody knows by how much.</p>
</div>
{foot('The measurement')}
</section>""")


def which_column():
    """Saline or albumin, and what the choice does to a ranking."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; which of the two columns</p>
<h2>Saline or albumin</h2>
<p class="small" style="margin-bottom:3.5mm;">Table 1 gives two numbers for every venom and no
instruction about which to use. The published rankings have all chosen one. The authors chose
the other.</p>

<div class="cols2">
<h3>Why there are two</h3>
<p class="small">Not a comparison of conditions. A dilute <i>Pseudonaja textilis</i> neurotoxin
was giving inconsistent results in saline, because at 0.5 &micro;g/ml substantial quantities
were being lost by adsorption onto glass tubes and plastic syringes. Adding a tenth of a per
cent of bovine serum albumin stopped it, and raised the measured lethality up to sixfold: 7.0
&micro;g/kg in saline against 2.5 in albumin by the subcutaneous route, 3.0 against 0.5
intravenously. The authors then checked whether the same loss affected dilute crude venoms and
report that it did [Bro79].</p>

<h3>Which the authors used</h3>
<p class="small">Albumin. Table 2, in which they convert milked yields into counts of mouse
lethal doses, is computed on the albumin column and says so in its footnote. Having found that
saline understates lethality, they did their own arithmetic on the corrected figures.</p>

<h3>Which everyone else uses</h3>
<p class="small">Saline. The inland taipan&rsquo;s famous 0.025 mg/kg is the saline value; its
albumin value is 0.010, two and a half times more toxic. Every ranking that calls this animal
the most venomous snake in the world is quoting the column its own source treated as a
measurement artefact.</p>

<h3>It is not a constant</h3>
<p class="small">If albumin simply scaled every figure, the choice would not affect any
ordering. It does not. The ratio runs from 2.50 for the small-scaled snake down to 0.80 for the
Papuan black snake, and nine of the twenty-one comparable positions differ between the columns.
The apparent reversals &mdash; venoms that look weaker in albumin &mdash; have overlapping
confidence limits in every case but one, so they are scatter rather than chemistry. The large
falls do not: the taipan, the Western Australian tiger snake, the diamondback and the gwardar
all move by half again or more with no overlap at all.</p>

<h3>What this book now does, and the price of it</h3>
<p class="small">Albumin, where it exists. Four of Broad&rsquo;s twenty-five have no albumin
figure &mdash; Collett&rsquo;s snake, the small-eyed snake, the spotted snake and
<i>Bothrops atrox</i> &mdash; and those keep their saline value, marked.</p>
<p class="small">The cost is real and worth stating. Thirteen of the thirty species ranked here
are not in Broad at all, and their figures come from compilations that do not say which diluent
produced them. Correcting seventeen species upward while thirteen stay where they were does not
make the ranking cleaner; it makes it inconsistent in a new direction. Membership of the top ten
survives the change, but the order inside it does not: the coastal taipan and the Malayan krait
trade places, as do the common krait and the monocled cobra, and two sea snakes move within the
sequence. Those swaps are small, they are between species whose confidence limits overlap, and
not one of them is a biological finding.</p>
</div>
{foot('The measurement')}
</section>""")


def one_laboratory():
    """Where every figure for the top-ranked snake comes from."""
    return attach_refs(f"""<section class="page">
{run('The measurement', TITLE)}
<p class="kicker">The measurement &middot; one snake, one laboratory</p>
<h2>The rank is safe. The number is not.</h2>
<p class="small" style="margin-bottom:3.5mm;">A reader comparing this book&rsquo;s table with the
1979 one will not find the snake at the top of Broad&rsquo;s list anywhere in ours. It is there.
It is first in both. Only the name has changed.</p>

<div class="cols2">
<h3>Two names, one animal</h3>
<p class="small">Broad&rsquo;s <i>Parademansia microlepidotus</i>, the small-scaled snake, is the
inland taipan, <i>Oxyuranus microlepidotus</i>. <i>Parademansia</i> was erected for it when it was
thought distinct enough to stand alone, and sunk back into <i>Oxyuranus</i> with the other taipans
in 1981 [Cov81]. The common name went with the genus. The most-quoted animal in toxinology
spent its most-quoted decade under a name no one now uses.</p>

<h3>Every figure, one laboratory</h3>
<p class="small">The three numbers that circulate for this species &mdash; 0.010 in albumin, 0.025
in saline, 0.013 intravenously &mdash; are usually given as though they were three findings. The
two subcutaneous figures are Broad&rsquo;s two columns. The intravenous figure is referenced to
Sutherland&rsquo;s <i>Australian Animal Toxins</i> [Sut83], and Sutherland is Broad&rsquo;s second
author. One laboratory, the Commonwealth Serum Laboratories, one group, one decade. A companion paper
on this venom appeared the same year, in the <i>Memoirs of the Queensland Museum</i>, under four
authors drawn from the same two institutions [Bro79b]. More papers, not more laboratories.</p>
<p class="small">The one later measurement that looks like a replication is not one. A 2014
antivenom study reports 0.0225 mg/kg for this venom, which is close enough to Broad to look like
confirmation, but it was an intraperitoneal dose level chosen as three quarters of an anticipated
LD50 of 0.03 taken from the literature, with four mice to a level and no statistics; the authors
call the result semi-quantitative and note that the end point for this venom was not clear
[Bar14]. Forty-seven years after Broad, no second laboratory has run the subcutaneous assay.</p>

<h3>What the two columns do and do not unsettle</h3>
<p class="small">Not the rank. Both columns place this snake first, and in both the gap to the
eastern brown snake is wide with no overlap at all: 0.020&ndash;0.029 against 0.041&ndash;0.065 in
saline, 0.007&ndash;0.014 against 0.033&ndash;0.051 in albumin. Whichever diluent is read, the
animal wins by two to four times, and no choice between the columns can move it.</p>
<p class="small">The number, entirely. Two values differing by two and a half times are both
offered as the lethal dose of the most venomous snake in the world, and the popular figure is the
one its own authors treated as an artefact.</p>

<h3>The interval is narrower than the uncertainty</h3>
<p class="small">Twenty mice carried this venom: five dose levels, four animals to a level, read
once at forty-eight hours, from a single pool, on a single occasion, in 1979. The interval printed
beside 0.025 describes how precisely that one experiment located its own midpoint. It says nothing
about a different pool, a different season, a different colony or a different laboratory, and the
same substance assayed in two laboratories has been found to differ by three to elevenfold.</p>
<p class="small">Broad&rsquo;s own pair of columns is the demonstration. Changing nothing but the
diluent moved the answer two and a half times, further than the confidence limits on either
reading, in one laboratory on one venom. The published interval is not wrong. It is answering a
narrower question than the one it is quoted for.</p>
</div>
{foot('The measurement')}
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
        "The ten most venomous land snakes",
        "Ten land snakes, and five at sea",
        "This is a ranking of venom, not of danger. Each species carries an estimated human "
        "LD50 derived from its murine figure and what is known about how its toxins act on a "
        "human being, and the sequence runs from the lowest upward. Only land snakes are "
        "numbered. The five sea snakes that fall inside the same range are shown where they "
        "belong in it, unnumbered, because a ranking of snakes a person might meet and a "
        "ranking of venoms are not the same list.",
        [("Why venom and not danger",
          "Whether anyone has died of a species tells you where it lives and who fishes "
          "there, not what its venom does. The most venomous snake on earth might be on a "
          "mountain nobody climbs. So the question here is what a milligram of this venom "
          "does to a human kilogram, and nothing else."),
         ("The result that was not expected",
          "Rescored for human biochemistry, the order barely moves. Seven of the thirty do "
          "not shift at all and most of the rest shift by one or two places. The mechanism "
          "corrections are applied by toxin class, the list is dominated by a few classes, "
          "and a near-constant multiplier rescales every figure without reordering any of "
          "them."),
         ("What that means",
          "The murine assay is a reasonable proxy for how venomous a snake is to a person. "
          "It is not, and never was, a proxy for how dangerous one is. Those two claims have "
          "been conflated for forty-five years, and separating them costs the published list "
          "almost nothing in sequence and everything in meaning."),
         ("The two that do move",
          "The saw-scaled viper rises fourteen places, from twenty-ninth on the murine "
          "figure to tenth here, which is the only species whose mechanism genuinely "
          "overrides the mouse. Russell&rsquo;s viper falls nine and drops out of the ten "
          "altogether. Everything else is noise around its original position."),
         ("The sea snakes",
          "Three of them sit inside the top eight on venom alone, and Dubois&rsquo; sea "
          "snake is second on the entire list. Not one of the five has a documented human "
          "fatality. That is a statement about where sea snakes live and what they eat, and "
          "this page is deliberately not letting it change their position."),
         ("What the numbers rest on",
          "Six of the thirty correction factors are anchored to a species with a published "
          "human lethal dose. The other twenty-four borrow theirs from a related mechanism "
          "class. And the published human figures they are anchored to are not LD50s at all "
          "&mdash; some authors mean the smallest dose known to have killed, others a dose "
          "at which death is likely. The sequence is more trustworthy than the values."),
         ("What the numbering does not say",
          "That the first is worse to meet than the tenth. The inland taipan heads the list "
          "and has killed nobody; the saw-scaled viper is tenth and kills more people than "
          "anything else alive. Both facts are compatible with the ordering because the "
          "ordering is about venom, and meeting a snake is about geography."),
         ("Why the kraits do well here and the cobras badly",
          "Three of the four kraits are in the top ten and all four cobras are outside it. "
          "Krait venom is built almost entirely from toxins aimed at the nerve terminal, so "
          "nearly every milligram counts toward the lethal dose. A cobra spends much of its "
          "venom on tissue, and the assay charges it for the whole gland.")],
        "The ten most venomous land snakes")


def open_lowld50():
    return _opener(
        "Dangerous to mice not to men",
        "Seven the assay overstates",
        "These seven carry estimated human LD50s between 0.12 and 0.22 mg/kg, which is "
        "genuinely venomous, and none of them kills at anything like the rate that implies. "
        "What separates them from the ten above is not potency but what the venom does once "
        "it is in.",
        [("The cobras",
          "The Cape cobra and the Indian cobra are potent by any measure and both are "
          "survived by most untreated patients. Much of a cobra&rsquo;s venom mass is "
          "cytotoxic: it destroys tissue rather than life, and the harm it leaves behind is "
          "amputation and debridement. The fraction that is aimed at the nervous system "
          "meets a human receptor carrying an evolved resistance to precisely those "
          "toxins."),
         ("Russell&rsquo;s viper",
          "The largest single fall in the book, nine places, and out of the ten. Its venom "
          "is less potent against human biochemistry than the mouse suggests, and it kills "
          "through the kidneys and the pituitary over days rather than hours. It also kills "
          "more people than almost any snake alive, which is a fact about how many it "
          "meets."),
         ("The common death adder",
          "Potent, and almost perfectly reversible. Postsynaptic blockade occupies the "
          "receptor rather than destroying the nerve terminal, so antivenom lifts it and "
          "survivors usually recover completely. Treated mortality is close to zero."),
         ("The three brown-snake relatives",
          "The gwardar, the dugite and the lowland copperhead all have potent venom and all "
          "sit at ten per cent untreated or below, the copperhead at about one. Their "
          "clinical problem, where there is one, is kidney injury in a minority rather than "
          "sudden collapse."),
         ("The common thread",
          "Each of these is a venom whose potency is real and whose lethality is blunted by "
          "something the assay cannot see: a mechanism aimed at tissue, a receptor we have "
          "evolved against, a time course slow enough to outlive, or a blockade that lifts."),
         ("Why the section is not called harmless",
          "Every species on this page can put a person in hospital and four of them can put "
          "one on dialysis. Russell&rsquo;s viper alone accounts for an enormous share of "
          "the world&rsquo;s snakebite deaths. The claim is narrower: that a mouse would "
          "rank them higher than their effect on a human being warrants."),
         ("The one that should trouble the reader",
          "The common death adder is the cleanest case in the book of a potent venom made "
          "survivable, and the thing that made it survivable is a bandage, a ventilator and "
          "an Australian antivenom. Untreated it still kills thirty to fifty per cent. This "
          "page is about biochemistry, and biochemistry is not the only thing standing "
          "between these venoms and the people they reach.")],
        "Dangerous to mice not to men")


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
    ("Where do the non-Broad figures actually come from?",
     "The paper has now been read and contains twenty-five venoms, subcutaneous only, in two "
     "diluents. Thirteen of the thirty species this book ranks are absent from it, and their "
     "murine figures are carried here on a Wikipedia compilation that cites Broad. Tracing "
     "each of those thirteen to a primary source is the largest remaining job in the book."),
    ("Is the intravenous reversal real?",
     "Broad reports subcutaneous only. The claim that the eastern brown snake outranks the "
     "inland taipan intravenously therefore does not come from this paper and needs its own "
     "source before the page that makes it can stand."),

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
