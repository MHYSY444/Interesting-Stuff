/* kem_ntt.S - ML-KEM NTT and inverse, Armv8-A Neon
 * void kem_ntt_neon(int16_t a[256], const int16_t *tab)      */
#include "../src/asm.h"
.text

/*[ct]*/
/* v0 = {q, z1..z7}, v1 = {20159, z1'..z7'}
 * (a, b) <- (a + zb, a - zb), z and z' in lane \i of \z and \zp */
.macro CTL a, b, z, zp, i, t0, t1
    mul      \t0\().8h, \b\().8h, \z\().h[\i]
    sqrdmulh \t1\().8h, \b\().8h, \zp\().h[\i]
    mls      \t0\().8h, \t1\().8h, v0.h[0]
    sub      \b\().8h, \a\().8h, \t0\().8h
    add      \a\().8h, \a\().8h, \t0\().8h
.endm
/*[end]*/
/* the same with a vector of constants */
.macro CTV a, b, z, zp, t0, t1
    mul      \t0\().8h, \b\().8h, \z\().8h
    sqrdmulh \t1\().8h, \b\().8h, \zp\().8h
    mls      \t0\().8h, \t1\().8h, v0.h[0]
    sub      \b\().8h, \a\().8h, \t0\().8h
    add      \a\().8h, \a\().8h, \t0\().8h
.endm
/* (a, b) <- (a + b, (a - b) z) */
.macro GSL a, b, z, zp, i, t0, t1
    sub      \t0\().8h, \a\().8h, \b\().8h
    add      \a\().8h, \a\().8h, \b\().8h
    mul      \b\().8h, \t0\().8h, \z\().h[\i]
    sqrdmulh \t1\().8h, \t0\().8h, \zp\().h[\i]
    mls      \b\().8h, \t1\().8h, v0.h[0]
.endm
.macro GSV a, b, z, zp, t0, t1
    sub      \t0\().8h, \a\().8h, \b\().8h
    add      \a\().8h, \a\().8h, \b\().8h
    mul      \b\().8h, \t0\().8h, \z\().8h
    sqrdmulh \t1\().8h, \t0\().8h, \zp\().8h
    mls      \b\().8h, \t1\().8h, v0.h[0]
.endm
/*[barrett]*/
.macro BARRETT r, t
    sqdmulh  \t\().8h, \r\().8h, v1.h[0]
    srshr    \t\().8h, \t\().8h, #11
    mls      \r\().8h, \t\().8h, v0.h[0]
.endm
/*[end]*/
/*[trn]*/
.macro SPLIT w, a, b, t             /* w = 2d or 4s; self-inverse   */
    trn2 \t\().\w, \a\().\w, \b\().\w
    trn1 \a\().\w, \a\().\w, \b\().\w
    mov  \b\().16b, \t\().16b
.endm
/*[end]*/
.macro SAVE
    stp  d8, d9, [sp, #-64]!
    stp  d10, d11, [sp, #16]
    stp  d12, d13, [sp, #32]
    stp  d14, d15, [sp, #48]
.endm
.macro RESTORE
    ldp  d10, d11, [sp, #16]
    ldp  d12, d13, [sp, #32]
    ldp  d14, d15, [sp, #48]
    ldp  d8, d9, [sp], #64
.endm

/*[fwd]*/
.globl SYM(kem_ntt_neon)
.p2align 5
SYM(kem_ntt_neon):
    SAVE
    ldp  q0, q1, [x1], #48
    mov  x2, x0
    mov  x3, #4
1:  ldr  q16, [x2, #0]                      /* layers 1, 2, 3      */
    ldr  q17, [x2, #64]
    ldr  q18, [x2, #128]
    ldr  q19, [x2, #192]
    ldr  q20, [x2, #256]
    ldr  q21, [x2, #320]
    ldr  q22, [x2, #384]
    ldr  q23, [x2, #448]
    CTL  v16, v20, v0, v1, 1, v24, v28
    CTL  v17, v21, v0, v1, 1, v25, v29
    CTL  v18, v22, v0, v1, 1, v26, v30
    CTL  v19, v23, v0, v1, 1, v27, v31
    CTL  v16, v18, v0, v1, 2, v24, v28
    CTL  v17, v19, v0, v1, 2, v25, v29
    CTL  v20, v22, v0, v1, 3, v26, v30
    CTL  v21, v23, v0, v1, 3, v27, v31
    CTL  v16, v17, v0, v1, 4, v24, v28
    CTL  v18, v19, v0, v1, 5, v25, v29
    CTL  v20, v21, v0, v1, 6, v26, v30
    CTL  v22, v23, v0, v1, 7, v27, v31
    str  q17, [x2, #64]
    str  q18, [x2, #128]
    str  q19, [x2, #192]
    str  q20, [x2, #256]
    str  q21, [x2, #320]
    str  q22, [x2, #384]
    str  q23, [x2, #448]
    str  q16, [x2], #16
    subs x3, x3, #1
    b.ne 1b
    /*[end]*/

    /*[fwd2]*/
    mov  x3, #8
2:  ldp  q16, q17, [x0]                     /* one block of 32     */
    ldp  q18, q19, [x0, #32]
    ldr  q2, [x1], #16                      /* z8 z16 z17, primes  */
    ldp  q3, q4, [x1], #32                  /* layer 6             */
    ldp  q5, q6, [x1], #32
    ldp  q7, q8, [x1], #32                  /* layer 7             */
    ldp  q9, q10, [x1], #32
    dup  v11.2d, v2.d[1]
    CTL  v16, v18, v2, v11, 0, v24, v28     /* layer 4             */
    CTL  v17, v19, v2, v11, 0, v25, v29
    CTL  v16, v17, v2, v11, 1, v24, v28     /* layer 5             */
    CTL  v18, v19, v2, v11, 2, v25, v29
    SPLIT 2d, v16, v17, v26
    SPLIT 2d, v18, v19, v27
    CTV  v16, v17, v3, v4, v24, v28
    CTV  v18, v19, v5, v6, v25, v29
    SPLIT 4s, v16, v17, v26
    SPLIT 4s, v18, v19, v27
    CTV  v16, v17, v7, v8, v24, v28
    CTV  v18, v19, v9, v10, v25, v29
    BARRETT v16, v24
    BARRETT v17, v25
    BARRETT v18, v26
    BARRETT v19, v27
    SPLIT 4s, v16, v17, v26
    SPLIT 4s, v18, v19, v27
    SPLIT 2d, v16, v17, v26
    SPLIT 2d, v18, v19, v27
    stp  q18, q19, [x0, #32]
    stp  q16, q17, [x0], #64
    subs x3, x3, #1
    b.ne 2b
    RESTORE
    ret
    /*[end]*/

.globl SYM(kem_invntt_neon)
.p2align 5
SYM(kem_invntt_neon):
    SAVE
    ldr  q12, [x1, #32]                     /* R/128 pair          */
    ldp  q0, q1, [x1], #48
    mov  x2, x0
    mov  x3, #8
1:  ldp  q16, q17, [x0]
    ldp  q18, q19, [x0, #32]
    ldr  q2, [x1], #16
    ldp  q3, q4, [x1], #32
    ldp  q5, q6, [x1], #32
    ldp  q7, q8, [x1], #32
    ldp  q9, q10, [x1], #32
    dup  v11.2d, v2.d[1]
    SPLIT 2d, v16, v17, v26
    SPLIT 2d, v18, v19, v27
    SPLIT 4s, v16, v17, v26
    SPLIT 4s, v18, v19, v27
    GSV  v16, v17, v7, v8, v24, v28
    GSV  v18, v19, v9, v10, v25, v29
    SPLIT 4s, v16, v17, v26
    SPLIT 4s, v18, v19, v27
    GSV  v16, v17, v3, v4, v24, v28
    GSV  v18, v19, v5, v6, v25, v29
    SPLIT 2d, v16, v17, v26
    SPLIT 2d, v18, v19, v27
    GSL  v16, v17, v2, v11, 1, v24, v28
    GSL  v18, v19, v2, v11, 2, v25, v29
    BARRETT v16, v24                        /* sums reached 8q     */
    BARRETT v18, v25
    GSL  v16, v18, v2, v11, 0, v24, v28
    GSL  v17, v19, v2, v11, 0, v25, v29
    stp  q18, q19, [x0, #32]
    stp  q16, q17, [x0], #64
    subs x3, x3, #1
    b.ne 1b

    mov  x3, #4
2:  ldr  q16, [x2, #0]
    ldr  q17, [x2, #64]
    ldr  q18, [x2, #128]
    ldr  q19, [x2, #192]
    ldr  q20, [x2, #256]
    ldr  q21, [x2, #320]
    ldr  q22, [x2, #384]
    ldr  q23, [x2, #448]
    GSL  v16, v17, v0, v1, 4, v24, v28
    GSL  v18, v19, v0, v1, 5, v25, v29
    GSL  v20, v21, v0, v1, 6, v26, v30
    GSL  v22, v23, v0, v1, 7, v27, v31
    GSL  v16, v18, v0, v1, 2, v24, v28
    GSL  v17, v19, v0, v1, 2, v25, v29
    GSL  v20, v22, v0, v1, 3, v26, v30
    GSL  v21, v23, v0, v1, 3, v27, v31
    BARRETT v16, v24
    BARRETT v20, v25
    GSL  v16, v20, v0, v1, 1, v24, v28      /* z1^-1 R/128         */
    GSL  v17, v21, v0, v1, 1, v25, v29
    GSL  v18, v22, v0, v1, 1, v26, v30
    GSL  v19, v23, v0, v1, 1, v27, v31
    .irp r, v16, v17, v18, v19              /* R/128               */
    sqrdmulh v28.8h, \r\().8h, v12.h[1]
    mul      \r\().8h, \r\().8h, v12.h[0]
    mls      \r\().8h, v28.8h, v0.h[0]
    .endr
    str  q17, [x2, #64]
    str  q18, [x2, #128]
    str  q19, [x2, #192]
    str  q20, [x2, #256]
    str  q21, [x2, #320]
    str  q22, [x2, #384]
    str  q23, [x2, #448]
    str  q16, [x2], #16
    subs x3, x3, #1
    b.ne 2b
    RESTORE
    ret

/* void kem_basemul_acc_neon(int16_t r[256], const int16_t *a,
 *     const int16_t *b, const int16_t *bz, unsigned k)              */
/*[basemul]*/
.globl SYM(kem_basemul_acc_neon)
.p2align 5
SYM(kem_basemul_acc_neon):
    mov  w9, #3329
    movk w9, #62209, lsl #16                /* {q, q^-1}           */
    dup  v0.4s, w9
    mov  x10, #16
1:  mov  x5, x1
    mov  x6, x2
    mov  x7, x3
    mov  w8, w4
    movi v16.2d, #0
    movi v17.2d, #0
    movi v18.2d, #0
    movi v19.2d, #0
2:  ld2  {v2.8h, v3.8h}, [x5]               /* a0, a1              */
    ld2  {v4.8h, v5.8h}, [x6]               /* b0, b1              */
    ld2  {v6.8h, v7.8h}, [x7]               /* b0, b1 z            */
    add  x5, x5, #512
    add  x6, x6, #512
    add  x7, x7, #512
    smlal  v16.4s, v2.4h, v6.4h             /* a0 b0 + a1 b1 z     */
    smlal2 v17.4s, v2.8h, v6.8h
    smlal  v16.4s, v3.4h, v7.4h
    smlal2 v17.4s, v3.8h, v7.8h
    smlal  v18.4s, v2.4h, v5.4h             /* a0 b1 + a1 b0       */
    smlal2 v19.4s, v2.8h, v5.8h
    smlal  v18.4s, v3.4h, v4.4h
    smlal2 v19.4s, v3.8h, v4.8h
    subs w8, w8, #1
    b.ne 2b
    uzp1 v20.8h, v16.8h, v17.8h             /* low halves          */
    uzp1 v21.8h, v18.8h, v19.8h
    mul  v20.8h, v20.8h, v0.h[1]
    mul  v21.8h, v21.8h, v0.h[1]
    smlsl  v16.4s, v20.4h, v0.h[0]
    smlsl2 v17.4s, v20.8h, v0.h[0]
    smlsl  v18.4s, v21.4h, v0.h[0]
    smlsl2 v19.4s, v21.8h, v0.h[0]
    uzp2 v22.8h, v16.8h, v17.8h             /* high halves         */
    uzp2 v23.8h, v18.8h, v19.8h
    st2  {v22.8h, v23.8h}, [x0], #32
    add  x1, x1, #32
    add  x2, x2, #32
    add  x3, x3, #32
    subs x10, x10, #1
    b.ne 1b
    ret
/*[end]*/

/* void kem_mulcache_neon(int16_t bz[256], const int16_t b[256],
 *                        const int16_t *tab)                        */
.globl SYM(kem_mulcache_neon)
.p2align 5
SYM(kem_mulcache_neon):
    mov  w9, #3329
    dup  v0.8h, w9
    mov  x3, #16
1:  ld2  {v2.8h, v3.8h}, [x1], #32
    ldp  q4, q5, [x2], #32
    sqrdmulh v6.8h, v3.8h, v5.8h
    mul  v3.8h, v3.8h, v4.8h
    mls  v3.8h, v6.8h, v0.8h
    st2  {v2.8h, v3.8h}, [x0], #32
    subs x3, x3, #1
    b.ne 1b
    ret
END_FILE
