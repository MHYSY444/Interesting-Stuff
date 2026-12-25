/* ct.h - constant-time helpers */
#ifndef CT_H
#define CT_H
#include <stddef.h>
#include <stdint.h>
/*[barrier]*/
/* Hide a value's origin from the optimiser. */
static inline uint32_t ct_barrier(uint32_t x) {
  __asm__("" : "+r"(x));
  return x;
}

/* 0xffffffff if x != 0, otherwise 0 */
static inline uint32_t ct_mask_nonzero(uint32_t x) {
  x = ct_barrier(x);
  return (uint32_t)-(int32_t)((x | (0u - x)) >> 31);
}

/* nonzero iff a and b differ; the time depends on len alone */
static inline uint32_t ct_differ(const uint8_t *a, const uint8_t *b,
                                 size_t len) {
  uint32_t acc = 0;
  for (size_t i = 0; i < len; i++) acc |= (uint32_t)(a[i] ^ b[i]);
  return ct_barrier(acc);
}

/* r = mask ? x : r, for mask = 0 or 0xffffffff */
static inline void ct_cmov(uint8_t *r, const uint8_t *x, size_t len,
                           uint32_t mask) {
  mask = ct_barrier(mask);
  for (size_t i = 0; i < len; i++) r[i] ^= (uint8_t)(mask & (r[i] ^ x[i]));
}
/*[end]*/
#endif
