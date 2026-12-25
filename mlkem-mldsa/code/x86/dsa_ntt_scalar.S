/* dsa_ntt_scalar.S - ML-DSA NTT in general registers, x86-64
 * void dsa_ntt_scalar_x86(int32_t a[256], const int64_t c[256])
 * c[i] = -zeta_i 2^64 q^-1 mod 2^64, the Plantard constants          */
#include "../src/asm.h"
.intel_syntax noprefix
.text
/*[plantard]*/
/* b <- b * zeta mod q, |b| <= q/2, for b sign-extended to 64 bits */
.macro PMUL b, c
    imul \b, \c                     /* b zeta / q mod 2^64         */
    sar  \b, 32
    add  \b, 256                    /* 2^alpha                     */
    imul \b, \b, 8380417
    sar  \b, 32
.endm
.macro CT a, b, c, t
    PMUL \b, \c
    mov  \t, \a
    sub  \t, \b
    add  \a, \b
    mov  \b, \t
.endm
/*[end]*/
/*[radix4]*/
/* two layers at once: four coefficients, stride r9 bytes */
.globl SYM(dsa_ntt_scalar_x86)
.p2align 5
SYM(dsa_ntt_scalar_x86):
    push rbx
    push rbp
    push r12
    push r13
    push r14
    push r15
    lea  r8, [rsi + 8]              /* &c[m], m = 1, 4, 16, 64     */
    lea  r10, [rsi + 16]            /* &c[2m]                      */
    mov  r9d, 256                   /* 64 coefficients             */
1:  mov  r11, rdi
    lea  r15, [rdi + 1024]
2:  lea  r12, [r11 + r9]            /* one block                   */
3:  lea  rcx, [r11 + 2*r9]
    movsxd rax, dword ptr [r11]
    movsxd rbx, dword ptr [r11 + r9]
    movsxd rbp, dword ptr [rcx]
    movsxd rdx, dword ptr [rcx + r9]
    CT   rax, rbp, [r8], r13
    CT   rbx, rdx, [r8], r14
    CT   rax, rbx, [r10], r13
    CT   rbp, rdx, [r10 + 8], r14
    mov  [r11], eax
    mov  [r11 + r9], ebx
    mov  [rcx], ebp
    mov  [rcx + r9], edx
    add  r11, 4
    cmp  r11, r12
    jne  3b
    lea  r11, [r12 + 2*r9]
    add  r11, r9                    /* next block                  */
    add  r8, 8
    add  r10, 16
    cmp  r11, r15
    jne  2b
    mov  r8, r10                    /* m <- 4m                     */
    sub  r10, rsi
    lea  r10, [r8 + r10]            /* &c[2m]                      */
    shr  r9d, 2
    cmp  r9d, 1
    jne  1b
    pop  r15
    pop  r14
    pop  r13
    pop  r12
    pop  rbp
    pop  rbx
    ret
/*[end]*/
END_FILE
