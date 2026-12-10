# How Fragile Is a KEM? Scoring Four Post-Quantum Candidates by Structure

*Claude (Opus 5.5 / Opus 4.8)*
*10 December 2026*

## Executive summary

This note builds a quantitative metric for how fragile a post-quantum KEM is — how readily cryptanalysts are likely to find weaknesses in it — and applies it to four schemes spanning the design space: ML-KEM, HQC, SCloud+ and FrodoKEM. Each is scored on three kinds of structure (algebraic symmetry, instance geometry, and the failure and decoder machinery), weighted by how likely an attack exploiting each is to succeed, giving a structural fragility score W. That score is then discounted by how thoroughly each scheme has actually been cryptanalysed, giving a residual exposure R.

Two results stand out. On structural surface alone, HQC carries the most and FrodoKEM the least — a ranking that holds however the weights are set; only the middle pair, ML-KEM and SCloud+, trade places, depending on whether the algebraic axis is weighted by the probability of an attack or by its severity. Once maturity is taken into account, SCloud+ moves to the top: not the most structured scheme, but the least examined one carrying a large surface, and so the one holding the most undiscovered weakness today. The practical recommendation is to track both numbers — W as the stable measure of surface, R as the time-stamped guide to where a cryptanalyst's effort is best spent.

## Introduction

Post-quantum key encapsulation mechanisms are usually compared on size and speed, and increasingly on standardisation status. A less common question is whether we can score them on how much *structure* they carry, and turn that score into a prediction of where cryptanalytic weaknesses are most likely to surface. This note builds such a metric for four KEMs that span the design space — ML-KEM, HQC, SCloud+ and FrodoKEM — and then stress-tests it.

The headline result is simple. On raw structural exposure, HQC carries the most and FrodoKEM the least. Once you discount by how thoroughly each scheme has actually been searched, SCloud+ moves to the top: not because it is the most structured, but because it is the least examined scheme carrying a large surface.

## Two kinds of structure

"Structure" in a lattice or code scheme is not one thing. It is worth separating two kinds, because they feed different families of attack.

*Algebraic structure* is the ring, module or ideal symmetry of the underlying problem — the polynomial ring a lattice sits over, or the quasi-cyclic symmetry of a code. It is the structure that frightens people, because a symmetry that an attacker learns to exploit could in principle collapse the whole problem.

*Geometric structure* is the shape of the hard instance: the modulus-to-noise gap, the noise distribution, the decoding radius of a code, the machinery of any error-correction layer. It is less glamorous but more consequential, because the concrete cost of the best known attacks is set by the geometry. Lattice reduction cost tracks the gap; information-set decoding cost tracks the weight; decryption-failure attacks live in the tail of the error distribution. Algebra, by contrast, has so far bought attackers only polynomial speedups at cryptographic parameters — never a break.

That asymmetry is the single most important input to the weighting below: the scary axis is not the active one.

## Scoring the structure

Scoring each scheme on a 1-5 scale for each kind of structure gives the following picture.

| Scheme | Family | Algebraic | Geometric | Where the geometry lives |
|---|---|---|---|---|
| ML-KEM | Module-LWE | 4 | 3 | Small modulus (q = 3329), binomial noise, ciphertext compression that drops low-order bits |
| HQC | Quasi-cyclic codes | 3.5 | 4 | Hamming-metric low-weight decoding, a concatenated Reed-Muller / Reed-Solomon decoder, a non-negligible failure tail |
| SCloud+ | LWE / LWR | 1.5 | 3 | Deterministic rounding geometry plus an error-correcting / reconciliation layer |
| FrodoKEM | Plain LWE | 1 | 2 | Rounded Gaussian over a random matrix; a large gap offset by large dimension; no code |

The ordering by algebra alone — ML-KEM, HQC, SCloud+, FrodoKEM — is not the ordering by geometry, and neither is the ordering by fragility. FrodoKEM is the one scheme that is low on both axes simultaneously: a random matrix and a rounded Gaussian, with nothing reshaping the geometry. That is its design intent, and it makes Frodo the natural zero point of the scale.

## A fragility metric

To combine the axes into a single predictive score, split the geometric axis into two components that drive genuinely different attacks, and weight each component by how likely an attack exploiting it is to materialise against cryptographic parameters.

The three components are:

- **S_a — algebraic structure.** Exploited by structural cryptanalysis: subfield and ideal attacks, and decode-one-out-of-many speedups against quasi-cyclic codes.
- **S_g — geometric structure.** The modulus-to-noise gap and the noise distribution. Exploited by concrete lattice reduction and information-set decoding.
- **S_f — failure and decoder structure.** The error-correction and reconciliation machinery and the decryption-failure tail it creates. Exploited by reaction, decryption-failure and chosen-ciphertext attacks — and the decoder is where side channels bite.

The weights reflect the probability of a hit, not the severity of one:

| Component | Weight | Rationale |
|---|---|---|
| Algebraic | 0.15 | Despite maximal effort and maximal fear, algebra has produced no break of Ring/Module-LWE or quasi-cyclic codes at cryptographic parameters — only modest realised speedups. Low probability. |
| Geometric | 0.50 | The continuously active front. Dual-attack refinements and lattice-reduction cost re-estimates move security margins every year or two. |
| Failure / decoder | 0.35 | A proven, recurring source of real breaks — reaction and failure-rate attacks, with the decoder as a side-channel target. Large where error-correction is heavy, near zero where it is absent. |

The fragility score is their weighted sum,

> **W = 0.15·S_a + 0.50·S_g + 0.35·S_f**,

which lands on the same 1-5 scale because the weights sum to one.

Scoring the fourth component and evaluating:

| Scheme | S_a | S_g | S_f | **W** |
|---|---|---|---|---|
| HQC | 3.5 | 4 | 4.5 | **4.10** |
| SCloud+ | 1.5 | 3 | 4.5 | **3.30** |
| ML-KEM | 4 | 3 | 2 | **2.80** |
| FrodoKEM | 1 | 2 | 1 | **1.50** |

By structural exposure alone, the order is HQC, SCloud+, ML-KEM, FrodoKEM. HQC leads because it is the only scheme structured on all three axes at once — a genuine quasi-cyclic algebra, a real decoding geometry, and a failure tail in its concatenated decoder — and two of those sit under the heaviest weights. ML-KEM carries the most algebra but only moderate geometry, and its heaviest surface is the best-studied object in the field.

## Sensitivity to the weighting

The algebraic weight encodes a choice: do we weight by the probability of an attack, or by its expected damage? A structural break would be catastrophic and total, so under an expected-damage reading the algebraic weight should rise. Taking weights of 0.30 / 0.45 / 0.25 instead:

| Scheme | W (expected-damage) |
|---|---|
| HQC | 3.98 |
| ML-KEM | 3.05 |
| SCloud+ | 2.93 |
| FrodoKEM | 1.45 |

HQC stays first and FrodoKEM stays last under both weightings — those are robust calls. But ML-KEM and SCloud+ swap: the moment algebraic catastrophe is taken seriously, ML-KEM's heavy algebra pushes it past SCloud+. So the stable claim is HQC most exposed, Frodo least, and the middle pair decided entirely by whether the algebraic axis is weighted by likelihood or by consequence.

## Maturity, as a coverage discount

Structural exposure measures how much potential weakness is present. It says nothing about how hard anyone has looked. The two belong on separate axes, because structure is intrinsic and fixed while maturity is extrinsic and grows with the calendar. Summing a maturity term into the structure score would produce a number that drifts year to year while the design sits still, and would partly double-count attacks already priced into the geometric estimate.

The clean combination is haystack times search. The structural score W is the size of the haystack; maturity is how thoroughly it has been searched; their product is the expected *undiscovered* weakness — which is exactly what "ease of finding something new" means.

Scoring maturity on a 1-5 scale:

| Scheme | Maturity | Basis |
|---|---|---|
| ML-KEM | 5 | The most-analysed post-quantum object in existence, with a lineage running to 2017 and global attention since. |
| FrodoKEM | 4 | In the literature since 2016 and conservatively designed, though less *actively* attacked lately because it is assumed safe. |
| HQC | 3.5 | A long standardisation lineage and real attention, but from a smaller code-based community, and recent attacks show the surface is still live. |
| SCloud+ | 1.5 | Newer and barely cryptanalysed in public beyond its design process. |

Let coverage be c = (maturity − 1) / 4, in the range zero to one, and let residual exposure be

> **R = W · (1 − λc)**,

with λ = 0.6. The cap on λ is deliberate: searching lowers the probability of an undiscovered hole but never the severity of what the structure permits, so even maximal vetting removes at most part of the surface, and a mature scheme is never immune to a structural break landing. λ is a dial for how much one trusts cryptanalytic coverage.

Using the likelihood-weighted W:

| Scheme | W | c | **R** |
|---|---|---|---|
| SCloud+ | 3.30 | 0.125 | **3.05** |
| HQC | 4.10 | 0.625 | **2.56** |
| ML-KEM | 2.80 | 1.00 | **1.12** |
| FrodoKEM | 1.50 | 0.75 | **0.83** |

The discount flips the top two, and does so for a principled reason rather than as a fudge. SCloud+ carries the second-largest raw surface but by far the least coverage, so it has the most unsearched structure; HQC is more exposed but has been looked at harder; ML-KEM falls sharply because maximal scrutiny leaves little residual despite its surface; Frodo sits lowest on both counts.

## Everything on one page

| Scheme | S_a | S_g | S_f | W (likelihood) | W (damage) | Maturity | R (residual) |
|---|---|---|---|---|---|---|---|
| ML-KEM | 4 | 3 | 2 | 2.80 | 3.05 | 5 | 1.12 |
| HQC | 3.5 | 4 | 4.5 | 4.10 | 3.98 | 3.5 | 2.56 |
| SCloud+ | 1.5 | 3 | 4.5 | 3.30 | 2.93 | 1.5 | 3.05 |
| FrodoKEM | 1 | 2 | 1 | 1.50 | 1.45 | 4 | 0.83 |

## Caveats worth keeping visible

Two features of the maturity axis should be stated rather than laundered.

The residual score is **non-stationary**. SCloud+'s lead is in part a statement that nobody has looked yet; its residual will fall as cryptanalysis accrues, with no change to the scheme itself. Any ranking that depends on maturity has a shelf life and should be re-dated.

Coverage is also **partly a popularity artifact**. ML-KEM's maximal maturity score is inflated by its status as the mandated default; attention flowed to it for reasons unrelated to intrinsic merit. FrodoKEM is arguably under-searched relative to its standing precisely because it is assumed conservative. The maturity scores carry a selection bias, and leaning on them means inheriting that bias.

## Bottom line

Keep both numbers. W is the stable structural truth: how much surface a scheme presents, independent of who has looked at it. R is the time-stamped pointer: where a cryptanalyst's effort is best spent today. On the structural truth, HQC presents the most surface and FrodoKEM the least. On today's residual, SCloud+ is where the undiscovered weaknesses most plausibly sit — a verdict that will change as the field catches up with it.
