/* dsa_ntt.S - ML-DSA NTT, inverse and pointwise product, Neon
 * void dsa_ntt_neon(int32_t a[256], const int32_t *tab)      */
#include "../src/asm.h"
.text
/*[ct]*/
/* q in v0.s[0]; z and z' = round(z 2^31 / q) in lane \i of \z, \zp */
.macro CTL a, b, z, zp, i, t0, t1
    mul      \t0\().4s, \b\().4s, \z\().s[\i]
    sqrdmulh \t1\().4s, \b\().4s, \zp\().s[\i]
    mls      \t0\().4s, \t1\().4s, v0.s[0]
    sub      \b\().4s, \a\().4s, \t0\().4s
    add      \a\().4s, \a\().4s, \t0\().4s
.endm
/*[end]*/
.macro CTV a, b, z, zp, t0, t1
    mul      \t0\().4s, \b\().4s, \z\().4s
    sqrdmulh \t1\().4s, \b\().4s, \zp\().4s
    mls      \t0\().4s, \t1\().4s, v0.s[0]
    sub      \b\().4s, \a\().4s, \t0\().4s
    add      \a\().4s, \a\().4s, \t0\().4s
.endm
.macro GSL a, b, z, zp, i, t0, t1
    sub      \t0\().4s, \a\().4s, \b\().4s
    add      \a\().4s, \a\().4s, \b\().4s
    mul      \b\().4s, \t0\().4s, \z\().s[\i]
    sqrdmulh \t1\().4s, \t0\().4s, \zp\().s[\i]
    mls      \b\().4s, \t1\().4s, v0.s[0]
.endm
.macro GSV a, b, z, zp, t0, t1
    sub      \t0\().4s, \a\().4s, \b\().4s
    add      \a\().4s, \a\().4s, \b\().4s
    mul      \b\().4s, \t0\().4s, \z\().4s
    sqrdmulh \t1\().4s, \t0\().4s, \zp\().4s
    mls      \b\().4s, \t1\().4s, v0.s[0]
.endm
.macro SPLIT w, a, b, t
    trn2 \t\().\w, \a\().\w, \b\().\w
    trn1 \a\().\w, \a\().\w, \b\().\w
    mov  \b\().16b, \t\().16b
.endm
.macro CT3 z0, z1, p0, p1             /* three layers on v16-v23 */
    CTL  v16, v20, \z0, \p0, 1, v24, v28
    CTL  v17, v21, \z0, \p0, 1, v25, v29
    CTL  v18, v22, \z0, \p0, 1, v26, v30
    CTL  v19, v23, \z0, \p0, 1, v27, v31
    CTL  v16, v18, \z0, \p0, 2, v24, v28
    CTL  v17, v19, \z0, \p0, 2, v25, v29
    CTL  v20, v22, \z0, \p0, 3, v26, v30
    CTL  v21, v23, \z0, \p0, 3, v27, v31
    CTL  v16, v17, \z1, \p1, 0, v24, v28
    CTL  v18, v19, \z1, \p1, 1, v25, v29
    CTL  v20, v21, \z1, \p1, 2, v26, v30
    CTL  v22, v23, \z1, \p1, 3, v27, v31
.endm
.macro GS3 z0, z1, p0, p1
    GSL  v16, v17, \z1, \p1, 0, v24, v28
    GSL  v18, v19, \z1, \p1, 1, v25, v29
    GSL  v20, v21, \z1, \p1, 2, v26, v30
    GSL  v22, v23, \z1, \p1, 3, v27, v31
    GSL  v16, v18, \z0, \p0, 2, v24, v28
    GSL  v17, v19, \z0, \p0, 2, v25, v29
    GSL  v20, v22, \z0, \p0, 3, v26, v30
    GSL  v21, v23, \z0, \p0, 3, v27, v31
    GSL  v16, v20, \z0, \p0, 1, v24, v28
    GSL  v17, v21, \z0, \p0, 1, v25, v29
    GSL  v18, v22, \z0, \p0, 1, v26, v30
    GSL  v19, v23, \z0, \p0, 1, v27, v31
.endm
.macro LOAD8 p, s
    ldr  q16, [\p, #0]
    ldr  q17, [\p, #\s]
    ldr  q18, [\p, #2*\s]
    ldr  q19, [\p, #3*\s]
    ldr  q20, [\p, #4*\s]
    ldr  q21, [\p, #5*\s]
    ldr  q22, [\p, #6*\s]
    ldr  q23, [\p, #7*\s]
.endm
.macro STORE8 p, s
    str  q17, [\p, #\s]
    str  q18, [\p, #2*\s]
    str  q19, [\p, #3*\s]
    str  q20, [\p, #4*\s]
    str  q21, [\p, #5*\s]
    str  q22, [\p, #6*\s]
    str  q23, [\p, #7*\s]
.endm

/*[pair]*/
.macro PAIR2 a, b, t0, t1             /* layer 7: two constants     */
    ldp  q4, q5, [x1], #32
    SPLIT 2d, \a, \b, \t0
    CTV  \a, \b, v4, v5, \t0, \t1
.endm
.macro PAIR1 a, b, t0, t1             /* layer 8: four constants    */
    ldp  q4, q5, [x1], #32
    SPLIT 4s, \a, \b, \t0
    CTV  \a, \b, v4, v5, \t0, \t1
    SPLIT 4s, \a, \b, \t0             /* back to standard order     */
    SPLIT 2d, \a, \b, \t0
.endm
/*[end]*/
.macro IPAIR1 a, b, t0, t1
    ldp  q8, q9, [x5], #32
    SPLIT 2d, \a, \b, \t0
    SPLIT 4s, \a, \b, \t0
    GSV  \a, \b, v8, v9, \t0, \t1
    SPLIT 4s, \a, \b, \t0
.endm
.macro IPAIR2 a, b, t0, t1
    ldp  q8, q9, [x1], #32
    GSV  \a, \b, v8, v9, \t0, \t1
    SPLIT 2d, \a, \b, \t0
.endm

.globl SYM(dsa_ntt_neon)
.p2align 5
SYM(dsa_ntt_neon):
    ldp  q0, q1, [x1]
    ldp  q2, q3, [x1, #32]
    add  x1, x1, #80
    mov  x2, x0
    mov  x3, #8
1:  LOAD8 x2, 128
    CT3  v0, v1, v2, v3
    STORE8 x2, 128
    str  q16, [x2], #16
    subs x3, x3, #1
    b.ne 1b

    mov  x3, #8
2:  LOAD8 x0, 16
    ldp  q4, q5, [x1], #32
    ldp  q6, q7, [x1], #32
    CT3  v4, v5, v6, v7                     /* layers 4, 5, 6      */
    .irp p, "v16,v17,v24,v28", "v18,v19,v25,v29", "v20,v21,v26,v30", "v22,v23,v27,v31"
    PAIR2 \p
    .endr
    .irp p, "v16,v17,v24,v28", "v18,v19,v25,v29", "v20,v21,v26,v30", "v22,v23,v27,v31"
    PAIR1 \p
    .endr
    STORE8 x0, 16
    str  q16, [x0], #128
    subs x3, x3, #1
    b.ne 2b
    ret

.globl SYM(dsa_invntt_neon)
.p2align 5
SYM(dsa_invntt_neon):
    stp  d8, d9, [sp, #-16]!
    ldp  q0, q1, [x1]
    ldp  q2, q3, [x1, #32]
    add  x4, x1, #64
    add  x1, x1, #80
    mov  x2, x0
    mov  x3, #8
1:  LOAD8 x0, 16
    ldp  q4, q5, [x1], #32
    ldp  q6, q7, [x1], #32
    add  x5, x1, #128
    .irp p, "v16,v17,v24,v28", "v18,v19,v25,v29", "v20,v21,v26,v30", "v22,v23,v27,v31"
    IPAIR1 \p
    .endr
    .irp p, "v16,v17,v24,v28", "v18,v19,v25,v29", "v20,v21,v26,v30", "v22,v23,v27,v31"
    IPAIR2 \p
    .endr
    add  x1, x1, #128
    GS3  v4, v5, v6, v7
    STORE8 x0, 16
    str  q16, [x0], #128
    subs x3, x3, #1
    b.ne 1b

    ldr  q4, [x4]                           /* R/256 pair          */
    mov  x3, #8
2:  LOAD8 x2, 128
    GS3  v0, v1, v2, v3
    .irp r, v16, v17, v18, v19
    sqrdmulh v28.4s, \r\().4s, v4.s[1]
    mul      \r\().4s, \r\().4s, v4.s[0]
    mls      \r\().4s, v28.4s, v0.s[0]
    .endr
    STORE8 x2, 128
    str  q16, [x2], #16
    subs x3, x3, #1
    b.ne 2b
    ldp  d8, d9, [sp], #16
    ret

/* void dsa_pointwise_acc_neon(int32_t r[256], const int32_t *a,
 *                             const int32_t *b, unsigned l)         */
/*[pointwise]*/
.globl SYM(dsa_pointwise_acc_neon)
.p2align 5
SYM(dsa_pointwise_acc_neon):
    ldr  w9, =8380417
    ldr  w10, =58728449                     /* q^-1 mod 2^32       */
    dup  v0.4s, w9
    dup  v1.4s, w10
    mov  x8, #64
1:  mov  x5, x1
    mov  x6, x2
    mov  w7, w3
    movi v16.2d, #0
    movi v17.2d, #0
2:  ldr  q2, [x5]
    ldr  q3, [x6]
    add  x5, x5, #1024
    add  x6, x6, #1024
    smlal  v16.2d, v2.2s, v3.2s
    smlal2 v17.2d, v2.4s, v3.4s
    subs w7, w7, #1
    b.ne 2b
    uzp1 v4.4s, v16.4s, v17.4s
    mul  v4.4s, v4.4s, v1.4s
    smlsl  v16.2d, v4.2s, v0.2s
    smlsl2 v17.2d, v4.4s, v0.4s
    uzp2 v4.4s, v16.4s, v17.4s
    str  q4, [x0], #16
    add  x1, x1, #16
    add  x2, x2, #16
    subs x8, x8, #1
    b.ne 1b
    ret
.ltorg
/*[end]*/
END_FILE
