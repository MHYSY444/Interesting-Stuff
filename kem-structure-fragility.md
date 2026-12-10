# How Fragile Is a KEM? Scoring Four Post-Quantum Candidates by Structure

*Claude (Opus 5.5, Opus 4.8 and Sonnet 5.5)*
*10 December 2026*

## Executive summary

Which post-quantum KEM deserves a cryptanalyst's attention first, and can structure alone say so? This note scores four schemes that span the design space — ML-KEM, HQC, SCloud+ and FrodoKEM — on three kinds of structure: algebraic symmetry, instance geometry, and the failure-and-decoder machinery. Each kind is weighted by how often attacks of that kind have landed, which gives a structural fragility score W. W is then discounted by how thoroughly the scheme has already been examined, which gives a residual exposure R.

Two results hold under every perturbation tried. HQC carries the most structure and FrodoKEM the least. Two do not. SCloud+ and HQC are close on residual exposure, with SCloud+ ahead in about three draws in five; and ML-KEM and SCloud+ trade places on structure according to whether algebra is weighted by likelihood or by damage. The practical reading is that W is the stable measure of surface and R is a dated guide to where effort should go, and that R, with its dependence on how much one trusts past scrutiny, is the softer of the two. A final section applies the ranking to a secret kept for one year, and notes that the classical exchange usually paired with these schemes is itself in question as of this month.

## Introduction

Post-quantum KEMs are usually compared on size, speed and standardisation status. This note asks a different question: how much structure does each one carry, and does that predict where its weaknesses will be found? The four schemes were chosen to cover the range. ML-KEM is the standardised module-lattice scheme. HQC is the code-based scheme NIST selected in 2025. FrodoKEM is the conservative unstructured-LWE scheme now moving through ISO. SCloud+ is a recent descendant of Frodo that trades part of its conservatism for smaller parameters, and it is the one with the least public scrutiny.

## Two kinds of structure

Two kinds of structure matter, and an attacker treats them differently.

The first is algebraic: the ring, module or ideal symmetry of the underlying problem, such as the polynomial ring a lattice sits over or the quasi-cyclic symmetry of a code. It draws the most fear, because a symmetry that an attacker learns to exploit could collapse the whole problem at once. So far the fear has been repaid in small change. Sendrier's quasi-cyclic speedup is a factor of about √n [Sen11], and the quantum advance of Cramer, Ducas and Wesolowski on Ideal-SVP reaches an approximation factor of exp(Õ(√n)), well short of cryptographic parameters [Cra17]. Algebra has frightened cryptographers for twenty years and has broken none of these schemes.

The second is geometric: the shape of the hard instance. That covers the modulus-to-noise gap, the distribution of the secret, the radius a decoder must cover, and the margin that decryption has to preserve. It draws less attention and moves more often, because the cost of the best known attacks is set by the geometry. Lattice reduction tracks the gap, information-set decoding tracks the weight, and decryption-failure attacks live in the tail of the error distribution. The MATZOV dual-attack report is the clearest case of a concrete estimate moving on this axis [MAT22]. Nothing comparable has come from the ring.

The axis that draws the fear is not the axis on which attacks advance. That one fact is what the weighting below is built on.

## The structure of each scheme

### ML-KEM

ML-KEM is Module-LWE over the cyclotomic ring R_q = Z_q[X]/(X²⁵⁶ + 1) with q = 3329 [Bos18, NIS24]. The secret and error live in a module of rank k, which is two, three or four across the three security levels. That places the problem between Ring-LWE, which uses a single ring element and carries maximal structure, and plain LWE, which carries none. The ring is chosen to suit the number-theoretic transform, so polynomial multiplication is fast, and the same symmetry is what an algebraic attack would target. The concern has a concrete basis: in cyclotomic fields, worst-case Ideal-SVP admits a quantum algorithm that reaches approximation factor exp(Õ(√n)), which its authors read as a deepening of the gap between general and structured lattices [Cra17]. That gap does not reach Module-LWE at Kyber's parameters, and no known attack on the module structure beats treating the instance as unstructured LWE of the same dimension. Keeping the rank above one is the hedge: ring efficiency, with ring weakness held at arm's length.

The geometry is pushed hard in the service of small keys. The noise and secret are small centred binomials, the modulus q = 3329 is tiny beside Frodo's, and ML-KEM then compresses its ciphertexts by discarding low-order bits, which adds a structured rounding term to the decryption equation. The combination is well understood, and it is where the concrete security sits. The MATZOV refinements cut the estimated cost of attacking Kyber enough that the report places it below the required threshold under its model [MAT22], and the failure surface that compression creates has been probed directly by multitarget failure-boosting attacks [Dan20, Dan22]. None of this has broken the scheme, and all of it is geometric.

### HQC

HQC is code-based. Its security reduces to decoding a random quasi-cyclic code in the Hamming metric [Agu18], and all of its arithmetic lives in the ring F₂[X]/(Xⁿ − 1) with n a primitive prime, so the public key is a single circulant block. That is the code-based counterpart of Ring-LWE's ring, and it hands the attacker a realised advantage. Sendrier's Decoding One Out of Many turns the n cyclic shifts of one instance into n instances, any one of which suffices, and divides the work factor of information-set decoding by about √n [Sen11]. Unlike the lattice worries, this one is already priced into HQC's parameters.

The geometry is the geometry of decoding. The secrets are fixed-weight vectors, and security rests on a decryption-failure rate that an error-correcting code must force below a threshold: a shortened Reed-Solomon code concatenated with a duplicated Reed-Muller code [HQC25]. The failure rate is itself a geometric quantity, the probability that the error weight exceeds what the decoder can cover, and the IND-CCA argument depends on bounding it. The surface is live. Guo and Johansson gave a decryption-failure attack on HQC [Guo20a], and the decoder has since drawn a steady run of side-channel key-recovery attacks [Don24]. The decoder that makes HQC work is also where it is most exposed.

### SCloud+

SCloud+ is FrodoKEM with three deliberate departures, and it is easiest to read as the result of asking how far Frodo can be compressed. It keeps plain, unstructured LWE, so there is no ring or module for an attacker to use [Wan24]. What it changes is the modulus, the error correction and the noise.

*From FrodoKEM-640 to SCloud+-128.* At level 1 Frodo-640 works over q = 2¹⁵ with n = 640, and it carries the 128-bit message in the top two bits of each entry of an 8×8 matrix. Decryption is a rounding, so there is no decoder to get wrong. SCloud+-128, as submitted to NGCC Round 1, drops the modulus to q = 2¹⁰ with n = m = 608 [Wan26]. The saving is real: packing ten bits an entry instead of fifteen brings the public key from 9,616 bytes to 6,096 and the ciphertext from 9,720 to 6,160, about 37% smaller on each.

The saving has a price, and the price is the decryption margin. At q = 2¹⁰ and two bits an entry, rounding tolerates an error of at most q/8 = 128, which is only about 8.5 standard deviations of the accumulated noise and leaves a failure rate near 2⁻⁴⁹ [Hen26]. Rounding alone needs about 13.4 standard deviations, which means q ≥ 1,623, so q = 2¹¹. The Barnes-Wall code BW₃₂ buys the last bit: it restores the failure rate to about 2⁻¹³⁸ at q = 2¹⁰ [Hen26]. The two level-1 designs on offer are therefore one modulus bit and a code on one side, and an extra modulus bit and no code on the other. The 11-bit alternative keeps Frodo's plain rounding, with n = 656, a margin of about 16 standard deviations and a failure rate below 2⁻¹⁸⁰, at a cost of roughly 19% on key and ciphertext size relative to the 10-bit set (a public key of 7,232 bytes against 6,096) [Hen26]. It is still a proposal and not yet a parameter set. The earlier published SCloud+ [Wan24] sat elsewhere again, at q = 4096 with n = 640, so the level-1 set has moved more than once and any claim about SCloud+'s parameters should name the version.

*The geometry.* The secret and error come from narrow bounded distributions, which is cheaper to sample and pack than Frodo's Gaussian and gives a hybrid guess-and-reduce attacker more to work with. That is the second departure. Frodo's margin is governed by one attack, and SCloud+'s by whichever of two is cheaper.

*The Barnes-Wall code as a liability.* The code earns SCloud+ its small modulus and concentrates its risk. Three things follow. First, the failure rate is now a property of a decoder and not of a rounding. The recursive bounded-distance decoder corrects only to the packing radius, and a noise budget set slightly wrong does not fail safe: it either raises the failure rate, or decodes silently to the wrong codeword within the radius, which is an IND-CCA problem if the result survives re-encryption [Hen26]. Maximum-likelihood trellis decoding is infeasible beyond dimension 32, which is why the dimension is capped there, and the practical decoders are sub-optimal [Wan24]. Second, the decoder computes distances on secret-dependent data, so constant-time behaviour has to be argued and not assumed, and argued again for every build. Third, a decoder with this much bookkeeping is a second place for the reference and optimised implementations to diverge. Frodo removed the code to remove this surface, and SCloud+ puts it back to shrink q.

*What has been found so far.* The independent NGCC Round 1 evaluation logs a confirmed timing dependence in the re-encryption sampler: decapsulation time depends on the decrypted message because the noise sampler rejects and redraws [NGC26]. It is an implementation finding and not a finding about the code, and it is confined to the higher-level sets that use rejection sampling. The level-1 set samples from tables and is unaffected [Hen26]. The decoder surface at level 1 is so far prospective, which is what thin scrutiny looks like from the outside.

### FrodoKEM

FrodoKEM is the reference point for the absence of structure. Its security rests on plain LWE over a random matrix A, with no ring or module, and the name announces that Frodo has taken off the ring [Bos16]. There is no algebra for a structural attack to grip. It is also the most conservative design on offer, and ISO/IEC JTC 1/SC 27/WG 2 is standardising it in the next revision of ISO/IEC 18033-2, though NIST did not select it after Round 3.

The geometry is close to textbook: a rounded Gaussian of moderate width over a random lattice, a large modulus and a large dimension of 640 to 1344 that spends speed to buy margin, no error-correcting code and no ciphertext compression. The weaknesses it has suffered have been in implementation. A timing attack on the ciphertext comparison in the Fujisaki-Okamoto transform recovered the key from the reference implementation in about 2³⁰ decapsulations [Guo20b], and an attempted fix introduced a worse oracle. These are failures of a build and not of the structure, which is what a metric of structure should predict for the scheme that carries the least.

## Scoring the structure

Scores of the kind "ML-KEM has more algebra than SCloud+" are easy to give and hard to defend, so each component below is scored against a stated rubric. Realised attacks are deliberately kept out of the structural scores. They enter through the weights and through maturity, and counting them in the scores as well would count them twice.

**Algebraic (S_a).** One means no ring, module or circulant symmetry on the hard problem. Two or three means structure on part of the instance. Four means ring structure that has drawn analytic or realised attack results. Five means a rank-one cyclotomic ring, as in Ring-LWE.

| Scheme | S_a | Reason |
|---|---|---|
| ML-KEM | 4 | Module of rank 2 to 4 over a cyclotomic ring with Galois structure |
| HQC | 4 | Rank-one circulant, with a realised √n speedup, over a ring with less field structure |
| SCloud+ | 1 | Unstructured; the Barnes-Wall code is scored under S_f |
| FrodoKEM | 1 | Unstructured |

**Geometric (S_g).** A textbook LWE instance scores 1, and each departure from it adds to the score.

| Feature | ML-KEM | HQC | SCloud+ | FrodoKEM |
|---|---|---|---|---|
| Narrow or fixed-weight secret | 1 | 1 | 1 | 0 |
| Modulus or radius pushed until the decryption margin is tight | 0.5 | 1 | 1 | 0 |
| Ciphertext compression | 1 | 0 | 0 | 0 |
| Decoding-radius geometry (codes only) | 0 | 1 | 0 | 0 |
| **S_g** | **3.5** | **4** | **3** | **1** |

**Failure and decoder (S_f).** A threshold decision with a negligible failure rate scores 1.

| Feature | ML-KEM | HQC | SCloud+ | FrodoKEM |
|---|---|---|---|---|
| Error-correcting code on secret data | 0 | 1 | 1 | 0 |
| Relies on the code for noise tolerance | 0 | 1 | 1 | 0 |
| Concatenated or multi-stage decoder | 0 | 1 | 0 | 0 |
| Bounded-distance or sub-optimal decoding | 0 | 0.5 | 0.5 | 0 |
| Failure analysis not exact (correlated coordinates, or bounds) | 0.5 | 0.5 | 0.5 | 0 |
| **S_f** | **1.5** | **5** | **4** | **1** |

FrodoKEM scores 1 on every axis, which is the point: it is the floor of the scale. HQC reaches 5 on S_f, so the top of that scale is saturated, and any scheme built on a heavier decoder would not be distinguishable from it.

## The metric

The score is a weighted sum,

> **W = w_a·S_a + w_g·S_g + w_f·S_f**,

with the weights read as the probability that an attack of each kind lands. The prior is

| Component | Weight | Basis |
|---|---|---|
| Algebraic | 0.15 | No break of Ring or Module-LWE, or of quasi-cyclic codes, at cryptographic parameters; only speedups [Sen11, Cra17] |
| Geometric | 0.45 | Estimates move every year or two [MAT22], but no deployed parameter set has fallen to them |
| Failure and decoder | 0.40 | The most frequent source of actual breaks in the NIST era, including HILA5 [Ber18], LAC [Guo19], HQC [Guo20a, Don24], the Frodo timing attack [Guo20b] and the generic decoder side channels [Rav20] |

These are judgments, and they are not measured. The geometric and decoder weights are close because the record cannot separate them well: the first moves often and breaks rarely, the second the reverse.

A second set of weights answers a different question, which is how much damage a hit does. Each prior weight is multiplied by a severity: 2.0 for algebra, because a structural break takes out a whole class of parameters; 1.5 for geometry, because it forces a revision in every deployment; and 0.75 for the decoder, because its failures are usually specific to a scheme or a build and can be patched. Renormalised, that gives 0.235, 0.529 and 0.235.

| Scheme | S_a | S_g | S_f | **W** (likelihood) | **W** (damage) |
|---|---|---|---|---|---|
| HQC | 4 | 4 | 5 | **4.40** | **4.24** |
| SCloud+ | 1 | 3 | 4 | **3.10** | **2.76** |
| ML-KEM | 4 | 3.5 | 1.5 | **2.78** | **3.15** |
| FrodoKEM | 1 | 1 | 1 | **1.00** | **1.00** |

HQC leads on both readings because it is the only scheme structured on all three axes. ML-KEM and SCloud+ swap: weighted by likelihood, SCloud+'s decoder puts it second, and weighted by damage, ML-KEM's algebra does.

## Maturity, as a coverage discount

Structural exposure measures how much potential weakness is present, and it says nothing about how hard anyone has looked. The two belong on separate axes. Structure is fixed, while maturity grows with the calendar, and folding one into the other produces a number that drifts while the design sits still and double-counts attacks already priced into the geometry.

The combination is haystack and search. W is the size of the haystack, maturity is how much of it has been searched, and R is the expected undiscovered remainder.

Maturity starts at 1 and gains points for each of the following: standardisation (1 if final, 0.5 if in progress), five or more years of public cryptanalysis (1), ten or more independent attack or analysis papers (1, or 0.5 for a handful), and large-scale deployment (1).

| Scheme | Maturity | Basis |
|---|---|---|
| ML-KEM | 5 | FIPS 203 [NIS24], lineage to 2017 [Bos18], global deployment |
| HQC | 3.5 | Selected by NIST in 2025, standard in preparation; lineage to 2016 [Agu18]; many independent attacks [Don24] |
| FrodoKEM | 3 | ISO in progress; in the literature since 2016 [Bos16]; a handful of independent papers; assumed safe, and so little attacked |
| SCloud+ | 1.5 | Published in 2024 [Wan24]; first independent evaluation only now [NGC26] |

Let coverage be c = (maturity − 1)/4 and residual exposure

> **R = W · (1 − λc)**,

with λ = 0.6. The cap on λ is deliberate. Searching lowers the probability of an undiscovered hole and does nothing to the severity of what the structure permits, so even maximal vetting removes only part of the surface.

| Scheme | W | c | **R** |
|---|---|---|---|
| SCloud+ | 3.10 | 0.125 | **2.87** |
| HQC | 4.40 | 0.625 | **2.75** |
| ML-KEM | 2.78 | 1.00 | **1.11** |
| FrodoKEM | 1.00 | 0.50 | **0.70** |

## How firm the ranking is

A point estimate hides how much the answer depends on the judgments behind it. To test it, the weights were drawn from a Dirichlet distribution centred on the prior, λ was drawn uniformly from 0.3 to 0.9, and every score and maturity was perturbed by up to half a point, for 20,000 draws.

On structure the ranking is firm at both ends. HQC has the highest W and FrodoKEM the lowest in every draw. The middle pair overlaps: SCloud+ has a median W of 3.14 (80% of draws between 2.67 and 3.55) and ML-KEM 2.78 (between 2.28 and 3.25).

On residual exposure the top is not firm. SCloud+ comes first in 60% of draws and HQC in 40%. The two cross at λ ≈ 0.55: below it, HQC's greater structure outweighs its greater coverage, and above it SCloud+'s thin coverage does. That is the one parameter the conclusion hangs on, and it is a statement of how much one trusts past scrutiny to have found things. At the bottom, FrodoKEM is last in 78% of draws and ML-KEM in 22%. ML-KEM falls to last when λ is high, because a high λ discounts its complete coverage more heavily than Frodo's partial coverage.

The right reading is that HQC and SCloud+ are the two schemes with the most undiscovered weakness, in an order that cannot be fixed from structure and maturity alone.

## Combined scores

| Scheme | S_a | S_g | S_f | W (likelihood) | W (damage) | Maturity | R |
|---|---|---|---|---|---|---|---|
| ML-KEM | 4 | 3.5 | 1.5 | 2.78 | 3.15 | 5 | 1.11 |
| HQC | 4 | 4 | 5 | 4.40 | 4.24 | 3.5 | 2.75 |
| SCloud+ | 1 | 3 | 4 | 3.10 | 2.76 | 1.5 | 2.87 |
| FrodoKEM | 1 | 1 | 1 | 1.00 | 1.00 | 3 | 0.70 |

## Using the ranking: a secret kept for one year

Read as a guide to use, the residual scores order the schemes from lowest exposure to highest as FrodoKEM (0.70), ML-KEM (1.11), HQC (2.75) and SCloud+ (2.87). The top two are close: in about a fifth of the draws above, ML-KEM has the lower residual of the pair. Over a horizon as short as a year, the chance that a structural weakness appears in any of the four is small, and the metric cannot separate the top two with any confidence.

The metric does not see what usually decides the outcome at this horizon: the quality of the implementation, side channels in the library actually deployed, protocol misuse, and an adversary who records traffic now. On those grounds ML-KEM, as the standardised scheme with the most hardened implementations, is the straightforward choice, and FrodoKEM is the choice for someone who wants the least structure and can pay in size and speed. SCloud+ is, on this reading, the scheme to study and not yet the scheme to deploy.

*The classical component.* Deployments usually pair a post-quantum KEM with a classical exchange, so that a flaw in either leaves the secret protected by the other. A hybrid with a sound combiner is no weaker than its post-quantum half, so the pairing costs little. What has changed this month is how much the classical half is worth. On 2 December the NSA advised national security system operators to flag every elliptic curve except P-384 and P-521, and a joint statement from the National Cyber Director, the NSA and CISA said that disclosures from AI developers affect some cryptography in use but do not present an immediate and widespread threat, without naming the cryptography [Bit26, Pas26]. The UK NCSC has confirmed a new, valid discovery about algorithms in current use, and Mozilla has described a substantial advance in classical cryptanalysis of at least one widely deployed public-key system, again unnamed [Pas26]. Chrome will stop trusting certification authority keys on P-256 from 15 March 2027, and Windows will stop trusting P-256 roots from 23 February 2027 [Bit26, Pas26].

What is confirmed is therefore a set of decisions, not an attack. No break of P-256 has been publicly demonstrated and no official body has called it broken, though some cryptographers read the advisory as implying one and others, among them a former NSA official, call elliptic curve cryptography still solid [Bit26, Pas26]. Which algorithm is affected, and by how much, is not stated, and no statement names Curve25519. If a classical component is wanted, P-384 is the curve the advisory leaves unflagged, and Firefox now prefers it to X25519 where hybrid key exchange is unavailable [Pas26]. Browsers continue to deploy X25519 paired with ML-KEM, which the post-quantum half keeps protected [Pas26]. NIST's final transition plan deprecates quantum-vulnerable public-key algorithms after 2030 and disallows them after 2035 [NIS26], and NIST has said a more aggressive timeline is coming [Pas26].

The scoring in this note concerns the four post-quantum schemes and takes no position on whether the unnamed advance bears on lattices or codes, because nothing public says what it is. These are the circumstances as of 10 December 2026, and they are changing.

## Caveats

The residual score is non-stationary. SCloud+'s position is partly a statement that few people have looked, and it will fall as they do, with no change to the scheme. A ranking that depends on maturity has a shelf life and should carry a date.

Coverage is also partly an artefact of popularity. ML-KEM's maturity is inflated by its status as the mandated default, since attention flowed to it for reasons unrelated to merit. FrodoKEM is under-searched relative to its standing, precisely because it is assumed conservative. Both scores inherit that selection bias.

The structural scores describe the schemes as specified. SCloud+ in particular has changed between versions, so its row describes the NGCC Round 1 level-1 set and would move with the parameters.

## Related work

Post-quantum KEMs are usually compared on performance and claimed security level, not on structure, but the structural intuition is old. FrodoKEM exists because ideal-lattice efficiency costs an extra ring structure whose hardness consequences are uncertain [Bos16], and SCloud+ makes the same argument again one step further along. What this adds is a common scale across lattice and code schemes, with weights taken from where attacks have landed.

The weights rest on the attack literature. On the algebraic axis the realised results are Sendrier's quasi-cyclic speedup [Sen11] and the quantum advance on Ideal-SVP [Cra17], both short of cryptographic parameters. On the geometric axis, the MATZOV dual-attack report is the clearest case of an estimate moving under refinement [MAT22]. On the decoder axis, the decryption-failure literature begins with failure boosting and its directional and multitarget refinements against lattice KEMs [Dan20, Dan22], and extends to attacks on HQC [Guo20a, Don24] and the Fujisaki-Okamoto timing attack on FrodoKEM [Guo20b].

The error-correction layer deserves a separate note, because it has a poor record in post-quantum KEMs and is central to both HQC and SCloud+. A code lets a scheme tolerate a higher per-coordinate error and so reach smaller parameters, and it pays for that with a longer failure tail and one more decoding step on secret data. Both have been turned into attacks. HILA5 added error correction to Ring-LWE and fell to a reaction attack that worked around the code to recover the key under key reuse [Ber18]. LAC used a BCH code to tolerate a high per-bit error rate and fell to key recovery from decryption errors [Guo19]. Decoders have also been shown to leak in general, even when implemented in constant time: the value or validity of the decoded codeword can be told apart through power or electromagnetic emissions [Rav20]. This is why ML-KEM and FrodoKEM avoid a non-trivial code, and it is the background against which SCloud+'s Barnes-Wall layer should be read.

The metric is a triage heuristic and not a proof of security. It sits above concrete security estimation and decides where estimation effort is best spent.

## Bottom line

Keep both numbers. W is the stable one: how much surface a scheme presents, whoever has looked at it. On W, HQC presents the most and FrodoKEM the least, in every draw. R is the dated one: where attention is best spent today. On R, HQC and SCloud+ are the two to look at, and which comes first depends on how much one trusts past scrutiny. At level 1, the decision SCloud+ has to defend is the one it made against Frodo, which is a modulus bit for a decoder.

## References

[Agu18] Aguilar Melchor C, Blazy O, Deneuville J-C, Gaborit P, Zémor G. Efficient encryption from random quasi-cyclic codes. IEEE Trans Inf Theory. 2018;64(5).

[Ber18] Bernstein DJ, Groot Bruinderink L, Lange T, Panny L. HILA5 Pindakaas: on the CCA security of lattice-based encryption with error correction. In: AFRICACRYPT 2018. LNCS vol 10831. p. 203–216.

[Bit26] Bitsight. Is NIST P-256 broken? Security risks and what comes next. Bitsight blog; December 2026. Available from: https://www.bitsight.com/blog/is-nist-p-256-elliptic-curve-broken.

[Bos16] Bos J, Costello C, Ducas L, Mironov I, Naehrig M, Nikolaenko V, Raghunathan A, Stebila D. Frodo: take off the ring! Practical, quantum-secure key exchange from LWE. In: Proc ACM SIGSAC Conf Computer and Communications Security (CCS). 2016.

[Bos18] Bos J, Ducas L, Kiltz E, Lepoint T, Lyubashevsky V, Schanck JM, Schwabe P, Seiler G, Stehlé D. CRYSTALS–Kyber: a CCA-secure module-lattice-based KEM. In: IEEE European Symp on Security and Privacy (EuroS&P). 2018.

[Cra17] Cramer R, Ducas L, Wesolowski B. Short Stickelberger class relations and application to Ideal-SVP. In: EUROCRYPT 2017. LNCS vol 10210. p. 324–348.

[Dan20] D'Anvers J-P, Rossi M, Virdia F. (One) failure is not an option: bootstrapping the search for failures in lattice-based encryption schemes. In: EUROCRYPT 2020. LNCS vol 12107. p. 3–33.

[Dan22] D'Anvers J-P, Batsleer S. Multitarget decryption failure attacks and their application to Saber and Kyber. In: PKC 2022. LNCS vol 13177.

[Don24] Dong H, Guo Q. OT-PCA: new key-recovery plaintext-checking oracle based side-channel attacks on HQC with offline templates. IACR Trans Cryptogr Hardw Embed Syst. 2025;2025(1):251–274.

[Guo19] Guo Q, Johansson T, Yang J. A novel CCA attack using decryption errors against LAC. In: ASIACRYPT 2019. Cryptology ePrint Archive, Paper 2019/1308.

[Guo20a] Guo Q, Johansson T. A new decryption failure attack against HQC. In: ASIACRYPT 2020. LNCS vol 12491. p. 353–382.

[Guo20b] Guo Q, Johansson T, Nilsson A. A key-recovery timing attack on post-quantum primitives using the Fujisaki-Okamoto transformation and its application on FrodoKEM. In: CRYPTO 2020. LNCS vol 12171. p. 359–386.

[Hen26] Henricksen M. FrodoKEM-640, Scloud+-128 and MCloud-11: a comparison. Unpublished analysis note, NGCC Round 1 evaluation; 2026.

[HQC25] Aguilar Melchor C, Aragon N, Bettaieb S, Bidoux L, Blazy O, Bos J, Deneuville J-C, Gaborit P, Lacan J, Persichetti E, Robert J-M, Véron P, Zémor G, et al. HQC: Hamming Quasi-Cyclic — algorithm specification. 2025. Available from: https://pqc-hqc.org. Selected by NIST for standardisation, March 2025.

[MAT22] MATZOV. Report on the security of LWE: improved dual lattice attack. Technical report. Israel Defense Forces; 2022. doi:10.5281/zenodo.6412487.

[NGC26] NGCC Round 1: independent report on the first two months of public evaluation of the Next Generation Commercial Cryptography algorithms. Cryptology ePrint Archive, Paper 2026/3132; 2026.

[NIS24] National Institute of Standards and Technology. FIPS 203: module-lattice-based key-encapsulation mechanism standard. 2024.

[NIS26] Moody D, Perlner R, Regenscheid A, Robinson A, Cooper D. Transition to post-quantum cryptography standards. NIST IR 8547. National Institute of Standards and Technology; October 2026. doi:10.6028/NIST.IR.8547.

[Pas26] Passwork. What is elliptic curve cryptography, and is P-256 still safe? Passwork blog; December 2026. Available from: https://passwork.pro/blog/what-is-elliptic-curve-cryptography/.

[Rav20] Ravi P, Sinha Roy S, Chattopadhyay A, Bhasin S. Generic side-channel attacks on CCA-secure lattice-based PKE and KEMs. IACR Trans Cryptogr Hardw Embed Syst. 2020;2020(3).

[Sen11] Sendrier N. Decoding one out of many. In: PQCrypto 2011. LNCS vol 7071. p. 51–67.

[Wan24] Wang A, Zheng Z, Zhao C, Qiu Z, Tang Y, Mu C. Scloud+: an efficient LWE-based KEM without ring/module structure. In: Security Standardisation Research (SSR) 2024. Cryptology ePrint Archive, Paper 2024/1306.

[Wan26] Wang A, Zheng Z, Zhao C, Qiu Z, Tang Y, Mu C. Scloud+ (kem-35): algorithm specification and reference implementation. Submission to the Next Generation Commercial Cryptography (NGCC) programme, Round 1; 2026.
