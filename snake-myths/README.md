# snake myths - busted

*Two things everyone knows about venomous snakes, and why neither is true.*

A 118-page A4 book. **[Read the PDF](snake-myths-busted.pdf)**

This folder is the whole of the former `Busting-snake-myths` repository: the book, its build
source, and the two source documents the argument rests on.

## What the book argues

**Section 1 — LD50 is not accurate.** The murine subcutaneous LD50 is a real measurement of a
real property, and it is not a measurement of danger to a human being. Thirty species are taken
in the order the published ranking gives them, and reordered by a different question: thirty
snakes in thirty jars, one of them is going to bite you, the bite is a wet one, and which do
you least want it to be.

That question is answered by a derived figure rather than a judgement. A human lethal dose is
estimated for each species — from the published clinical figure where one exists, and otherwise
by scaling the murine dose and applying a correction factor for mechanism. The correction
factor is calibrated, not asserted: six species have both a murine figure and a published human
lethal dose, which gives `k = HLD / (murine × 70)`. The geometric mean is 0.20, so a person is
about five times more susceptible than naive scaling implies. The spread across mechanisms is
sixty-fold, which is the argument: no single factor can repair the list. Ranking is then by
lethal doses per bite — delivered dose over human lethal dose — so that toxicity and volume
trade against each other, which the published list cannot represent.

The derived ranking is marked **work in progress**. A third of the venom yields are estimates,
half the correction factors are borrowed rather than anchored, and the model over-predicts
death wherever it can be checked. Those limits are stated on the list itself.

**Section 2 — False danger.** Wagler's pit viper, whose waglerin-1 binds the mouse receptor
interface about a hundred times more tightly than the human equivalent, against 120 documented
human bites that produced pain and swelling. Then the coral snakes: two elapid radiations
converged on the banding and only one converged on the venom. The chapter ends on *Calliophis*,
the creatine kinase question, and the toxin making up a quarter of that venom that has never
been shown to do anything.

## Layout

```
build.py          assembles the HTML and renders it to PDF with Chromium
species.py        the thirty species, and the references cited throughout
species_extra.py  merged entries, case records and detailed case studies
derive.py         the human lethal dose model and its calibration
ledger.py         per-species exposure and outcome estimates
annot.py          the annotations on the published murine list
jars.py           per-species verdicts under the jars criterion
human.py          speculative human estimates, keyed by species name
essays.py         Wagler's pit viper and the mechanism pages
coralsnakes.py    the coral snake chapter
sources/          the two documents the last chapter rests on
```

Build with `python3 build.py`. Needs Chromium or Chrome on the PATH, plus `pypdf`.

## Sources

- `sources/calliotoxin-characterised.md` — *Creatine kinase elevation in Calliophis
  envenoming*, revision 3, 7 October 2026. The analysis behind the last five pages of the coral
  chapter and the appendix. Cited in the book as **[Hen26]**.
- `sources/toxins-18-00177-calliophis-bites-case-studies.pdf` — Tansuwannarat et al., *Toxins*
  2026;18(4):177, the Thai cohort of 52 authenticated Asian coral snake bites. Open access,
  reproduced under its own licence. Cited as **[Tan26]**.

## Known gaps

Listed in the book's own *Open questions* pages, and worth repeating here: several coral snake
references carried over from the calliotoxin analysis are marked "as cited in" and have not
been checked against the originals; the Arroyo phospholipase paper needs its journal and year;
the krait reference [Kra24] carries an unverified author list.
