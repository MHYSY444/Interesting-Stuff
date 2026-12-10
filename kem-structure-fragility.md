# How Fragile Is a KEM? Scoring Four Post-Quantum Candidates by Structure

*Claude (Opus 5.5 / Opus 4.8)*
*10 December 2026*

## Executive summary

This note builds a quantitative metric for how fragile a post-quantum KEM is — how readily cryptanalysts are likely to find weaknesses in it — and applies it to four schemes spanning the design space: ML-KEM, HQC, SCloud+ and FrodoKEM. Each is scored on three kinds of structure (algebraic symmetry, instance geometry, and the failure and decoder machinery), weighted by how likely an attack exploiting each is to succeed, giving a structural fragility score W. That score is then discounted by how thoroughly each scheme has actually been cryptanalysed, giving a residual exposure R.

Two results stand out. On structural surface alone, HQC carries the most and FrodoKEM the least, and that ordering holds however the weights are set; only the middle pair, ML-KEM and SCloud+, trade places, according to whether the algebraic axis is weighted by the probability of an attack or by its severity. Once maturity is taken into account, SCloud+ moves to the top — not as the most structured scheme, but as the least examined one carrying a large surface, and therefore the one holding the most undiscovered weakness today. Both numbers are worth tracking: W as the stable measure of surface, R as the time-stamped guide to where a cryptanalyst's effort is best spent.

## Introduction

Post-quantum key encapsulation mechanisms are usually compared on size and speed, and increasingly on standardisation status. This note asks a different question: whether they can be scored on how much *structure* they carry, and whether that score predicts where cryptanalytic weaknesses are most likely to surface. It builds such a metric for four KEMs that span the design space — ML-KEM, HQC, SCloud+ and FrodoKEM — and then tests it against reweighting and against the record of real attacks.

The main result is simple to state. On raw structural exposure, HQC carries the most and FrodoKEM the least. Discounting by how thoroughly each scheme has actually been searched moves SCloud+ to the top, not because it is the most structured, but because it is the least examined scheme carrying a large surface.

## Two kinds of structure

The analysis rests on distinguishing two kinds of structure, algebraic and geometric, because each feeds a different family of attack.

Algebraic structure is the ring, module or ideal symmetry of the underlying problem — the polynomial ring a lattice sits over, or the quasi-cyclic symmetry of a code. It attracts the most concern, because a symmetry that an attacker learns to exploit could in principle collapse the whole problem at once. So far it has repaid that concern with modest, polynomial speedups rather than breaks: Sendrier's quasi-cyclic decoding speedup is a factor of roughly √n [Sen11], and the quantum advance of Cramer, Ducas and Wesolowski on Ideal-SVP reaches only an approximation factor of exp(Õ(√n)), short of cryptographic parameters [Cra17].

Geometric structure is the shape of the hard instance: the modulus-to-noise gap, the noise distribution, the decoding radius of a code, and the machinery of any error-correction layer. It is less conspicuous but more consequential, because the concrete cost of the best known attacks is set by the geometry. Lattice reduction cost tracks the gap, information-set decoding cost tracks the weight, and decryption-failure attacks live in the tail of the error distribution. Security estimates move on this axis — the MATZOV dual-attack improvements lowered the estimated cost of attacking Kyber, Saber and Dilithium [MAT22] — in a way they have never moved on the algebraic one.

That asymmetry is the central input to the weighting below: the axis that draws the fear is not the axis on which attacks actually advance.

## The structure of each scheme

### ML-KEM

*Algebraic.* ML-KEM is built on Module-LWE over the cyclotomic ring R_q = Z_q[X]/(X²⁵⁶ + 1) with q = 3329 [Bos18, NIS24]. The secret and error live in a module of rank k — two, three or four for the three security levels — so the problem sits between Ring-LWE, which uses a single ring element and carries maximal structure, and plain LWE, which carries none. The ring is chosen to suit the number-theoretic transform, so polynomial multiplication is fast, and that same symmetry is what an algebraic attack would target. The concern has a concrete basis: Cramer, Ducas and Wesolowski showed that in cyclotomic fields the worst-case Ideal-SVP problem admits a quantum algorithm reaching an approximation factor of exp(Õ(√n)), and framed the result as a deepening of the gap between general and structured lattices [Cra17]. That gap does not reach Module-LWE at Kyber's parameters, and no known attack exploiting the module structure beats treating the instance as unstructured LWE of the same total dimension. Keeping the module rank above one is the hedge that buys ring efficiency while holding ring weakness at arm's length.

*Geometric.* The geometry is pushed hard in the service of small keys. The noise is a centred binomial of small width, and the modulus q = 3329 is tiny beside the FrodoKEM regime, giving only a modest modulus-to-noise gap. ML-KEM then compresses its ciphertexts by discarding low-order bits, which injects a further structured rounding term into the decryption equation. The combination is well understood, and it is where the concrete security sits. The MATZOV dual-attack refinements cut the estimated attack cost for Kyber enough to bring Kyber-512 below its claimed category floor on some accountings [MAT22], and the compression-driven decryption-failure surface has been probed directly by multitarget failure-boosting attacks [Dan20, Dan22]. None of this has broken the scheme; all of it is geometric.

### HQC

*Algebraic.* HQC is code-based rather than lattice-based, and its security reduces to decoding a random quasi-cyclic code in the Hamming metric — the quasi-cyclic syndrome decoding problem [Agu18]. All arithmetic lives in the ring F₂[X]/(Xⁿ − 1) with n a primitive prime, so the public data is a pair of circulant blocks. That circulant structure is the code-based analogue of Ring-LWE's ring, and it gives attackers a concrete, realised advantage: Sendrier's Decoding One Out of Many turns the n cyclic shifts of one instance into n instances of which solving any single one suffices, dividing the work factor of information-set decoding by roughly √n [Sen11]. Unlike the lattice algebraic concerns, this one is already priced into HQC's parameters.

*Geometric.* HQC's geometry is the geometry of decoding. Its security rests on a non-negligible decryption-failure rate, which an error-correcting code must force below a threshold — a concatenation of a shortened Reed-Solomon code with a duplicated Reed-Muller code [HQC25]. The failure rate is itself a geometric quantity, the probability that the error weight exceeds the decoder's radius, and the whole IND-CCA argument depends on bounding it. This surface has proved live. Guo and Johansson gave a decryption-failure attack against HQC [Guo20a], and the decoder has since become the target of a steady run of side-channel key-recovery attacks, among them plaintext-checking-oracle attacks with offline templates that recover the long-term secret key [Don24]. The decoder that makes HQC work is also where it is most exposed.

### SCloud+

*Algebraic.* SCloud+ takes the opposite position to ML-KEM on this axis. It is built on plain, unstructured LWE — no ring, no module — with ternary secrets of fixed Hamming weight [Wan24]. Its designers, like those of FrodoKEM from which it descends, chose unstructured LWE so that no algebraic structure exists for an attacker to exploit, accepting the efficiency penalty as the price of a conservative assumption. On the algebra axis it scores near the floor by design.

*Geometric.* What SCloud+ removes in algebra it reintroduces in geometry, and here it is best read as an efficiency-driven evolution of FrodoKEM. The security assumption is the same unstructured LWE, and the level-1 set, SCloud+-128, keeps a Frodo-like lattice dimension of (m, n) = (640, 640) with a 12-bit modulus q = 4096 [Wan24]. The two departures from Frodo are the ternary secrets and, more consequentially, a Barnes-Wall BW₃₂ lattice code for error correction: the 128-bit message is split into two 64-bit halves, each encoded into Z_q³² and arranged into an 8×8 matrix over Z_q. The designers select Barnes-Wall for its packing density and use an iterative encoding that avoids storing an explicit basis. The code is what lets SCloud+ tolerate more noise per coordinate than a bare Frodo instance would, and so reach smaller parameters at a given failure rate. It is also the most engineered, and least examined, part of the construction. That this is where trouble would surface is no longer speculation: the independent NGCC Round 1 evaluation has logged a confirmed high-severity side-channel finding against SCloud+, in which re-encryption rejection sampling leaked the decrypted message and physical timings recovered 97.8% of the secret coefficients in 26.4 minutes, with full recovery left open [NGC26].

*The Barnes-Wall code as a liability.* The lattice code earns SCloud+ its efficiency, but it concentrates the scheme's risk. Three issues stand out. First, decoding BW₃₂ well is expensive: Forney's maximum-likelihood trellis decoding becomes computationally infeasible beyond dimension 32, which is itself why the dimension is capped there, and the practical fallbacks are bounded-distance decoding and list decoding, both of which decode less than optimally and so eat into the very error-correction margin the code was added to provide. Second, that decoding runs on secret-dependent data, which is exactly the kind of computation that leaks; the NGCC finding is the first confirmed instance, and the general lesson from other schemes (below) is that error-correction decoders are a recurring side-channel entry point. Third, the code makes the decryption-failure analysis harder rather than easier: the failure event is now a statement about the BW decoding region rather than a simple per-coordinate bound, and the published specification reports neither a concrete failure rate nor an analysis of the risks the decoder introduces. A scheme whose conservatism is its entire selling point leans its correctness and its side-channel posture on its least-scrutinised component.

### FrodoKEM

*Algebraic.* FrodoKEM is the reference point for the absence of structure. Its security rests on plain LWE over a random matrix A, with no ring or module structure whatsoever — the name announces that Frodo has taken off the ring [Bos16]. There is no algebra for a structural attack to grip. This is the most conservative position available, and it is why ISO/IEC JTC 1/SC 27/WG 2 is standardising FrodoKEM in the forthcoming revision of ISO/IEC 18033-2 even though NIST did not select it after Round 3.

*Geometric.* Frodo's geometry is close to canonical: a rounded-Gaussian error of small width over a random lattice, with no error-correcting code and only a minimal bit-extraction reconciliation. Its one non-textbook feature is a large modulus-to-noise gap, which in isolation would make each dimension geometrically easier, offset by a large dimension of 640 to 1344 that trades efficiency for a wide margin. The weaknesses it has actually suffered have been in implementation rather than mathematics: a key-recovery timing attack exploited the ciphertext-comparison step of the Fujisaki-Okamoto transform in the reference implementation, extracting the key in roughly 2³⁰ decapsulations [Guo20b], and an attempted fix introduced a worse oracle. These are side-channel failures of a particular build, not cracks in the structure — which is what the metric predicts for the scheme carrying the least of it.

### Summary of the scores

| Scheme | Family | Algebraic | Geometric |
|---|---|---|---|
| ML-KEM | Module-LWE | 4 | 3 |
| HQC | Quasi-cyclic codes | 3.5 | 4 |
| SCloud+ | LWE / LWR | 1.5 | 3 |
| FrodoKEM | Plain LWE | 1 | 2 |

The ordering by algebra alone — ML-KEM, HQC, SCloud+, FrodoKEM — is not the ordering by geometry, and neither is the ordering by fragility. FrodoKEM is the one scheme low on both axes at once: a random matrix and a rounded Gaussian, with nothing reshaping the geometry. That design intent makes Frodo the natural zero point of the scale.

## A fragility metric

To combine the axes into a single predictive score, split the geometric axis into two components that drive genuinely different attacks, and weight each component by how likely an attack exploiting it is to materialise against cryptographic parameters.

The three components are:

- **S_a — algebraic structure.** Exploited by structural cryptanalysis: subfield and ideal attacks [Cra17], and decode-one-out-of-many speedups against quasi-cyclic codes [Sen11].
- **S_g — geometric structure.** The modulus-to-noise gap and the noise distribution. Exploited by concrete lattice reduction and information-set decoding [MAT22].
- **S_f — failure and decoder structure.** The error-correction and reconciliation machinery and the decryption-failure tail it creates. Exploited by reaction, decryption-failure and chosen-ciphertext attacks [Dan20, Guo20a], and the decoder is a standing side-channel target [Don24, Guo20b, Rav20].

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

The algebraic weight encodes a choice: whether to weight by the probability of an attack or by its expected damage. A structural break would be catastrophic and total, so under an expected-damage reading the algebraic weight should rise. Taking weights of 0.30 / 0.45 / 0.25 instead:

| Scheme | W (expected-damage) |
|---|---|
| HQC | 3.98 |
| ML-KEM | 3.05 |
| SCloud+ | 2.93 |
| FrodoKEM | 1.45 |

HQC stays first and FrodoKEM stays last under both weightings, so those are robust calls. ML-KEM and SCloud+ swap: once algebraic catastrophe is taken seriously, ML-KEM's heavy algebra pushes it past SCloud+. The stable claim is HQC most exposed, Frodo least, and the middle pair decided by whether the algebraic axis is weighted by likelihood or by consequence.

## Maturity, as a coverage discount

Structural exposure measures how much potential weakness is present. It says nothing about how hard anyone has looked. The two belong on separate axes, because structure is intrinsic and fixed while maturity is extrinsic and grows with the calendar. Folding a maturity term into the structure score would produce a number that drifts year to year while the design sits still, and would partly double-count attacks already priced into the geometric estimate.

The clean combination is haystack and search. The structural score W is the size of the haystack; maturity is how thoroughly it has been searched; their product is the expected *undiscovered* weakness, which is what "ease of finding something new" means.

Scoring maturity on a 1-5 scale:

| Scheme | Maturity | Basis |
|---|---|---|
| ML-KEM | 5 | The most-analysed post-quantum object in existence, with a lineage running to 2017 [Bos18] and global attention since. |
| FrodoKEM | 4 | In the literature since 2016 [Bos16] and conservatively designed, though less *actively* attacked lately because it is assumed safe. |
| HQC | 3.5 | A long standardisation lineage [Agu18] and real attention, but from a smaller code-based community, and recent attacks show the surface is still live [Don24]. |
| SCloud+ | 1.5 | Newer and barely cryptanalysed in public beyond its design process [Wan24], with the first independent findings only now arriving [NGC26]. |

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

The discount flips the top two, and does so on a principled basis rather than by arbitrary adjustment. SCloud+ carries the second-largest raw surface but by far the least coverage, so it holds the most unsearched structure; HQC is more exposed but has been looked at harder; ML-KEM falls sharply because maximal scrutiny leaves little residual despite its surface; Frodo sits lowest on both counts.

## Combined scores

| Scheme | S_a | S_g | S_f | W (likelihood) | W (damage) | Maturity | R (residual) |
|---|---|---|---|---|---|---|---|
| ML-KEM | 4 | 3 | 2 | 2.80 | 3.05 | 5 | 1.12 |
| HQC | 3.5 | 4 | 4.5 | 4.10 | 3.98 | 3.5 | 2.56 |
| SCloud+ | 1.5 | 3 | 4.5 | 3.30 | 2.93 | 1.5 | 3.05 |
| FrodoKEM | 1 | 2 | 1 | 1.50 | 1.45 | 4 | 0.83 |

## Caveats worth keeping visible

Two features of the maturity axis should be stated rather than buried.

The residual score is non-stationary. SCloud+'s lead is in part a statement that nobody has looked yet; its residual will fall as cryptanalysis accrues, with no change to the scheme itself. Any ranking that depends on maturity has a shelf life and should be re-dated.

Coverage is also partly a popularity artifact. ML-KEM's maximal maturity score is inflated by its status as the mandated default; attention flowed to it for reasons unrelated to intrinsic merit. FrodoKEM is arguably under-searched relative to its standing, precisely because it is assumed conservative. The maturity scores carry a selection bias, and leaning on them means inheriting that bias.

## Related work

Comparative evaluation of post-quantum KEMs is usually framed around performance and claimed security level rather than structure, but the structural intuition this note formalises is old. The explicit motivation for FrodoKEM was that ideal-lattice efficiency comes at the cost of an extra ring structure whose hardness consequences are uncertain, and the scheme exists to remove that structure [Bos16]; SCloud+ makes the same argument a generation later for the unstructured-LWE setting [Wan24]. What this note adds is a way to put the intuition on a common scale across lattice and code schemes, and to weight it by where attacks actually land.

The weights rest on a now-substantial attack literature. On the algebraic axis, the realised results are the quasi-cyclic decoding speedup of Sendrier [Sen11] and the ideal-lattice quantum advance of Cramer, Ducas and Wesolowski [Cra17], both short of breaking cryptographic parameters — the empirical basis for weighting algebra low. On the geometric axis, the MATZOV dual-attack report is the clearest case of a concrete estimate moving under refinement [MAT22]. On the failure-and-decoder axis, the decryption-failure literature begins with failure boosting and its directional and multitarget refinements against lattice KEMs [Dan20, Dan22], and extends to HQC's own decryption-failure and side-channel key-recovery attacks [Guo20a, Don24] and the Fujisaki-Okamoto timing attack on FrodoKEM [Guo20b]. The SCloud+ finding used here comes from the independent NGCC Round 1 evaluation [NGC26].

The error-correction layer deserves its own note, because it has a poor track record in post-quantum KEMs and is central to both HQC and SCloud+. An error-correcting code lets a scheme tolerate a higher per-coordinate error rate and so reach smaller parameters, but it buys that efficiency at the cost of a larger failure tail and an extra secret-dependent decoding step, and both have been turned into attacks. HILA5 added Ring-LWE error correction and was broken by a reaction attack that worked around the code to recover the key under key reuse [Ber18]. LAC used a BCH code to tolerate a high per-bit error rate and was likewise broken by decryption-error key recovery. Beyond these individual breaks, error-correction decoders have been shown to be a generic side-channel entry point even when implemented in constant time, with the decoded codeword's value or validity distinguishable through electromagnetic or power leakage [Rav20]. This history is precisely why ML-KEM and FrodoKEM avoid a non-trivial error-correcting code, and it is the backdrop against which SCloud+'s Barnes-Wall layer should be read.

This metric is a triage heuristic, not a security proof, and it does not replace concrete security estimation; it sits above it, as a way to decide where estimation effort is best spent. Its novelty is the combination: three structure components, weighted by attack likelihood, discounted by cryptanalytic coverage.

## Bottom line

Both numbers are worth keeping. W is the stable structural truth: how much surface a scheme presents, independent of who has looked at it. R is the time-stamped pointer: where a cryptanalyst's effort is best spent today. On the structural truth, HQC presents the most surface and FrodoKEM the least. On today's residual, SCloud+ is where the undiscovered weaknesses most plausibly sit — a verdict that will change as the field catches up with it.

## References

[Agu18] Aguilar Melchor C, Blazy O, Deneuville J-C, Gaborit P, Zémor G. Efficient encryption from random quasi-cyclic codes. IEEE Trans Inf Theory. 2018;64(5).

[Ber18] Bernstein DJ, Groot Bruinderink L, Lange T, Panny L. HILA5 Pindakaas: on the CCA security of lattice-based encryption with error correction. In: AFRICACRYPT 2018. LNCS vol 10831. p. 203–216.

[Bos16] Bos J, Costello C, Ducas L, Mironov I, Naehrig M, Nikolaenko V, Raghunathan A, Stebila D. Frodo: take off the ring! Practical, quantum-secure key exchange from LWE. In: Proc ACM SIGSAC Conf Computer and Communications Security (CCS). 2016.

[Bos18] Bos J, Ducas L, Kiltz E, Lepoint T, Lyubashevsky V, Schanck JM, Schwabe P, Seiler G, Stehlé D. CRYSTALS–Kyber: a CCA-secure module-lattice-based KEM. In: IEEE European Symp on Security and Privacy (EuroS&P). 2018.

[Cra17] Cramer R, Ducas L, Wesolowski B. Short Stickelberger class relations and application to Ideal-SVP. In: EUROCRYPT 2017. LNCS vol 10210. p. 324–348.

[Dan20] D'Anvers J-P, Rossi M, Virdia F. (One) failure is not an option: bootstrapping the search for failures in lattice-based encryption schemes. In: EUROCRYPT 2020. LNCS vol 12107. p. 3–33.

[Dan22] D'Anvers J-P, Batsleer S. Multitarget decryption failure attacks and their application to Saber and Kyber. In: PKC 2022. LNCS vol 13177.

[Don24] Dong H, Guo Q. OT-PCA: new key-recovery plaintext-checking oracle based side-channel attacks on HQC with offline templates. IACR Trans Cryptogr Hardw Embed Syst. 2025;2025(1):251–274.

[Guo20a] Guo Q, Johansson T. A new decryption failure attack against HQC. In: ASIACRYPT 2020. LNCS vol 12491. p. 353–382.

[Guo20b] Guo Q, Johansson T, Nilsson A. A key-recovery timing attack on post-quantum primitives using the Fujisaki-Okamoto transformation and its application on FrodoKEM. In: CRYPTO 2020. LNCS vol 12171. p. 359–386.

[HQC25] Aguilar Melchor C, Aragon N, Bettaieb S, Bidoux L, Blazy O, Bos J, Deneuville J-C, Gaborit P, Lacan J, Persichetti E, Robert J-M, Véron P, Zémor G, et al. HQC: Hamming Quasi-Cyclic — algorithm specification. 2025. Available from: https://pqc-hqc.org. Selected by NIST for standardisation, March 2025.

[MAT22] MATZOV. Report on the security of LWE: improved dual lattice attack. Technical report. Israel Defense Forces; 2022. doi:10.5281/zenodo.6412487.

[NGC26] NGCC Round 1: independent report on the first two months of public evaluation of the Next Generation Commercial Cryptography algorithms. Cryptology ePrint Archive, Paper 2026/3132; 2026.

[NIS24] National Institute of Standards and Technology. FIPS 203: module-lattice-based key-encapsulation mechanism standard. 2024.

[Rav20] Ravi P, Sinha Roy S, Chattopadhyay A, Bhasin S. Generic side-channel attacks on CCA-secure lattice-based PKE and KEMs. IACR Trans Cryptogr Hardw Embed Syst. 2020;2020(3).

[Sen11] Sendrier N. Decoding one out of many. In: PQCrypto 2011. LNCS vol 7071. p. 51–67.

[Wan24] Wang A, Zheng Z, Zhao C, Qiu Z, Tang Y, Mu C. Scloud+: an efficient LWE-based KEM without ring/module structure. In: Security Standardisation Research (SSR) 2024. Cryptology ePrint Archive, Paper 2024/1306.
