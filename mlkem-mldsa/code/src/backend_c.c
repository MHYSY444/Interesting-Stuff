/* backend_c.c - the portable back end, and dispatch */
#include "fips202.h"
#include "mldsa_arith.h"
#include "mlkem_arith.h"
#include "pq.h"

const pq_backend pq_backend_c = {
    "portable C",   keccak_f1600_c, keccak_f1600_x4_c,
    kem_ntt_c,      kem_invntt_c,   kem_basemul_acc_c, kem_mulcache_c,
    kem_rej_c,      dsa_ntt_c,      dsa_invntt_c,      dsa_pointwise_acc_c,
    dsa_rej_c};

const pq_backend *pq_be = &pq_backend_c;

/*[dispatch]*/
void pq_select_best(void) {
  pq_be = &pq_backend_c;
#if defined(PQ_NO_ASM)
  /* portable code only */
#elif defined(__x86_64__)
  __builtin_cpu_init();                    /* also checks XGETBV      */
  if (__builtin_cpu_supports("avx2") && __builtin_cpu_supports("bmi2")) {
    pq_be = &pq_backend_avx2;
    if (__builtin_cpu_supports("avx512vl")) pq_be = &pq_backend_avx512;
  }
#elif defined(__aarch64__) && defined(__APPLE__)
  pq_be = &pq_backend_neon_sha3;           /* every Apple M-series    */
#elif defined(__aarch64__)
  pq_be = &pq_backend_neon;                /* Neon is baseline Armv8  */
#endif
}
/*[end]*/
