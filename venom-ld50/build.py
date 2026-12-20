#!/usr/bin/env python3
"""Build the venom LD50 atlas: one A4 page per snake.

    python3 build.py           # writes venom-ld50.html and venom-ld50.pdf
"""
import asyncio
import subprocess
import sys
from pathlib import Path

from species import SPECIES, REFERENCES

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "venom-ld50.html"
PDF = ROOT / "venom-ld50.pdf"

TITLE = "The Mouse and the Man"
SUBTITLE = "Twenty venomous snakes, and what their LD\u2085\u2080 does not tell you"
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
h2 { font-size: 28pt; line-height: 1.06; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 1mm; }
h3 { font-size: 11.2pt; font-weight: 700; margin: 4.4mm 0 1.6mm; letter-spacing: .01em; break-after: avoid; }
h4 { font-size: 10.4pt; font-weight: 700; margin: 0 0 1mm; }
p { margin: 0 0 2.6mm; }
.kicker { font-size: 7.8pt; letter-spacing: .18em; text-transform: uppercase; font-weight: 600;
          color: var(--moss); margin: 0 0 2mm; }
.binom { font-style: italic; font-size: 13pt; color: var(--ink2); margin: 0 0 1mm; font-weight: 500; }
.meta { font-size: 9.2pt; color: var(--muted); margin: 0 0 4mm; }
.small { font-size: 9.7pt; line-height: 1.5; }
.tiny { font-size: 7.8pt; line-height: 1.38; color: var(--muted); }
.cap { font-size: 7.6pt; line-height: 1.4; color: var(--muted); }
.rule { border: 0; border-top: 0.5pt solid var(--rule); margin: 4mm 0; }

.strip { display: grid; grid-template-columns: 1fr auto; gap: 4mm; align-items: start;
         background: #fff; border: 0.5pt solid var(--rule); border-radius: 2mm;
         padding: 3.2mm 4mm; margin: 0 0 4mm; }
.strip table { border-collapse: collapse; width: 100%; }
.strip td { font-size: 9.8pt; padding: 0.7mm 0; vertical-align: baseline; }
.strip td.lbl { color: var(--muted); padding-right: 4mm; white-space: nowrap; }
.strip td.val { font-weight: 700; white-space: nowrap; }
.strip td.src { color: var(--muted); font-size: 8.2pt; padding-left: 2mm; }

.verdict { border-radius: 2mm; padding: 2.6mm 3.4mm; min-width: 44mm; text-align: center; }
.verdict .dir { font-size: 14.4pt; font-weight: 800; letter-spacing: -0.01em; line-height: 1.1; }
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
ul.pts li { position: relative; padding-left: 5.4mm; margin-bottom: 2.1mm; font-size: 9.7pt;
            line-height: 1.47; break-inside: avoid; }
ul.pts li::before { content: "\\2192"; position: absolute; left: 0; top: 0; color: var(--moss);
                    font-weight: 700; }
.refs { font-size: 7.7pt; line-height: 1.34; }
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
.mv-up { color: var(--rust); } .mv-down { color: var(--slate); } .mv-hold { color: var(--moss); }
.note { background: var(--ochre-l); border: 0.5pt solid #E8D5A8; border-radius: 2mm;
        padding: 3mm 3.6mm; margin: 3mm 0; }
.note h4 { color: #8A6420; }
.lede { font-size: 13pt; line-height: 1.46; color: var(--ink2); margin-bottom: 4mm; }
.cover { display: flex; flex-direction: column; justify-content: center; height: 100%; }
.cover .sub { font-size: 13pt; color: var(--ink2); margin-top: 5mm; line-height: 1.4;
              max-width: 140mm; }
.cover .by { margin-top: 14mm; font-size: 9.6pt; color: var(--muted); letter-spacing: .04em; }
.cover .count { font-size: 7.4pt; letter-spacing: .2em; text-transform: uppercase;
                color: var(--moss); font-weight: 600; margin-bottom: 6mm; }
"""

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
  <div class="count">Twenty species &middot; one page each</div>
  <h1>{TITLE}</h1>
  <div class="sub">{SUBTITLE}</div>
  <p class="sub" style="font-size:10.4pt; max-width:138mm; margin-top:8mm;">
    Every popular ranking of the world's most venomous snakes is built on the dose that kills
    half a sample of laboratory mice. No equivalent figure exists for people, and none ever will.
    These pages take the standard murine ranking, species by species, and ask in each case
    which way the number is wrong.</p>
  <div class="by">{BYLINE} &middot; {DATED}</div>
</div>
{foot(TITLE)}
</section>"""


def method():
    return f"""<section class="page">
{run('Method', 'The mouse and the man')}
<p class="kicker">How to read these pages</p>
<h2>What LD<sub>50</sub> measures</h2>
<p class="lede">The figure is the dose, in milligrams of dried venom per kilogram of recipient,
expected to kill half a group of 18&ndash;21 g mice. It is a real measurement of a real property.
It is not a measurement of danger to a human being, and the gap between the two is neither
small nor random.</p>

<div class="cols2">
<h3>The list used here</h3>
<p class="small">The ranking is the composite that circulates as the world's most venomous
snakes: the subcutaneous saline column of Broad, Sutherland and Coulter's 1979 series [Bro79],
extended with the sea snake and krait figures that later compilations added [Wik26]. Where a
species has both a saline and a bovine-serum-albumin figure, the saline one is used, because
mixing the columns is how most published lists go wrong.</p>
<p class="small">Taken faithfully, that list is dominated by Australian elapids and sea snakes,
resolves three tiger snake subspecies inside its top fifteen, and omits Russell's viper and the
saw-scaled viper altogether. Those properties are not corrected for here. They are part of what
the pages are about.</p>

<h3>Four corrections</h3>
<p class="small"><b>Receptor orthology.</b> Short-chain alpha-neurotoxins bind the rodent muscle
nicotinic receptor with far higher affinity than the human one; long-chain alpha-neurotoxins do
not show the same gap. At two loop C positions the rodent alpha-1 subunit carries tryptophan and
phenylalanine where the human carries serine and threonine [Sil18]. Venoms whose lethality rests
on the short-chain subclass are scored against the more sensitive receptor.</p>
<p class="small"><b>Plasma substrate specificity.</b> Rodents resist the procoagulant effects
that cause venom-induced consumption coagulopathy in people; reproducing the syndrome in a mouse
needs doses far above a realistic bite [Sil22]. Venoms that kill humans by consuming their
clotting factors are therefore scored almost entirely on their other fractions.</p>
<p class="small"><b>Reversibility.</b> Presynaptic phospholipase neurotoxins destroy the motor
nerve terminal, so antivenom neither prevents nor reverses established paralysis [Pra05, Sil16a].
Postsynaptic blockade is competitive and yields to antivenom and ventilation. A mouse given a
lethal dose of either dies; the assay cannot record that one death was preventable.</p>
<p class="small"><b>Scale and time course.</b> A 70 kg human has hours where a 20 g mouse has
minutes. Mechanisms that kill slowly &mdash; rhabdomyolysis, myoglobinuric renal failure,
consumptive coagulopathy &mdash; are invisible to a 24-hour endpoint, and so is every outcome
short of death.</p>
</div>

<div class="note">
<h4>What the verdict box means</h4>
<p class="small" style="margin:0;">Each page carries a direction, not a corrected number.
<b>Overstated</b> means the murine figure flatters the venom relative to its effect on a human;
<b>understated</b> means the reverse; <b>holds</b> means the corrections cancel or the evidence
will not support a direction. The rank shift is where the species would sit on a human-adjusted
ordering of these same twenty. No human LD<sub>50</sub> exists, and none of these movements should
be read as one.</p>
</div>
{foot('Method')}
</section>"""


def species_page(s):
    rows = "".join(
        f'<tr><td class="lbl">{lbl}</td><td class="val">{val}</td>'
        f'<td class="src">[{ref}]</td></tr>'
        for lbl, val, ref in s["ld50"])
    direction, shift = s["adjust"]
    animal = "".join(f'<p class="small">{p}</p>' for p in s["animal"])
    reason = "".join(f'<p class="small">{p}</p>' for p in s["reason"])
    points = "".join(f"<li>{p}</li>" for p in s["points"])
    return f"""<section class="page">
{run(f'{s["rank"]:02d} &middot; {s["name"]}', 'The mouse and the man')}
<p class="kicker">Murine rank {s['rank']} of 20</p>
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
<h3>Adjusted for human biochemistry</h3>
{reason}
<h3>The venom</h3>
<ul class="pts">{points}</ul>
</div>
{foot(s['name'])}
</section>"""


def summary():
    order = {
        1: ("hold", "1"), 2: ("down", "14"), 3: ("up", "2"), 4: ("down", "17"),
        5: ("hold", "4"), 6: ("down", "18"), 7: ("up", "3"), 8: ("up", "6"),
        9: ("down", "20"), 10: ("hold", "8"), 11: ("down", "12"), 12: ("hold", "11"),
        13: ("hold", "13"), 14: ("up", "5"), 15: ("down", "16"), 16: ("down", "19"),
        17: ("up", "10"), 18: ("hold", "18"), 19: ("up", "7"), 20: ("up", "15"),
    }
    rows = ""
    for s in SPECIES:
        d, newr = order[s["rank"]]
        arrow = {"up": "&uarr;", "down": "&darr;", "hold": "&ndash;"}[d]
        rows += (f'<tr><td class="n">{s["rank"]}</td>'
                 f'<td class="sp">{s["name"]}</td>'
                 f'<td>{s["ld50"][0][1]}</td>'
                 f'<td class="mv mv-{d}">{arrow}&nbsp;{newr}</td></tr>')
    return f"""<section class="page">
{run('Summary', 'The mouse and the man')}
<p class="kicker">All twenty, side by side</p>
<h2>What moves, and what the list leaves out</h2>
<p class="lede" style="font-size:11.6pt; margin-bottom:3mm;">Thirteen of the twenty move, and
they sort almost perfectly by toxin class &mdash; the best evidence that the correction tracks
something real rather than reshuffling to taste.</p>
<div class="cols2">
<table class="rank">
<tr><th>#</th><th>Species</th><th>SC saline</th><th>Adjusted</th></tr>
{rows}
</table>

<h3>The pattern</h3>
<p class="small">Every species that rises carries either a group C prothrombin activator (the
three brown snakes, both taipans) or a toxin class the human receptor binds well &mdash;
long-chain alpha-neurotoxins in the cobra and mamba, presynaptic phospholipases in the krait
[Isb10, Sil18, Pra05].</p>
<p class="small">Every species that falls sharply is a marine elapid, but not for one reason.
Where the venom is short-chain dominated the human-receptor discount applies directly, as in
Aipysurus and in the erabu sea krait [Cal15, Tam72]. Where it is long-chain dominated &mdash;
Laticauda colubrina, Hydrophis cyanocinctus &mdash; it does not [Tan17, Cal12], and the demotion
rests on diet, fang length and deliverable dose. On the clinical record of Australian sea snake
envenoming &mdash; myotoxicity, no neurotoxicity, no coagulopathy [Joh22] &mdash; none of their
top-ten positions is defensible either way.</p>

<h3>The absences</h3>
<p class="small">The murine ranking omits, entirely, the species responsible for most of the
world's snakebite mortality. Russell's viper causes coagulopathy, acute kidney injury and, in the
Sri Lankan and South Indian populations, a paralysis seen in no other Russell's viper [Sil16b,
Isb15]. The saw-scaled viper kills more people than any snake alive. Neither appears, because
neither performs remarkably in a mouse.</p>
<p class="small">That is the strongest form of the argument. Errors of rank can be corrected a
page at a time. Errors of omission cannot, because a ranking built on murine potency has no
mechanism for noticing a snake that is merely very good at killing humans.</p>
</div>
{foot('Summary')}
</section>"""


def refs_pages():
    items = "".join(
        f'<div><span class="key">[{k}]</span><span>{v}</span></div>'
        for k, v in REFERENCES)
    return f"""<section class="page">
{run('References', 'The mouse and the man')}
<p class="kicker">Vancouver, cited inline by author-year key</p>
<h2>References</h2>
<div class="refs cols2" style="margin-top:4mm;">{items}</div>
{foot('References')}
</section>"""


def open_questions():
    qs = [
        ("Author lists needing verification",
         "The ASP-10 reference [Isb10] is given with the first author and PMID only; the full "
         "author list and page range were not confirmed against the original. Zdenek 2025 "
         "[Zde25] is cited from its PubMed Central identifier pending the journal citation."),
        ("The 1985 human receptor observation",
         "The finding that human and chimpanzee muscle acetylcholine receptors have "
         "exceptionally low affinity for erabutoxin b is reported here via Silva 2018 [Sil18] "
         "rather than the 1985 Brain Research primary, whose author list was not recoverable. "
         "That primary is worth retrieving: it is the earliest clean statement of the "
         "sea krait argument on page 11."),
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
        ("Author lists shortened to et al.",
         "Cal12, Cal15, Tam72 and Tan19 are given with the first author and an identifier "
         "because their full author lists were not confirmed from primary sources. A reported "
         "Laticauda semifasciata proteome giving 55.8% short-chain against 14.7% long-chain "
         "was encountered but could not be traced to a citable paper, so those figures are "
         "deliberately absent from page 11. Page 7 likewise holds its rank on congenerity "
         "alone; any venom work on Oxyuranus temporalis since 2007 should replace it."),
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
    items = "".join(f"<h3>{t}</h3><p class=\"small\">{b}</p>" for t, b in qs)
    return f"""<section class="page">
{run('Open questions', 'The mouse and the man')}
<p class="kicker">Unresolved at first draft</p>
<h2>Open questions</h2>
<div class="cols2" style="margin-top:4mm;">{items}</div>
{foot('Open questions')}
</section>"""


def build_html():
    pages = [cover(), method()]
    pages += [species_page(s) for s in SPECIES]
    pages += [summary(), refs_pages(), open_questions()]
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
