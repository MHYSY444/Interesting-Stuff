/* profile.c - time spent in each back-end slot, by wrapping the table (x86) */
#include <stdio.h>
#include <string.h>
#include <x86intrin.h>
#include "../src/pq.h"
/*[wrap]*/
enum { KECCAK, NTT, INTT, MULT, REJ, SLOTS };
static uint64_t spent[SLOTS];
static const pq_backend *real;

#define TIMED(slot, call)                 \
  do {                                    \
    uint64_t t_ = __rdtsc();              \
    call;                                 \
    spent[slot] += __rdtsc() - t_;        \
  } while (0)

static void w_keccak(uint64_t s[25]) { TIMED(KECCAK, real->keccak(s)); }
static void w_ntt(int16_t a[256]) { TIMED(NTT, real->kem_ntt(a)); }
/*[end]*/
static int nest;
static void w_kx4(uint64_t s[100]) { uint64_t t = __rdtsc(), k = spent[KECCAK]; nest++; real->keccak_x4(s); nest--; spent[KECCAK] = k + __rdtsc() - t; }
static void w_intt(int16_t a[256]) { TIMED(INTT, real->kem_invntt(a)); }
static void w_bm(int16_t *r, const int16_t *a, const int16_t *b, const int16_t *z, unsigned k) { TIMED(MULT, real->kem_basemul_acc(r, a, b, z, k)); }
static void w_mc(int16_t *r, const int16_t *a) { TIMED(MULT, real->kem_mulcache(r, a)); }
static unsigned w_r(int16_t *r, unsigned w, const uint8_t *b, size_t l) { unsigned n; TIMED(REJ, n = real->kem_rej(r, w, b, l)); return n; }
static void w_dn(int32_t a[256]) { TIMED(NTT, real->dsa_ntt(a)); }
static void w_di(int32_t a[256]) { TIMED(INTT, real->dsa_invntt(a)); }
static void w_dp(int32_t *r, const int32_t *a, const int32_t *b, unsigned l) { TIMED(MULT, real->dsa_pointwise_acc(r, a, b, l)); }
static unsigned w_dr(int32_t *r, unsigned w, const uint8_t *b, size_t l) { unsigned n; TIMED(REJ, n = real->dsa_rej(r, w, b, l)); return n; }
static const pq_backend wrap = {"wrapped", w_keccak, w_kx4, w_ntt, w_intt, w_bm, w_mc, w_r, w_dn, w_di, w_dp, w_dr};

static uint8_t pk[4000], sk[5000], ct[5000], ss[32], z[64], mu[64], rnd[32];
#define P(l, n, code) do { for (int i = 0; i < (n); i++) { memcpy(mu, &i, 4); code; } memset(spent, 0, sizeof spent); uint64_t t = __rdtsc(); \
  for (int i = 0; i < (n); i++) { memcpy(mu, &i, 4); code; } double tot = (double)(__rdtsc() - t); double sum = 0; \
  printf("%s|%s|%.0f", real->name, l, tot / (n)); for (int k = 0; k < SLOTS; k++) { printf("|%.1f", 100 * (double)spent[k] / tot); sum += (double)spent[k]; } printf("|%.1f\n", 100 * (1 - sum / tot)); } while (0)
int main(void) {
  const pq_backend *b[3] = {&pq_backend_c, &pq_backend_avx2, &pq_backend_avx512};
  puts("backend|op|cycles|keccak|ntt|intt|mult|rej|rest");
  pq_be = &wrap;
  for (int i = 0; i < 3; i++) {
    real = b[i];
    P("ML-KEM-1024 keygen", 2000, mlkem_keypair_derand(&mlkem1024, pk, sk, z, z + 32));
    P("ML-KEM-1024 encaps", 2000, mlkem_encaps_derand(&mlkem1024, ct, ss, pk, z));
    P("ML-KEM-1024 decaps", 2000, mlkem_decaps(&mlkem1024, ss, sk, ct));
    P("ML-DSA-87 keygen", 1000, mldsa_keypair_derand(&mldsa87, pk, sk, z));
    P("ML-DSA-87 sign", 1000, mldsa_sign_mu(&mldsa87, ct, mu, rnd, sk));
    P("ML-DSA-87 verify", 1000, mldsa_verify_mu(&mldsa87, ct, mu, pk));
  }
  return 0;
}
