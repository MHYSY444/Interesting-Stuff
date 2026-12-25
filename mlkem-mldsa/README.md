# ML-KEM and ML-DSA on x86-64 and Armv8-A

*How the two lattice standards are actually built, from the number theory down to the vector
instruction, with FrodoKEM as the control case.*

A 131-page A4 book. **[Read the PDF](mlkem-mldsa.pdf)**

Every listing in the book is cut from a working library, and the library is here too. Nothing was
written for the page and then hoped to compile: the snippets are extracted from the source at build
time, so a listing that appears in the book is a listing that passed the tests.

## What the book covers

**Part I — Principles.** The lattice problems the two standards rest on, and why module lattices
sit where they do between plain LWE and the ring version. Modular arithmetic as a machine actually
performs it: signed Montgomery reduction, Barrett reduction, Barrett multiplication, and the signed
form of Plantard multiplication. A chapter on the number theoretic transform — Cooley-Tukey and
Gentleman-Sande butterflies, bit-reversed order, why ML-KEM stops a layer early and what that costs
in the pointwise multiplication. Keccak, the sponge, and the four parallel streams that the standards
spend most of their time inside.

**Part II — C implementation.** Both schemes written out in portable C, through a back-end table
that the tests can address entry by entry. Sampling, packing, compression, the hint mechanism,
rejection in signing, and the constant-time discipline that holds all of it together.

**Part III — Optimisation.** AVX2, AVX-512 and Neon kernels for the transforms and for Keccak; lazy
rotation on AArch64, where storing the lanes pre-rotated lets the shifted-operand logical instructions
absorb ρ for free; a chapter on mixing scalar and vector code, weaving two independent instruction
streams across disjoint register files; and a chapter on FrodoKEM as the same scheme with the ring
taken out, which measures what the ring is worth — 57×, 78× and 104× at categories 1, 3 and 5.

**Appendices.** A survey of the cryptanalysis, including the galactic quasi-polynomial result of
November 2026 and where it leaves the parameter sets. A survey of attacks on implementations rather
than on designs. And an argument that the two kinds of expertise are not separable: that a scheme
designed without knowledge of the microarchitecture will be slower than it needed to be, in ways no
amount of later optimisation recovers.

## The library

```
cd code
make check     kernel contracts, then 855 NIST ACVP vectors on every back end
make bench     timings
make ct        secret-dependent branches and addresses, under Valgrind
make arm       cross-compile and test AArch64 under qemu
make gen       regenerate the constant tables and the Keccak kernels
```

Both schemes at all parameter sets, plus FrodoKEM at all six. The AArch64 code was tested in an
emulator and assembled for Mach-O, but has not been run on Arm hardware. The FrodoKEM known-answer
vectors are 72 MB and are not included; `make check KAT=<dir>` picks them up from a copy of
[PQCrypto-LWEKE](https://github.com/microsoft/PQCrypto-LWEKE), and without them that one test reports
SKIPPED while the rest still runs.

## Rebuilding the book

```
cd book && ./mk.sh
```

Needs `pdflatex`, `makeindex` and `python3`. `mksnip.py` re-cuts every listing from `../code` before
the first pass, so the book cannot drift from the library.

## Two things the writing turned up

Writing a book against a real implementation finds bugs that writing either one alone does not.

The AVX2 ML-KEM transform passed every kernel test and failed exactly one of the 855 ACVP vectors.
The final Barrett reduction rounded down, so results landed in [0, q] inclusive, and canonicalisation
then wrote q into a key where zero was required. The kernel test's bound was q rather than q−1; with
the bound tightened, the old kernel failed 3544 times. That is §12.3.

The AES behind FrodoKEM's matrix had a table-based core and an AES-NI path, chosen inside the
function by a processor feature test. The FIPS 197 vectors passed on x86 because they only ever ran
through AES-NI. On AArch64, which has no such path, all 600 known-answer tests failed in every field:
the portable core had `|` where it needed `^` in the GF(2⁸) doubling. A fast path selected inside the
function it replaces is not a path a test can address — everything else in the library is reached
through the back-end table, and that was the one kernel dispatching privately. It now exports
`aes_ecb_c` beside `aes_ecb`, and the test runs the vectors through both.

Matt Henricksen and Claude Opus 5.0 — December 2026
