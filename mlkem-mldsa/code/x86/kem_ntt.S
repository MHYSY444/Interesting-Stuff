/* kem_ntt.S - ML-KEM NTT and inverse, AVX2
 * void kem_ntt_avx2(int16_t a[256], const int16_t *tab)      */
#include "../src/asm.h"
.intel_syntax noprefix
.text

/*[ct]*/
/* ymm15 = q. (a, b) <- (a + zb, a - zb).
 * zq and z may be registers or memory; t is scratch. */
.macro CT a, b, zq, z, t
    vpmullw  \t, \b, \zq            /* low half of b * z/q         */
    vpmulhw  \b, \b, \z             /* high half of b * z          */
    vpmulhw  \t, \t, ymm15          /* high half of t * q          */
    vpsubw   \b, \b, \t             /* p = zb, |p| < q             */
    vpsubw   \t, \a, \b
    vpaddw   \a, \a, \b
    vmovdqa  \b, \t                 /* removed at rename           */
.endm
/*[end]*/

/*[gs]*/
/* (a, b) <- (a + b, (a - b) z) */
.macro GS a, b, zq, z, t
    vpsubw   \t, \a, \b
    vpaddw   \a, \a, \b
    vpmullw  \b, \t, \zq
    vpmulhw  \t, \t, \z
    vpmulhw  \b, \b, ymm15
    vpsubw   \b, \t, \b
.endm

/* ymm14 = 20159, ymm11 = 32: r <- r mod q, centred */
.macro BARRETT r, t
    vpmulhw  \t, \r, ymm14
    vpmulhrsw \t, \t, ymm11         /* round(20159 r / 2^26)       */
    vpmullw  \t, \t, ymm15
    vpsubw   \r, \r, \t
.endm
/*[end]*/

/*[shuf]*/
/* each macro is its own inverse up to register names */
.macro SPLIT128 a, b, t             /* a = [a0 b0], b = [a1 b1]    */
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
    vpblendd    \t, \t, \b, 0xaa    /* odd dwords of a, then of b  */
    vpsllq      \b, \b, 32
    vpblendd    \a, \a, \b, 0xaa    /* even dwords                 */
    vmovdqa     \b, \t
.endm
/*[end]*/

/*[fwd]*/
.globl SYM(kem_ntt_avx2)
.p2align 5
SYM(kem_ntt_avx2):
    mov          eax, 0x0d010d01            /* q, twice            */
    vmovd        xmm15, eax
    vpbroadcastd ymm15, xmm15

    .set off, 0
    .rept 2                                 /* layers 1, 2, 3      */
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa ymm\i, [rdi + 64*\i + off]
    .endr
    vpbroadcastd ymm12, [rsi]
    vpbroadcastd ymm13, [rsi + 4]
    CT ymm0, ymm4, ymm12, ymm13, ymm8
    CT ymm1, ymm5, ymm12, ymm13, ymm9
    CT ymm2, ymm6, ymm12, ymm13, ymm10
    CT ymm3, ymm7, ymm12, ymm13, ymm11
    vpbroadcastd ymm12, [rsi + 8]
    vpbroadcastd ymm13, [rsi + 12]
    vpbroadcastd ymm14, [rsi + 16]
    CT ymm0, ymm2, ymm12, ymm13, ymm8
    CT ymm1, ymm3, ymm12, ymm13, ymm9
    vpbroadcastd ymm13, [rsi + 20]
    CT ymm4, ymm6, ymm14, ymm13, ymm10
    CT ymm5, ymm7, ymm14, ymm13, ymm11
    vpbroadcastd ymm12, [rsi + 24]
    vpbroadcastd ymm13, [rsi + 28]
    CT ymm0, ymm1, ymm12, ymm13, ymm8
    vpbroadcastd ymm12, [rsi + 32]
    vpbroadcastd ymm13, [rsi + 36]
    CT ymm2, ymm3, ymm12, ymm13, ymm9
    vpbroadcastd ymm12, [rsi + 40]
    vpbroadcastd ymm13, [rsi + 44]
    CT ymm4, ymm5, ymm12, ymm13, ymm10
    vpbroadcastd ymm12, [rsi + 48]
    vpbroadcastd ymm13, [rsi + 52]
    CT ymm6, ymm7, ymm12, ymm13, ymm11
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa [rdi + 64*\i + off], ymm\i
    .endr
    .set off, off + 32
    .endr
    /*[end]*/

    /*[fwd2]*/
    add  rsi, 64
    mov  eax, 0x4ebf4ebf                    /* 20159               */
    vmovd        xmm14, eax
    vpbroadcastd ymm14, xmm14
    mov  eax, 0x00200020                    /* 32: a rounded >> 10 */
    vmovd        xmm11, eax
    vpbroadcastd ymm11, xmm11
    mov  ecx, 4
1:                                          /* two blocks of 32    */
    vmovdqa ymm0, [rdi]
    vmovdqa ymm2, [rdi + 32]
    vmovdqa ymm1, [rdi + 64]
    vmovdqa ymm3, [rdi + 96]
    vpbroadcastd ymm12, [rsi]
    vpbroadcastd ymm13, [rsi + 4]
    CT ymm0, ymm2, ymm12, ymm13, ymm8       /* layer 4             */
    vpbroadcastd ymm12, [rsi + 224]
    vpbroadcastd ymm13, [rsi + 228]
    CT ymm1, ymm3, ymm12, ymm13, ymm9
    SPLIT128 ymm0, ymm2, ymm8
    SPLIT128 ymm1, ymm3, ymm9
    CT ymm0, ymm2, [rsi + 32], [rsi + 64], ymm8
    CT ymm1, ymm3, [rsi + 256], [rsi + 288], ymm9
    SPLIT64 ymm0, ymm2, ymm8
    SPLIT64 ymm1, ymm3, ymm9
    CT ymm0, ymm2, [rsi + 96], [rsi + 128], ymm8
    CT ymm1, ymm3, [rsi + 320], [rsi + 352], ymm9
    SPLIT32 ymm0, ymm2, ymm8
    SPLIT32 ymm1, ymm3, ymm9
    CT ymm0, ymm2, [rsi + 160], [rsi + 192], ymm8
    CT ymm1, ymm3, [rsi + 384], [rsi + 416], ymm9
    .irp i, 0,1,2,3
    BARRETT ymm\i, ymm8
    .endr
    SPLIT32 ymm0, ymm2, ymm8                /* back to standard    */
    SPLIT32 ymm1, ymm3, ymm9                /* coefficient order   */
    SPLIT64 ymm0, ymm2, ymm8
    SPLIT64 ymm1, ymm3, ymm9
    SPLIT128 ymm0, ymm2, ymm8
    SPLIT128 ymm1, ymm3, ymm9
    vmovdqa [rdi], ymm0
    vmovdqa [rdi + 32], ymm2
    vmovdqa [rdi + 64], ymm1
    vmovdqa [rdi + 96], ymm3
    add  rdi, 128
    add  rsi, 448
    dec  ecx
    jnz  1b
    vzeroupper
    ret
    /*[end]*/

.globl SYM(kem_invntt_avx2)
.p2align 5
SYM(kem_invntt_avx2):
    mov          eax, 0x0d010d01
    vmovd        xmm15, eax
    vpbroadcastd ymm15, xmm15
    mov  eax, 0x4ebf4ebf
    vmovd        xmm14, eax
    vpbroadcastd ymm14, xmm14
    mov  eax, 0x00200020                    /* 32: a rounded >> 10 */
    vmovd        xmm11, eax
    vpbroadcastd ymm11, xmm11
    lea  rdx, [rsi + 64]
    mov  ecx, 4
1:
    vmovdqa ymm0, [rdi]
    vmovdqa ymm2, [rdi + 32]
    vmovdqa ymm1, [rdi + 64]
    vmovdqa ymm3, [rdi + 96]
    SPLIT128 ymm0, ymm2, ymm8
    SPLIT128 ymm1, ymm3, ymm9
    SPLIT64 ymm0, ymm2, ymm8
    SPLIT64 ymm1, ymm3, ymm9
    SPLIT32 ymm0, ymm2, ymm8
    SPLIT32 ymm1, ymm3, ymm9
    GS ymm0, ymm2, [rdx + 160], [rdx + 192], ymm8
    GS ymm1, ymm3, [rdx + 384], [rdx + 416], ymm9
    SPLIT32 ymm0, ymm2, ymm8
    SPLIT32 ymm1, ymm3, ymm9
    GS ymm0, ymm2, [rdx + 96], [rdx + 128], ymm8
    GS ymm1, ymm3, [rdx + 320], [rdx + 352], ymm9
    SPLIT64 ymm0, ymm2, ymm8
    SPLIT64 ymm1, ymm3, ymm9
    GS ymm0, ymm2, [rdx + 32], [rdx + 64], ymm8
    GS ymm1, ymm3, [rdx + 256], [rdx + 288], ymm9
    BARRETT ymm0, ymm8                      /* sums reached 8q     */
    BARRETT ymm1, ymm9
    SPLIT128 ymm0, ymm2, ymm8
    SPLIT128 ymm1, ymm3, ymm9
    vpbroadcastd ymm12, [rdx]
    vpbroadcastd ymm13, [rdx + 4]
    GS ymm0, ymm2, ymm12, ymm13, ymm8
    vpbroadcastd ymm12, [rdx + 224]
    vpbroadcastd ymm13, [rdx + 228]
    GS ymm1, ymm3, ymm12, ymm13, ymm9
    vmovdqa [rdi], ymm0
    vmovdqa [rdi + 32], ymm2
    vmovdqa [rdi + 64], ymm1
    vmovdqa [rdi + 96], ymm3
    add  rdi, 128
    add  rdx, 448
    dec  ecx
    jnz  1b
    sub  rdi, 512

    .set off, 0
    .rept 2
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa ymm\i, [rdi + 64*\i + off]
    .endr
    vpbroadcastd ymm12, [rsi + 24]
    vpbroadcastd ymm13, [rsi + 28]
    GS ymm0, ymm1, ymm12, ymm13, ymm8
    vpbroadcastd ymm12, [rsi + 32]
    vpbroadcastd ymm13, [rsi + 36]
    GS ymm2, ymm3, ymm12, ymm13, ymm9
    vpbroadcastd ymm12, [rsi + 40]
    vpbroadcastd ymm13, [rsi + 44]
    GS ymm4, ymm5, ymm12, ymm13, ymm10
    vpbroadcastd ymm12, [rsi + 48]
    vpbroadcastd ymm13, [rsi + 52]
    GS ymm6, ymm7, ymm12, ymm13, ymm9
    vpbroadcastd ymm12, [rsi + 8]
    vpbroadcastd ymm13, [rsi + 12]
    GS ymm0, ymm2, ymm12, ymm13, ymm8
    GS ymm1, ymm3, ymm12, ymm13, ymm9
    vpbroadcastd ymm12, [rsi + 16]
    vpbroadcastd ymm13, [rsi + 20]
    GS ymm4, ymm6, ymm12, ymm13, ymm10
    GS ymm5, ymm7, ymm12, ymm13, ymm9
    BARRETT ymm0, ymm8
    BARRETT ymm4, ymm8
    vpbroadcastd ymm12, [rsi]               /* z1^-1 R/128         */
    vpbroadcastd ymm13, [rsi + 4]
    GS ymm0, ymm4, ymm12, ymm13, ymm8
    GS ymm1, ymm5, ymm12, ymm13, ymm9
    GS ymm2, ymm6, ymm12, ymm13, ymm10
    GS ymm3, ymm7, ymm12, ymm13, ymm9
    vpbroadcastd ymm12, [rsi + 56]          /* R/128               */
    vpbroadcastd ymm13, [rsi + 60]
    .irp i, 0,1,2,3
    vpmullw ymm8, ymm\i, ymm12
    vpmulhw ymm\i, ymm\i, ymm13
    vpmulhw ymm8, ymm8, ymm15
    vpsubw  ymm\i, ymm\i, ymm8
    .endr
    .irp i, 0,1,2,3,4,5,6,7
    vmovdqa [rdi + 64*\i + off], ymm\i
    .endr
    .set off, off + 32
    .endr
    vzeroupper
    ret

/* void kem_basemul_acc_avx2(int16_t r[256], const int16_t *a,
 *     const int16_t *b, const int16_t *bz, unsigned k)              */
/*[basemul]*/
.globl SYM(kem_basemul_acc_avx2)
.p2align 5
SYM(kem_basemul_acc_avx2):
    mov          eax, 0x0d010d01            /* q                   */
    vmovd        xmm15, eax
    vpbroadcastd ymm15, xmm15
    mov          eax, 0xf301f301            /* q^-1 mod 2^16       */
    vmovd        xmm14, eax
    vpbroadcastd ymm14, xmm14
    mov          r9d, 16                    /* 16 vectors          */
1:  vpxor        ymm0, ymm0, ymm0
    vpxor        ymm1, ymm1, ymm1
    xor          eax, eax                   /* offset of a_i, b_i  */
    mov          r10d, r8d
2:  vmovdqa      ymm2, [rsi + rax]
    vpmaddwd     ymm3, ymm2, [rcx + rax]    /* a0 b0 + a1 b1 z     */
    vpshufhw     ymm2, ymm2, 0xb1
    vpshuflw     ymm2, ymm2, 0xb1
    vpmaddwd     ymm4, ymm2, [rdx + rax]    /* a1 b0 + a0 b1       */
    vpaddd       ymm0, ymm0, ymm3
    vpaddd       ymm1, ymm1, ymm4
    add          eax, 512
    dec          r10d
    jnz          2b
    vpslld       ymm2, ymm1, 16
    vpblendw     ymm2, ymm0, ymm2, 0xaa     /* 16 low halves       */
    vpsrld       ymm3, ymm0, 16
    vpblendw     ymm3, ymm3, ymm1, 0xaa     /* 16 high halves      */
    vpmullw      ymm2, ymm2, ymm14
    vpmulhw      ymm2, ymm2, ymm15
    vpsubw       ymm3, ymm3, ymm2
    vmovdqa      [rdi], ymm3
    add          rsi, 32
    add          rdx, 32
    add          rcx, 32
    add          rdi, 32
    dec          r9d
    jnz          1b
    vzeroupper
    ret
/*[end]*/

/* void kem_mulcache_avx2(int16_t bz[256], const int16_t b[256],
 *                        const int16_t *tab)                        */
.globl SYM(kem_mulcache_avx2)
.p2align 5
SYM(kem_mulcache_avx2):
    mov          eax, 0x0d010d01
    vmovd        xmm15, eax
    vpbroadcastd ymm15, xmm15
    mov          ecx, 16
1:  vmovdqa      ymm0, [rsi]
    vpmullw      ymm1, ymm0, [rdx]
    vpmulhw      ymm0, ymm0, [rdx + 32]
    vpmulhw      ymm1, ymm1, ymm15
    vpsubw       ymm0, ymm0, ymm1
    vmovdqa      [rdi], ymm0
    add          rsi, 32
    add          rdi, 32
    add          rdx, 64
    dec          ecx
    jnz          1b
    vzeroupper
    ret
END_FILE
