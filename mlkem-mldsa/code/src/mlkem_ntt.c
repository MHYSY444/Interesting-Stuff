/* mlkem_ntt.c - reference NTT for ML-KEM */
#include "mlkem_arith.h"

/*[ntt]*/
void kem_ntt_c(int16_t a[256]) {
  unsigned i = 1;
  for (unsigned len = 128; len >= 2; len >>= 1)
    for (unsigned start = 0; start < 256; start += 2 * len) {
      int16_t z = kem_zetas[i++];
      for (unsigned j = start; j < start + len; j++) {
        int16_t t = kem_fqmul(z, a[j + len]);
        a[j + len] = (int16_t)(a[j] - t);
        a[j] = (int16_t)(a[j] + t);
      }
    }
  for (unsigned j = 0; j < 256; j++) a[j] = kem_barrett(a[j]);
}
/*[end]*/

/*[invntt]*/
void kem_invntt_c(int16_t a[256]) {
  const int16_t f = 1441;                  /* 2^32 / 128 mod q        */
  unsigned i = 127;
  for (unsigned len = 2; len <= 128; len <<= 1)
    for (unsigned start = 0; start < 256; start += 2 * len) {
      int16_t z = kem_zetas[i--];
      for (unsigned j = start; j < start + len; j++) {
        int16_t t = a[j];
        a[j] = kem_barrett((int16_t)(t + a[j + len]));
        a[j + len] = kem_fqmul(z, (int16_t)(a[j + len] - t));
      }
    }
  for (unsigned j = 0; j < 256; j++) a[j] = kem_fqmul(a[j], f);
}
/*[end]*/

/*[basemul]*/
/* bz = b with every odd coefficient multiplied by its zeta */
void kem_mulcache_c(int16_t bz[256], const int16_t b[256]) {
  for (unsigned i = 0; i < 64; i++) {
    int16_t z = kem_zetas[64 + i];
    bz[4 * i + 0] = b[4 * i + 0];
    bz[4 * i + 1] = kem_fqmul(b[4 * i + 1], z);
    bz[4 * i + 2] = b[4 * i + 2];
    bz[4 * i + 3] = (int16_t)-kem_fqmul(b[4 * i + 3], z);
  }
}

/* r = sum over i < k of a_i * b_i / R; one reduction per output */
void kem_basemul_acc_c(int16_t r[256], const int16_t *a, const int16_t *b,
                       const int16_t *bz, unsigned k) {
  for (unsigned j = 0; j < 256; j += 2) {
    int32_t s0 = 0, s1 = 0;
    for (unsigned i = 0; i < k; i++) {
      const int16_t *x = a + 256 * i + j;
      const int16_t *y = b + 256 * i + j, *yz = bz + 256 * i + j;
      s0 += (int32_t)x[0] * yz[0] + (int32_t)x[1] * yz[1];
      s1 += (int32_t)x[0] * y[1] + (int32_t)x[1] * y[0];
    }
    r[j] = kem_montgomery(s0);
    r[j + 1] = kem_montgomery(s1);
  }
}
/*[end]*/

/*[rej]*/
unsigned kem_rej_c(int16_t *r, unsigned want, const uint8_t *buf,
                   size_t len) {
  unsigned n = 0;
  for (size_t i = 0; i + 3 <= len && n < want; i += 3) {
    uint16_t d1 = (uint16_t)((buf[i] | buf[i + 1] << 8) & 0xfff);
    uint16_t d2 = (uint16_t)(buf[i + 1] >> 4 | buf[i + 2] << 4);
    if (d1 < MLKEM_Q) r[n++] = (int16_t)d1;
    if (d2 < MLKEM_Q && n < want) r[n++] = (int16_t)d2;
  }
  return n;
}
/*[end]*/
