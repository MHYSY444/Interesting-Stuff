/* dsa_ntt.S - ML-DSA NTT, inverse and pointwise product, AVX2
 * void dsa_ntt_avx2(int32_t a[256], const int32_t *tab)      */
#include "../src/asm.h"
.intel_syntax noprefix
.text

/*[mul]*/
/* ymm15 = q. b <- b z / R for eight lanes, |b| < q.
 * zqo, zo: the constants for the odd lanes. */
.macro MULZ b, zq, z, zqo, zo, t0, t1, t2
    vpsrlq   \t1, \b, 32            /* odd lanes down              */
    vpmuldq  \t0, \b, \zq           /* even: low half is t         */
    vpmuldq  \t2, \t1, \zqo         /* odd                         */
    vpmuldq  \b, \b, \z
    vpmuldq  \t1, \t1, \zo
    vpmuldq  \t0, \t0, ymm15
    vpmuldq  \t2, \t2, ymm15
    vpsubq   \b, \b, \t0            /* low halves cancel           */
    vpsubq   \t1, \t1, \t2
    vpsrlq   \b, \b, 32
    vpblendd \b, \b, \t1, 0xaa      /* high halves, interleaved    */
.endm
/*[end]*/

.macro CT a, b, zq, z, zqo, zo
    MULZ     \b, \zq, \z, \zqo, \zo, ymm8, ymm9, ymm10
    vpsubd   ymm8, \a, \b
    vpaddd   \a, \a, \b
    vmovdqa  \b, ymm8
.endm
.macro GS a, b, zq, z, zqo, zo
    vpsubd   ymm11, \a, \b
    vpaddd   \a, \a, \b
    vmovdqa  \b, ymm11
    MULZ     \b, \zq, \z, \zqo, \zo, ymm8, ymm9, ymm10
.endm
.macro ZETA n
    vpbroadcastd ymm12, [rsi + 8*\n]
    vpbroadcastd ymm13, [rsi + 8*\n + 4]
.endm

.macro SPLIT128 a, b, t
    vperm2i128  \t, \a, \b, 0x31
    vperm2i128  \a, \a, \b, 0x20
    vmovdqa     \b, \t
.endm
.macro SPLIT64 a, b, t
    vpunpckhqdq \t, \a, \b
    vpunpcklqdq \a, \a, \b
    vmovdqa     \b, \t
.endm
.macro SPLIT32 a, b, t
    vpsrlq      \t, \a, 32
    vpblendd    \t, \t, \b, 0xaa
    vpsllq      \b, \b, 32
    vpblendd    \a, \a, \b, 0xaa
    vmovdqa     \b, \t
.endm
.macro QVEC
    mov          eax, 8380417
    vmovd        xmm15, eax
    vpbroadcastd ymm15, xmm15
.endm

/*[fwd]*/
.globl SYM(dsa_ntt_avx2)
.p2align 5
SYM(dsa_ntt_avx2):
    QVEC
    .set off, 0
    .rept 4                                 /* layers 1, 2, 3      */
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa ymm\i, [rdi + 128*\i + off]
    .endr
    ZETA 0
    .irp p, "ymm0,ymm4", "ymm1,ymm5", "ymm2,ymm6", "ymm3,ymm7"
    CT \p, ymm12, ymm13, ymm12, ymm13
    .endr
    ZETA 1
    CT ymm0, ymm2, ymm12, ymm13, ymm12, ymm13
    CT ymm1, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 2
    CT ymm4, ymm6, ymm12, ymm13, ymm12, ymm13
    CT ymm5, ymm7, ymm12, ymm13, ymm12, ymm13
    ZETA 3
    CT ymm0, ymm1, ymm12, ymm13, ymm12, ymm13
    ZETA 4
    CT ymm2, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 5
    CT ymm4, ymm5, ymm12, ymm13, ymm12, ymm13
    ZETA 6
    CT ymm6, ymm7, ymm12, ymm13, ymm12, ymm13
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa [rdi + 128*\i + off], ymm\i
    .endr
    .set off, off + 32
    .endr
    /*[end]*/

    add  rsi, 64
    mov  ecx, 8
1:  vmovdqa ymm0, [rdi]                     /* one block of 32     */
    vmovdqa ymm1, [rdi + 32]
    vmovdqa ymm2, [rdi + 64]
    vmovdqa ymm3, [rdi + 96]
    ZETA 0
    CT ymm0, ymm2, ymm12, ymm13, ymm12, ymm13        /* layer 4     */
    CT ymm1, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 1
    CT ymm0, ymm1, ymm12, ymm13, ymm12, ymm13        /* layer 5     */
    ZETA 2
    CT ymm2, ymm3, ymm12, ymm13, ymm12, ymm13
    SPLIT128 ymm0, ymm1, ymm8
    SPLIT128 ymm2, ymm3, ymm8
    CT ymm0, ymm1, [rsi + 32], [rsi + 64], [rsi + 32], [rsi + 64]
    CT ymm2, ymm3, [rsi + 96], [rsi + 128], [rsi + 96], [rsi + 128]
    SPLIT64 ymm0, ymm1, ymm8
    SPLIT64 ymm2, ymm3, ymm8
    CT ymm0, ymm1, [rsi + 160], [rsi + 192], [rsi + 160], [rsi + 192]
    CT ymm2, ymm3, [rsi + 224], [rsi + 256], [rsi + 224], [rsi + 256]
    SPLIT32 ymm0, ymm1, ymm8
    SPLIT32 ymm2, ymm3, ymm8
    vmovshdup ymm13, [rsi + 288]            /* odd-lane constants  */
    vmovshdup ymm14, [rsi + 320]
    CT ymm0, ymm1, [rsi + 288], [rsi + 320], ymm13, ymm14
    vmovshdup ymm13, [rsi + 352]
    vmovshdup ymm14, [rsi + 384]
    CT ymm2, ymm3, [rsi + 352], [rsi + 384], ymm13, ymm14
    SPLIT32 ymm0, ymm1, ymm8
    SPLIT32 ymm2, ymm3, ymm8
    SPLIT64 ymm0, ymm1, ymm8
    SPLIT64 ymm2, ymm3, ymm8
    SPLIT128 ymm0, ymm1, ymm8
    SPLIT128 ymm2, ymm3, ymm8
    vmovdqa [rdi], ymm0
    vmovdqa [rdi + 32], ymm1
    vmovdqa [rdi + 64], ymm2
    vmovdqa [rdi + 96], ymm3
    add  rdi, 128
    add  rsi, 416
    dec  ecx
    jnz  1b
    vzeroupper
    ret

.globl SYM(dsa_invntt_avx2)
.p2align 5
SYM(dsa_invntt_avx2):
    QVEC
    mov  rdx, rsi
    add  rsi, 64
    mov  ecx, 8
1:  vmovdqa ymm0, [rdi]
    vmovdqa ymm1, [rdi + 32]
    vmovdqa ymm2, [rdi + 64]
    vmovdqa ymm3, [rdi + 96]
    SPLIT128 ymm0, ymm1, ymm8
    SPLIT128 ymm2, ymm3, ymm8
    SPLIT64 ymm0, ymm1, ymm8
    SPLIT64 ymm2, ymm3, ymm8
    SPLIT32 ymm0, ymm1, ymm8
    SPLIT32 ymm2, ymm3, ymm8
    vmovshdup ymm13, [rsi + 288]
    vmovshdup ymm14, [rsi + 320]
    GS ymm0, ymm1, [rsi + 288], [rsi + 320], ymm13, ymm14
    vmovshdup ymm13, [rsi + 352]
    vmovshdup ymm14, [rsi + 384]
    GS ymm2, ymm3, [rsi + 352], [rsi + 384], ymm13, ymm14
    SPLIT32 ymm0, ymm1, ymm8
    SPLIT32 ymm2, ymm3, ymm8
    GS ymm0, ymm1, [rsi + 160], [rsi + 192], [rsi + 160], [rsi + 192]
    GS ymm2, ymm3, [rsi + 224], [rsi + 256], [rsi + 224], [rsi + 256]
    SPLIT64 ymm0, ymm1, ymm8
    SPLIT64 ymm2, ymm3, ymm8
    GS ymm0, ymm1, [rsi + 32], [rsi + 64], [rsi + 32], [rsi + 64]
    GS ymm2, ymm3, [rsi + 96], [rsi + 128], [rsi + 96], [rsi + 128]
    SPLIT128 ymm0, ymm1, ymm8
    SPLIT128 ymm2, ymm3, ymm8
    ZETA 1
    GS ymm0, ymm1, ymm12, ymm13, ymm12, ymm13
    ZETA 2
    GS ymm2, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 0
    GS ymm0, ymm2, ymm12, ymm13, ymm12, ymm13
    GS ymm1, ymm3, ymm12, ymm13, ymm12, ymm13
    vmovdqa [rdi], ymm0
    vmovdqa [rdi + 32], ymm1
    vmovdqa [rdi + 64], ymm2
    vmovdqa [rdi + 96], ymm3
    add  rdi, 128
    add  rsi, 416
    dec  ecx
    jnz  1b
    sub  rdi, 1024
    mov  rsi, rdx

    .set off, 0
    .rept 4
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa ymm\i, [rdi + 128*\i + off]
    .endr
    ZETA 3
    GS ymm0, ymm1, ymm12, ymm13, ymm12, ymm13
    ZETA 4
    GS ymm2, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 5
    GS ymm4, ymm5, ymm12, ymm13, ymm12, ymm13
    ZETA 6
    GS ymm6, ymm7, ymm12, ymm13, ymm12, ymm13
    ZETA 1
    GS ymm0, ymm2, ymm12, ymm13, ymm12, ymm13
    GS ymm1, ymm3, ymm12, ymm13, ymm12, ymm13
    ZETA 2
    GS ymm4, ymm6, ymm12, ymm13, ymm12, ymm13
    GS ymm5, ymm7, ymm12, ymm13, ymm12, ymm13
    ZETA 0                                  /* z1^-1 R/256         */
    .irp p, "ymm0,ymm4", "ymm1,ymm5", "ymm2,ymm6", "ymm3,ymm7"
    GS \p, ymm12, ymm13, ymm12, ymm13
    .endr
    ZETA 7                                  /* R/256               */
    .irp i, 0,1,2,3
    MULZ ymm\i, ymm12, ymm13, ymm12, ymm13, ymm8, ymm9, ymm10
    .endr
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa [rdi + 128*\i + off], ymm\i
    .endr
    .set off, off + 32
    .endr
    vzeroupper
    ret

/* void dsa_pointwise_acc_avx2(int32_t r[256], const int32_t *a,
 *                             const int32_t *b, unsigned l)         */
/*[pointwise]*/
.globl SYM(dsa_pointwise_acc_avx2)
.p2align 5
SYM(dsa_pointwise_acc_avx2):
    QVEC
    mov          eax, 58728449              /* q^-1 mod 2^32       */
    vmovd        xmm14, eax
    vpbroadcastd ymm14, xmm14
    mov          r9d, 32
1:  vpxor        ymm0, ymm0, ymm0           /* even lanes, 64-bit  */
    vpxor        ymm1, ymm1, ymm1           /* odd lanes           */
    xor          eax, eax
    mov          r10d, ecx
2:  vmovdqa      ymm2, [rsi + rax]
    vmovdqa      ymm3, [rdx + rax]
    vpmuldq      ymm4, ymm2, ymm3
    vpsrlq       ymm2, ymm2, 32
    vpsrlq       ymm3, ymm3, 32
    vpmuldq      ymm5, ymm2, ymm3
    vpaddq       ymm0, ymm0, ymm4
    vpaddq       ymm1, ymm1, ymm5
    add          eax, 1024
    dec          r10d
    jnz          2b
    vpmuldq      ymm2, ymm0, ymm14          /* one reduction       */
    vpmuldq      ymm3, ymm1, ymm14
    vpmuldq      ymm2, ymm2, ymm15
    vpmuldq      ymm3, ymm3, ymm15
    vpsubq       ymm0, ymm0, ymm2
    vpsubq       ymm1, ymm1, ymm3
    vpsrlq       ymm0, ymm0, 32
    vpblendd     ymm0, ymm0, ymm1, 0xaa
    vmovdqa      [rdi], ymm0
    add          rsi, 32
    add          rdx, 32
    add          rdi, 32
    dec          r9d
    jnz          1b
    vzeroupper
    ret
/*[end]*/
END_FILE
