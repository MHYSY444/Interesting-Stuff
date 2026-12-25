/* bench.c - median time of every kernel and every operation */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../src/fips202.h"
#include "../src/mldsa_arith.h"
#include "../src/mlkem_arith.h"
#include "../src/pq.h"
#include "../frodo/frodo.h"

/*[clock]*/
/* x86: the time-stamp counter, fenced. Elsewhere: nanoseconds. */
#if defined(__x86_64__)
#include <x86intrin.h>
#define UNIT "TSC cycles"
static inline uint64_t now(void) {
  unsigned aux;
  uint64_t t = __rdtscp(&aux);             /* earlier work retired    */
  _mm_lfence();                            /* later work not started  */
  return t;
}
#else
#define UNIT "ns"
static inline uint64_t now(void) {
  struct timespec t;
  clock_gettime(CLOCK_MONOTONIC_RAW, &t);
  return (uint64_t)t.tv_sec * 1000000000u + (uint64_t)t.tv_nsec;
}
#endif

static int cmp(const void *a, const void *b) {
  uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
  return (x > y) - (x < y);
}
/* median over RUNS batches of `inner` calls, per call */
#define RUNS 101
#define BENCH(label, inner, code)                                  \
  do {                                                             \
    static uint64_t s[RUNS];                                       \
    for (int i_ = 0; i_ < RUNS; i_++) {                            \
      uint64_t t0_ = now();                                        \
      for (int j_ = 0; j_ < (inner); j_++) { code; }               \
      s[i_] = now() - t0_;                                         \
    }                                                              \
    qsort(s, RUNS, 8, cmp);                                        \
    printf("%s|%s|%.1f\n", pq_be->name, label,                     \
           (double)s[RUNS / 2] / (inner));                         \
  } while (0)
/*[end]*/

static void run(const pq_backend *be) {
  static int16_t a[1024] PQ_ALIGN, b[1024] PQ_ALIGN, bz[1024] PQ_ALIGN, r[256] PQ_ALIGN;
  static int32_t c[1792] PQ_ALIGN, d[1792] PQ_ALIGN, u[256] PQ_ALIGN;
  static uint64_t st[100] PQ_ALIGN;
  static uint8_t pk[4000], sk[5000], ct[5000], buf[840], ss[32], z[64];
  pq_be = be;
  for (int i = 0; i < 840; i++) buf[i] = (uint8_t)(i * 167 + (i >> 3) * 59);
  BENCH("keccak", 50, be->keccak(st));
  BENCH("keccak_x4", 50, be->keccak_x4(st));
  BENCH("kem_ntt", 50, be->kem_ntt(a));      /* zero stays zero */
  BENCH("kem_invntt", 50, be->kem_invntt(a));
  BENCH("kem_basemul_acc k=4", 50, be->kem_basemul_acc(r, a, b, bz, 4));
  BENCH("kem_rej 504 bytes", 50, be->kem_rej(r, 256, buf, 504));
  BENCH("dsa_ntt", 50, be->dsa_ntt(c));
  BENCH("dsa_invntt", 50, be->dsa_invntt(c));
  BENCH("dsa_pointwise_acc l=7", 50, be->dsa_pointwise_acc(u, c, d, 7));
  BENCH("dsa_rej 840 bytes", 50, be->dsa_rej(u, 256, buf, 840));
  {
    static uint8_t fpk[22000], fsk[44000], fct[32000], fss[64], fr[128];
    const frodo_params *fp[4] = {&frodo640, &frodo976, &frodo1344,
                                 &frodo640shake};
    const char *fn[4] = {"FrodoKEM-640-AES", "FrodoKEM-976-AES",
                         "FrodoKEM-1344-AES", "FrodoKEM-640-SHAKE"};
    char fl[64];
    memset(fr, 3, sizeof fr);
    for (int i = 0; i < 4; i++) {
      snprintf(fl, 64, "%s keygen", fn[i]);
      BENCH(fl, 1, frodo_keypair_derand(fp[i], fpk, fsk, fr));
      snprintf(fl, 64, "%s encaps", fn[i]);
      BENCH(fl, 1, frodo_encaps_derand(fp[i], fct, fss, fpk, fr));
      snprintf(fl, 64, "%s decaps", fn[i]);
      BENCH(fl, 1, frodo_decaps(fp[i], fss, fct, fsk));
    }
  }
  const mlkem_params *kp[3] = {&mlkem512, &mlkem768, &mlkem1024};
  const char *kn[3] = {"ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"};
  const mldsa_params *dp[3] = {&mldsa44, &mldsa65, &mldsa87};
  const char *dn[3] = {"ML-DSA-44", "ML-DSA-65", "ML-DSA-87"};
  char l[64];
  memset(z, 7, 64);
  for (int i = 0; i < 3; i++) {
    snprintf(l, 64, "%s keygen", kn[i]); BENCH(l, 1, mlkem_keypair_derand(kp[i], pk, sk, z, z + 32));
    snprintf(l, 64, "%s encaps", kn[i]); BENCH(l, 1, mlkem_encaps_derand(kp[i], ct, ss, pk, z));
    snprintf(l, 64, "%s decaps", kn[i]); BENCH(l, 1, mlkem_decaps(kp[i], ss, sk, ct));
  }
  for (int i = 0; i < 3; i++) {
    uint8_t mu[64] = {0}, rnd[32] = {0};
    snprintf(l, 64, "%s keygen", dn[i]); BENCH(l, 1, mldsa_keypair_derand(dp[i], pk, sk, z));
    unsigned ctr = 0;
    snprintf(l, 64, "%s sign", dn[i]); BENCH(l, 1, memcpy(mu, &ctr, 4); ctr++; mldsa_sign_mu(dp[i], ct, mu, rnd, sk));
    uint64_t t = now(); for (ctr = 0; ctr < 2000; ctr++) { memcpy(mu, &ctr, 4); mldsa_sign_mu(dp[i], ct, mu, rnd, sk); }
    printf("%s|%s sign mean|%.0f\n", be->name, dn[i], (double)(now() - t) / 2000);
    snprintf(l, 64, "%s verify", dn[i]); BENCH(l, 1, mldsa_verify_mu(dp[i], ct, mu, pk));
  }
}
int main(void) {
  printf("unit|%s|0\n", UNIT);
  run(&pq_backend_c);
#if defined(__x86_64__) && !defined(PQ_NO_ASM)
  run(&pq_backend_avx2);
  if (__builtin_cpu_supports("avx512vl")) run(&pq_backend_avx512);
  void keccak_f1600_x5_x86(uint64_t *, uint64_t *);
  void keccak_x5_hybrid(uint64_t *, const uint64_t *, uint64_t *);
  void keccak_x4_avx2(uint64_t *, const uint64_t *);
  void keccak_x4_avx512(uint64_t *, const uint64_t *);
  void keccak_x8_avx512(uint64_t *, const uint64_t *);
  void keccak_f1600_bmi2(uint64_t *, const uint64_t *);
  static uint64_t v[200] PQ_ALIGN, s4[25];
  pq_be = &pq_backend_avx2;
  BENCH("kernel scalar x1", 50, keccak_f1600_bmi2(s4, keccak_rc));
  BENCH("kernel avx2 x4", 50, keccak_x4_avx2(v, keccak_rc));
  BENCH("kernel x4 then x1", 50, keccak_x4_avx2(v, keccak_rc); keccak_f1600_bmi2(s4, keccak_rc));
  BENCH("kernel mixed x5", 50, keccak_x5_hybrid(v, keccak_rc, s4));
  if (__builtin_cpu_supports("avx512f")) {
    BENCH("kernel avx512vl x4", 50, keccak_x4_avx512(v, keccak_rc));
    void keccak_x5_avx512_hybrid(uint64_t *, const uint64_t *, uint64_t *);
    BENCH("kernel avx512vl x4 then x1", 50, keccak_x4_avx512(v, keccak_rc); keccak_f1600_bmi2(s4, keccak_rc));
    BENCH("kernel mixed avx512vl x5", 50, keccak_x5_avx512_hybrid(v, keccak_rc, s4));
    BENCH("kernel avx512 x8", 50, keccak_x8_avx512(v, keccak_rc));
  }
#elif defined(__aarch64__) && !defined(PQ_NO_ASM)
  void keccak_f1600_arm(uint64_t *, const uint64_t *);
  void keccak_x2_neon(uint64_t *, uint64_t *, const uint64_t *);
  void keccak_x2_sha3(uint64_t *, uint64_t *, const uint64_t *);
  void keccak_x4_hybrid_neon(uint64_t *, const uint64_t *);
  void keccak_x4_hybrid_sha3(uint64_t *, const uint64_t *);
  static uint64_t v[100];
  run(&pq_backend_neon);
  BENCH("kernel scalar x1", 200, keccak_f1600_arm(v, keccak_rc));
  BENCH("kernel neon x2", 200, keccak_x2_neon(v, v + 25, keccak_rc));
  BENCH("kernel mixed neon x4", 200, keccak_x4_hybrid_neon(v, keccak_rc));
#if defined(__APPLE__) || defined(__ARM_FEATURE_SHA3)
  {
    run(&pq_backend_neon_sha3);
    BENCH("kernel sha3 x2", 200, keccak_x2_sha3(v, v + 25, keccak_rc));
    BENCH("kernel mixed sha3 x4", 200, keccak_x4_hybrid_sha3(v, keccak_rc));
  }
#endif
#endif
  return 0;
}
