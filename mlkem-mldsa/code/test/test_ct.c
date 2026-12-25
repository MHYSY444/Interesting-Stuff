/* test_ct.c - secrets marked undefined, then run under valgrind */
#include <stdio.h>
#include <string.h>
#include <valgrind/memcheck.h>
#include "../src/pq.h"
int main(int argc, char **argv) {
  static uint8_t ek[2600], dk[4900], ct[4700], ss[32], s2[32];
  uint8_t d[64], mu[64] = {0}, rnd[32] = {0};
  memset(d, 42, 64);
#if defined(__x86_64__)
  pq_be = argc > 2 ? &pq_backend_c : &pq_backend_avx2;
#else
  pq_be = argc > 2 ? &pq_backend_c : &pq_backend_neon;
#endif
  if (argc > 1 && !strcmp(argv[1], "kem")) {
    /*[mark]*/
    const mlkem_params *p = &mlkem1024;
    size_t s = 384 * (size_t)p->k;
    mlkem_keypair_derand(p, ek, dk, d, d + 32);
    mlkem_encaps_derand(p, ct, ss, ek, d);
    VALGRIND_MAKE_MEM_UNDEFINED(dk, s);                  /* s-hat     */
    VALGRIND_MAKE_MEM_UNDEFINED(dk + p->dk_len - 32, 32); /* z        */
    mlkem_decaps(p, s2, dk, ct);
    ct[5] ^= 1;                            /* and the rejecting path  */
    mlkem_decaps(p, s2, dk, ct);
    VALGRIND_MAKE_MEM_DEFINED(s2, 32);
    /*[end]*/
    VALGRIND_MAKE_MEM_UNDEFINED(d, 32);
    mlkem_encaps_derand(p, ct, ss, ek, d);
  } else {
    const mldsa_params *p = &mldsa87;
    mldsa_keypair_derand(p, ek, dk, d);
    VALGRIND_MAKE_MEM_UNDEFINED(dk + 32, 32);
    VALGRIND_MAKE_MEM_UNDEFINED(dk + 128, p->sk_len - 128);
    mldsa_sign_mu(p, ct, mu, rnd, dk);
  }
  printf("%s: done\n", pq_be->name);
  return 0;
}
