/* test_acvp.c - replay NIST ACVP vectors: test_acvp <file> [backend] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../src/pq.h"

static uint8_t f[6][20000];
static size_t hex(uint8_t *o, const char *s) {
  size_t n = 0;
  unsigned v;
  while (s[0] && s[1] && sscanf(s, "%2x", &v) == 1) o[n++] = (uint8_t)v, s += 2;
  return n;
}
static size_t fasthex(uint8_t *o, const char *s) {
  static signed char t[256]; static int init;
  if (!init) { memset(t, -1, 256); init = 1;
    for (int i = 0; i < 16; i++) { t[(int)"0123456789abcdef"[i]] = (signed char)i; t[(int)"0123456789ABCDEF"[i]] = (signed char)i; } }
  size_t n = 0;
  while (t[(unsigned char)s[0]] >= 0 && t[(unsigned char)s[1]] >= 0) { o[n++] = (uint8_t)(t[(unsigned char)s[0]] << 4 | t[(unsigned char)s[1]]); s += 2; }
  return n;
}
#define CHECK(c) do { if (!(c)) { bad++; printf("FAIL line %d (%s %d)\n", line, op, ps); } } while (0)

int main(int argc, char **argv) {
  static char buf[200000];
  uint8_t a[5000], b[5000], ss[64];
  int line = 0, bad = 0;
  (void)hex;
  pq_select_best();
  if (argc > 2 && !strcmp(argv[2], "c")) pq_be = &pq_backend_c;
#if defined(__x86_64__) && !defined(PQ_NO_ASM)
  if (argc > 2 && !strcmp(argv[2], "avx2")) pq_be = &pq_backend_avx2;
#elif defined(__aarch64__) && !defined(PQ_NO_ASM)
  if (argc > 2 && !strcmp(argv[2], "neon")) pq_be = &pq_backend_neon;
  if (argc > 2 && !strcmp(argv[2], "sha3")) pq_be = &pq_backend_neon_sha3;
#endif
  FILE *fp = fopen(argv[1], "r");
  if (!fp) return 2;
  while (fgets(buf, sizeof buf, fp)) {
    char *op = strtok(buf, " "), *t = strtok(NULL, " ");
    int ps = atoi(t), n = 0;
    size_t len[6];
    char *last = NULL;
    line++;
    while ((t = strtok(NULL, " \n"))) len[n] = fasthex(f[n], t), last = t, n++;
    const mlkem_params *kp = ps == 512 ? &mlkem512 : ps == 768 ? &mlkem768 : &mlkem1024;
    const mldsa_params *dp = ps == 44 ? &mldsa44 : ps == 65 ? &mldsa65 : &mldsa87;
    if (!strcmp(op, "kg")) {
      mlkem_keypair_derand(kp, a, b, f[0], f[1]);
      CHECK(!memcmp(a, f[2], kp->ek_len) && !memcmp(b, f[3], kp->dk_len));
    } else if (!strcmp(op, "en")) {
      CHECK(!mlkem_encaps_derand(kp, a, ss, f[0], f[1]));
      CHECK(!memcmp(a, f[2], kp->ct_len) && !memcmp(ss, f[3], 32));
    } else if (!strcmp(op, "de")) {
      CHECK(!mlkem_decaps(kp, ss, f[0], f[1]) && !memcmp(ss, f[2], 32));
    } else if (!strcmp(op, "ec")) {
      memset(ss, 0, 32);
      int ok = len[0] == kp->ek_len && !mlkem_encaps_derand(kp, a, ss + 32, f[0], ss);
      CHECK(ok == atoi(last));
    } else if (!strcmp(op, "dc")) {
      memset(a, 0, sizeof a);
      int ok = len[0] == kp->dk_len && !mlkem_decaps(kp, ss, f[0], a);
      CHECK(ok == atoi(last));
    } else if (!strcmp(op, "sk")) {
      mldsa_keypair_derand(dp, a, b, f[0]);
      CHECK(!memcmp(a, f[1], dp->pk_len) && !memcmp(b, f[2], dp->sk_len));
    } else if (!strcmp(op, "si")) {
      mldsa_sign_mu(dp, a, f[1], f[2], f[0]);
      CHECK(!memcmp(a, f[3], dp->sig_len));
    } else if (!strcmp(op, "sv")) {
      int ok = len[2] == dp->sig_len && !mldsa_verify_mu(dp, f[2], f[1], f[0]);
      CHECK(ok == atoi(last));
    }
  }
  printf("%s: %d vectors, %d failures\n", pq_be->name, line, bad);
  return bad != 0;
}
