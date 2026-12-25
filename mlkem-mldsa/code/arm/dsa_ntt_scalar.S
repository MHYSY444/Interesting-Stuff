/* dsa_ntt_scalar.S - ML-DSA NTT in general registers, AArch64
 * void dsa_ntt_scalar_arm(int32_t a[256], const int64_t c[256])      */
#include "../src/asm.h"
.text
/*[plantard]*/
/* x15 = q, x16 = 256 q. b <- b * zeta mod q, |b| <= q/2 */
.macro PMUL b, c
    mul  \b, \b, \c                 /* b zeta / q mod 2^64         */
    asr  \b, \b, #32
    madd \b, \b, x15, x16           /* (b + 256) q                 */
.endm
/* the last shift folds into the butterfly */
.macro CT a, b, c, t
    PMUL \b, \c
    sub  \t, \a, \b, asr #32
    add  \a, \a, \b, asr #32
    mov  \b, \t
.endm
/*[end]*/
.globl SYM(dsa_ntt_scalar_arm)
.p2align 5
SYM(dsa_ntt_scalar_arm):
    str  x19, [sp, #-16]!
    mov  x19, x1
    mov  w15, #0xe001
    movk w15, #0x7f, lsl #16
    lsl  x16, x15, #8
    add  x2, x1, #8                 /* &c[m]                       */
    add  x3, x1, #16                /* &c[2m]                      */
    mov  x4, #256                   /* stride in bytes             */
1:  mov  x5, x0
    add  x6, x0, #1024
2:  add  x7, x5, x4
    ldr  x8, [x2], #8
    ldp  x9, x10, [x3], #16
3:  add  x17, x5, x4, lsl #1
    ldrsw x11, [x5]
    ldrsw x12, [x5, x4]
    ldrsw x13, [x17]
    ldrsw x14, [x17, x4]
    CT   x11, x13, x8, x1
    CT   x12, x14, x8, x1
    CT   x11, x12, x9, x1
    CT   x13, x14, x10, x1
    str  w12, [x5, x4]
    str  w13, [x17]
    str  w14, [x17, x4]
    str  w11, [x5], #4
    cmp  x5, x7
    b.ne 3b
    add  x5, x7, x4, lsl #1
    add  x5, x5, x4
    cmp  x5, x6
    b.ne 2b
    mov  x2, x3                     /* m <- 4m                     */
    sub  x17, x3, x19
    add  x3, x3, x17                /* &c[2m]                      */
    lsr  x4, x4, #2
    cmp  x4, #1
    b.ne 1b
    ldr  x19, [sp], #16
    ret
END_FILE
