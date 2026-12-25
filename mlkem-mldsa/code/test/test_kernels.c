/* test_kernels.c - every kernel against the portable one, at the bounds */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../src/fips202.h"
#include "../src/mldsa_arith.h"
#include "../src/mlkem_arith.h"
#include "../src/pq.h"
static uint64_t seed = 88172645463325252u;
static uint64_t rnd(void) { seed ^= seed << 13; seed ^= seed >> 7; return seed ^= seed << 17; }
static int bad;
#define T(what, c) do { if (!(c)) { bad++; printf("  FAIL %s / %s\n", be->name, what); } } while (0)
static int eqk(const int16_t *a, const int16_t *b, int lim) {
  for (int i = 0; i < 256; i++) if ((a[i] - b[i]) % MLKEM_Q || abs(a[i]) > lim) return 0;
  return 1; }
static int eqd(const int32_t *a, const int32_t *b, int64_t lim) {
  for (int i = 0; i < 256; i++) if (((int64_t)a[i] - b[i]) % MLDSA_Q || llabs((long long)a[i]) > lim) return 0;
  return 1; }
/* mode 0 random, 1 all +max, 2 all -max, 3 random signs of max */
static int32_t pick(int mode, int32_t max) {
  uint64_t r = rnd();
  return mode == 0 ? (int32_t)(r % (2u * (uint32_t)max + 1)) - max : mode == 1 ? max : mode == 2 ? -max : (r & 1 ? max : -max); }

static void run(const pq_backend *be) {
  static int16_t a[1024] PQ_ALIGN, b[1024] PQ_ALIGN, bz[1024] PQ_ALIGN, bz2[1024] PQ_ALIGN, x[256] PQ_ALIGN, y[256] PQ_ALIGN;
  static int32_t c[1792] PQ_ALIGN, d[1792] PQ_ALIGN, u[256] PQ_ALIGN, v[256] PQ_ALIGN;
  const pq_backend *rf = &pq_backend_c;
  for (int it = 0; it < 4000; it++) {
    int mode = it & 3;
    for (int i = 0; i < 256; i++) x[i] = y[i] = (int16_t)pick(mode, MLKEM_Q);
    be->kem_ntt(x); rf->kem_ntt(y); T("kem_ntt", eqk(x, y, MLKEM_Q - 1));
    for (int i = 0; i < 256; i++) x[i] = y[i] = (int16_t)pick(mode, MLKEM_Q - 1);
    be->kem_invntt(x); rf->kem_invntt(y); T("kem_invntt", eqk(x, y, MLKEM_Q - 1));
    unsigned k = 1 + (unsigned)it % 4;
    for (int i = 0; i < 1024; i++) a[i] = (int16_t)pick(mode, MLKEM_Q), b[i] = (int16_t)pick(mode, MLKEM_Q);
    for (unsigned i = 0; i < k; i++) { be->kem_mulcache(bz + 256 * i, b + 256 * i); rf->kem_mulcache(bz2 + 256 * i, b + 256 * i);
      T("kem_mulcache", eqk(bz + 256 * i, bz2 + 256 * i, MLKEM_Q)); }
    be->kem_basemul_acc(x, a, b, bz, k); rf->kem_basemul_acc(y, a, b, bz2, k); T("kem_basemul", eqk(x, y, MLKEM_Q - 1));
    for (int i = 0; i < 256; i++) u[i] = v[i] = pick(mode, MLDSA_Q - 1);
    be->dsa_ntt(u); rf->dsa_ntt(v); T("dsa_ntt", eqd(u, v, 9LL * MLDSA_Q));
    for (int i = 0; i < 256; i++) u[i] = v[i] = pick(mode, MLDSA_Q - 1);
    be->dsa_invntt(u); rf->dsa_invntt(v); T("dsa_invntt", eqd(u, v, MLDSA_Q - 1));
    unsigned l = 1 + (unsigned)it % 7;
    for (int i = 0; i < 1792; i++) c[i] = pick(mode, MLDSA_Q - 1), d[i] = pick(mode, 9 * MLDSA_Q);
    be->dsa_pointwise_acc(u, c, d, l); rf->dsa_pointwise_acc(v, c, d, l); T("dsa_pointwise", eqd(u, v, MLDSA_Q - 1));
    static uint8_t buf[840]; static int16_t r1[256], r2[256]; static int32_t s1[256], s2[256];
    for (int i = 0; i < 840; i++) buf[i] = mode == 1 ? 0xff : mode == 2 ? 0 : (uint8_t)rnd();
    unsigned want = it < 2000 ? 256 : (unsigned)(rnd() % 257); size_t len = it < 1000 ? 504 : 3 * (rnd() % 169);
    unsigned n1 = be->kem_rej(r1, want, buf, len), n2 = rf->kem_rej(r2, want, buf, len);
    T("kem_rej", n1 == n2 && !memcmp(r1, r2, 2 * n1));
    n1 = be->dsa_rej(s1, want, buf, len); n2 = rf->dsa_rej(s2, want, buf, len);
    T("dsa_rej", n1 == n2 && !memcmp(s1, s2, 4 * n1));
    uint64_t p[100], q[100];
    for (int i = 0; i < 100; i++) p[i] = q[i] = rnd();
    be->keccak(p); keccak_f1600_c(q); T("keccak", !memcmp(p, q, sizeof p));
    be->keccak_x4(p); for (int i = 0; i < 4; i++) keccak_f1600_c(q + 25 * i);
    T("keccak_x4", !memcmp(p, q, sizeof p));
  }
  printf("%-26s kernels checked\n", be->name);
}
int main(void) {
  run(&pq_backend_c);
#if defined(__x86_64__)
  run(&pq_backend_avx2);
  if (__builtin_cpu_supports("avx512vl")) run(&pq_backend_avx512);
  void keccak_f1600_x5_x86(uint64_t *, uint64_t *);
  void keccak_x8_avx512(uint64_t *, const uint64_t *);
  uint64_t p[125], q[125], z[200] PQ_ALIGN;
  for (int i = 0; i < 125; i++) p[i] = q[i] = rnd();
  keccak_f1600_x5_x86(p, p + 100); for (int i = 0; i < 5; i++) keccak_f1600_c(q + 25 * i);
  if (memcmp(p, q, sizeof p)) bad++, puts("  FAIL x5");
  if (__builtin_cpu_supports("avx512vl")) {      /* q holds permuted states: compare via SoA */
    void keccak_x5_avx512_hybrid(uint64_t *, const uint64_t *, uint64_t *);
    for (int i = 0; i < 100; i++) z[i] = q[i / 4 + 25 * (i % 4)];
    memcpy(p + 100, q + 100, 200);
    keccak_x5_avx512_hybrid(z, keccak_rc, p + 100); for (int i = 0; i < 5; i++) keccak_f1600_c(q + 25 * i);
    for (int i = 0; i < 100; i++) bad += z[i] != q[i / 4 + 25 * (i % 4)];
    bad += memcmp(p + 100, q + 100, 200) != 0; }
  if (__builtin_cpu_supports("avx512f")) { for (int i = 0; i < 200; i++) z[i] = q[i / 8 + 25 * (i % 8 % 5)];
    keccak_x8_avx512(z, keccak_rc); for (int i = 0; i < 5; i++) keccak_f1600_c(q + 25 * i);
    for (int i = 0; i < 200; i++) bad += z[i] != q[i / 8 + 25 * (i % 8 % 5)]; }
#else
  run(&pq_backend_neon);
  run(&pq_backend_neon_sha3);
  void keccak_x2_neon(uint64_t *, uint64_t *, const uint64_t *);
  void keccak_x4_hybrid_sha3(uint64_t *, const uint64_t *);
  uint64_t p[100], q[100];
  for (int i = 0; i < 100; i++) p[i] = q[i] = rnd();
  keccak_x2_neon(p, p + 25, keccak_rc); keccak_x2_neon(p + 50, p + 75, keccak_rc);
  keccak_x4_hybrid_sha3(p, keccak_rc);
  for (int j = 0; j < 2; j++) for (int i = 0; i < 4; i++) keccak_f1600_c(q + 25 * i);
  if (memcmp(p, q, sizeof p)) bad++, puts("  FAIL x2 / x4 sha3");
#endif
  printf("%d failures\n", bad);
  return bad != 0;
}
