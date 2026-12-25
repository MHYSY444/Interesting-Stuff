/* mldsa_arith.h - arithmetic modulo 8380417 */
#ifndef MLDSA_ARITH_H
#define MLDSA_ARITH_H
#include <stddef.h>
#include <stdint.h>
#define MLDSA_Q 8380417

/*[arith]*/
/* a * 2^-32 mod q, |result| < q, for |a| < q * 2^31 */
static inline int32_t dsa_montgomery(int64_t a) {
  int32_t t = (int32_t)((uint32_t)a * 58728449u);  /* a * q^-1        */
  return (int32_t)((a - (int64_t)t * MLDSA_Q) >> 32);
}

static inline int32_t dsa_fqmul(int32_t a, int32_t b) {
  return dsa_montgomery((int64_t)a * b);
}

/* |result| <= 6283008, for a <= 2^31 - 2^22 - 1; q = 2^23 - 2^13 + 1 */
static inline int32_t dsa_reduce32(int32_t a) {
  int32_t t = (a + (1 << 22)) >> 23;
  return a - t * MLDSA_Q;
}

/* add q to a negative value */
static inline int32_t dsa_caddq(int32_t a) {
  return a + ((a >> 31) & MLDSA_Q);
}
/*[end]*/

extern const int32_t dsa_zetas[256];       /* 1753^brv(i) * 2^32      */
void dsa_ntt_c(int32_t a[256]);
void dsa_invntt_c(int32_t a[256]);
void dsa_pointwise_acc_c(int32_t r[256], const int32_t *a, const int32_t *b,
                         unsigned l);
unsigned dsa_rej_c(int32_t *r, unsigned want, const uint8_t *buf, size_t len);
#endif
