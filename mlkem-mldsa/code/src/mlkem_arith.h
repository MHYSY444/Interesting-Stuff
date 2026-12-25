/* mlkem_arith.h - arithmetic modulo 3329 */
#ifndef MLKEM_ARITH_H
#define MLKEM_ARITH_H
#include <stddef.h>
#include <stdint.h>
#define MLKEM_Q 3329
#define KEM_R2 1353                        /* 2^32 mod q */

/*[arith]*/
/* a * 2^-16 mod q, |result| < q, for |a| < q * 2^15 */
static inline int16_t kem_montgomery(int32_t a) {
  int16_t t = (int16_t)((uint16_t)a * 62209u);     /* a * q^-1        */
  return (int16_t)((a - (int32_t)t * MLKEM_Q) >> 16);
}

static inline int16_t kem_fqmul(int16_t a, int16_t b) {
  return kem_montgomery((int32_t)a * b);
}

/* centred residue, |result| <= (q-1)/2, for every int16_t a */
static inline int16_t kem_barrett(int16_t a) {
  int32_t t = ((int32_t)20159 * a + (1 << 25)) >> 26;
  return (int16_t)(a - t * MLKEM_Q);
}
/*[end]*/

extern const int16_t kem_zetas[128];       /* 17^brv(i) * 2^16 mod q  */
void kem_ntt_c(int16_t a[256]);
void kem_invntt_c(int16_t a[256]);
void kem_mulcache_c(int16_t bz[256], const int16_t b[256]);
void kem_basemul_acc_c(int16_t r[256], const int16_t *a, const int16_t *b,
                       const int16_t *bz, unsigned k);
unsigned kem_rej_c(int16_t *r, unsigned want, const uint8_t *buf, size_t len);
#endif
