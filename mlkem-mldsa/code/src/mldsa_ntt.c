/* mldsa_ntt.c - reference NTT for ML-DSA */
#include "mldsa_arith.h"

/*[ntt]*/
void dsa_ntt_c(int32_t a[256]) {
  unsigned i = 1;
  for (unsigned len = 128; len >= 1; len >>= 1)
    for (unsigned start = 0; start < 256; start += 2 * len) {
      int32_t z = dsa_zetas[i++];
      for (unsigned j = start; j < start + len; j++) {
        int32_t t = dsa_fqmul(z, a[j + len]);
        a[j + len] = a[j] - t;
        a[j] = a[j] + t;
      }
    }
}

void dsa_invntt_c(int32_t a[256]) {
  const int32_t f = 41978;                 /* 2^64 / 256 mod q        */
  unsigned i = 255;
  for (unsigned len = 1; len <= 128; len <<= 1)
    for (unsigned start = 0; start < 256; start += 2 * len) {
      int32_t z = dsa_zetas[i--];
      for (unsigned j = start; j < start + len; j++) {
        int32_t t = a[j];
        a[j] = t + a[j + len];
        a[j + len] = dsa_fqmul(z, a[j + len] - t);
      }
    }
  for (unsigned j = 0; j < 256; j++) a[j] = dsa_fqmul(a[j], f);
}
/*[end]*/

/*[pointwise]*/
void dsa_pointwise_acc_c(int32_t r[256], const int32_t *a, const int32_t *b,
                         unsigned l) {
  for (unsigned j = 0; j < 256; j++) {
    int64_t s = 0;
    for (unsigned i = 0; i < l; i++)
      s += (int64_t)a[256 * i + j] * b[256 * i + j];
    r[j] = dsa_montgomery(s);
  }
}
/*[end]*/

unsigned dsa_rej_c(int32_t *r, unsigned want, const uint8_t *buf,
                   size_t len) {
  unsigned n = 0;
  for (size_t i = 0; i + 3 <= len && n < want; i += 3) {
    uint32_t t = (uint32_t)buf[i] | (uint32_t)buf[i + 1] << 8 |
                 (uint32_t)(buf[i + 2] & 0x7f) << 16;
    if (t < MLDSA_Q) r[n++] = (int32_t)t;
  }
  return n;
}
