# ML-KEM, ML-DSA and FrodoKEM on x86-64 and Armv8-A: source code

The library that the book's listings come from. C11 with GNU extensions; GCC or Clang; Linux or macOS.

    make check     kernels against portable C, then 855 NIST ACVP cases
    make check KAT=<dir>   adds the 600 FrodoKEM known-answer tests
    make bench     timings (TSC cycles on x86-64, nanoseconds elsewhere)
    make scalar    the three scalar ML-DSA transforms
    make profile   share of time per kernel group (x86-64)
    make ct        secret-dependent branches and addresses (needs Valgrind)
    make arm       cross-compile and test AArch64 under qemu (x86-64 Linux)
    make gen       regenerate constant tables and Keccak kernels

`src/` portable C, `x86/` and `arm/` assembly, `frodo/` FrodoKEM, `tools/` generators,
`test/` tests and benchmarks.

The FrodoKEM `.rsp` vectors are not included here because they are 72 MB. Take them from
`FrodoKEM/KAT` of https://github.com/microsoft/PQCrypto-LWEKE and pass the directory as
`KAT=`; without it the FrodoKEM test reports SKIPPED and the rest still runs.

The AArch64 code was tested in an emulator and assembled for Mach-O, but not run on Arm hardware.
`book/` holds the LaTeX source; `book/mk.sh` builds it.
