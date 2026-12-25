/* test_frodo.c - replay the FrodoKEM known-answer tests.
 * Usage: test_frodo <dir-with-rsp-files>                               */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../frodo/frodo.h"
#include "../src/pq.h"

/*[drbg]*/
/* The CTR_DRBG that the NIST test harness uses to make its inputs. */
static uint8_t drbg_key[32], drbg_v[16];

static void drbg_step(const uint8_t *extra) {
  uint8_t t[48];
  uint32_t rk[60];
  aes_expand(rk, drbg_key, 32);
  for (int i = 0; i < 3; i++) {
    for (int j = 15; j >= 0 && ++drbg_v[j] == 0; j--) {}
    aes_ecb(t + 16 * i, drbg_v, 1, rk, 14);
  }
  if (extra)
    for (int i = 0; i < 48; i++) t[i] ^= extra[i];
  memcpy(drbg_key, t, 32);
  memcpy(drbg_v, t + 32, 16);
}

static void drbg_init(const uint8_t seed[48]) {
  memset(drbg_key, 0, 32);
  memset(drbg_v, 0, 16);
  drbg_step(seed);
}

static void drbg_bytes(uint8_t *out, size_t len) {
  uint8_t b[16];
  uint32_t rk[60];
  aes_expand(rk, drbg_key, 32);
  while (len) {
    size_t n = len < 16 ? len : 16;
    for (int j = 15; j >= 0 && ++drbg_v[j] == 0; j--) {}
    aes_ecb(b, drbg_v, 1, rk, 14);
    memcpy(out, b, n);
    out += n;
    len -= n;
  }
  drbg_step(NULL);
}
/*[end]*/

static size_t hex(uint8_t *o, const char *s) {
  size_t n = 0;
  static signed char t[256];
  if (!t['1']) {
    memset(t, -1, 256);
    for (int i = 0; i < 16; i++) {
      t[(int)"0123456789abcdef"[i]] = (signed char)i;
      t[(int)"0123456789ABCDEF"[i]] = (signed char)i;
    }
  }
  while (t[(unsigned char)s[0]] >= 0 && t[(unsigned char)s[1]] >= 0) {
    o[n++] = (uint8_t)(t[(unsigned char)s[0]] << 4 | t[(unsigned char)s[1]]);
    s += 2;
  }
  return n;
}

static uint8_t seed[48], pk[22000], sk[44000], ct[32000], ss[64];
static uint8_t Pk[22000], Sk[44000], Ct[32000], Ss[64], S2[64];
static char line[200000];

static int run(const frodo_params *p, const char *path, const char *name) {
  FILE *f = fopen(path, "r");
  int bad = 0, cases = 0;
  if (!f) {
    printf("%-24s SKIPPED (no %s)\n", name, path);
    return 0;
  }
  while (fgets(line, sizeof line, f)) {
    if (!strncmp(line, "seed = ", 7)) hex(seed, line + 7);
    else if (!strncmp(line, "pk = ", 5)) hex(Pk, line + 5);
    else if (!strncmp(line, "sk = ", 5)) hex(Sk, line + 5);
    else if (!strncmp(line, "ct = ", 5)) hex(Ct, line + 5);
    else if (!strncmp(line, "ss = ", 5)) {
      uint8_t r[128];
      hex(Ss, line + 5);
      cases++;
      drbg_init(seed);
      drbg_bytes(r, 3 * (size_t)p->len + FRODO_SEEDA);
      frodo_keypair_derand(p, pk, sk, r);
      drbg_bytes(r, (size_t)FRODO_NBAR * FRODO_NBAR * p->bits / 8 +
                        2 * (size_t)p->len);
      frodo_encaps_derand(p, ct, ss, pk, r);
      frodo_decaps(p, S2, ct, sk);
      bad += memcmp(pk, Pk, p->pk_len) != 0;
      bad += memcmp(sk, Sk, p->sk_len) != 0;
      bad += memcmp(ct, Ct, p->ct_len) != 0;
      bad += memcmp(ss, Ss, p->len) != 0;
      bad += memcmp(S2, Ss, p->len) != 0;
      ct[3] ^= 1;                                /* and the reject path */
      frodo_decaps(p, S2, ct, sk);
      bad += memcmp(S2, Ss, p->len) == 0;
    }
  }
  fclose(f);
  printf("%-24s %3d cases, %d failures\n", name, cases, bad);
  return bad;
}

/* FIPS 197 C.1 and C.3, against both AES paths.  Running only whichever
   path this processor dispatches to leaves the other one untested. */
static int aes_vectors(void) {
  static const char *want[] = {"69c4e0d86a7b0430d8cdb78070b4c55a",
                               "8ea2b7ca516745bfeafc49904b496089"};
  const unsigned bytes[] = {16, 32};
  int bad = 0;
  for (int v = 0; v < 2; v++) {
    uint8_t key[32], in[16], out[16];
    uint32_t rk[60];
    char hex[33];
    for (unsigned i = 0; i < bytes[v]; i++) key[i] = (uint8_t)i;
    for (int i = 0; i < 16; i++) in[i] = (uint8_t)(i * 0x11);
    aes_expand(rk, key, bytes[v]);
    for (int path = 0; path < 2; path++) {
      (path ? aes_ecb : aes_ecb_c)(out, in, 1, rk, bytes[v] == 16 ? 10 : 14);
      for (int i = 0; i < 16; i++) sprintf(hex + 2 * i, "%02x", out[i]);
      if (strcmp(hex, want[v])) bad++;
    }
  }
  printf("%-24s %s\n", "AES (FIPS 197, both paths)",
         bad ? "FAILED" : "0 failures");
  return bad;
}

int main(int argc, char **argv) {
  const char *d = argc > 1 ? argv[1] : ".";
  char path[512];
  int bad = aes_vectors();
  struct { const frodo_params *p; const char *file, *name; } t[] = {
      {&frodo640, "PQCkemKAT_19888.rsp", "FrodoKEM-640-AES"},
      {&frodo976, "PQCkemKAT_31296.rsp", "FrodoKEM-976-AES"},
      {&frodo1344, "PQCkemKAT_43088.rsp", "FrodoKEM-1344-AES"},
      {&frodo640shake, "PQCkemKAT_19888_shake.rsp", "FrodoKEM-640-SHAKE"},
      {&frodo976shake, "PQCkemKAT_31296_shake.rsp", "FrodoKEM-976-SHAKE"},
      {&frodo1344shake, "PQCkemKAT_43088_shake.rsp", "FrodoKEM-1344-SHAKE"}};
  pq_select_best();
  for (unsigned i = 0; i < sizeof t / sizeof *t; i++) {
    snprintf(path, sizeof path, "%s/%s", d, t[i].file);
    bad += run(t[i].p, path, t[i].name);
  }
  printf("%d failures\n", bad);
  return bad != 0;
}
