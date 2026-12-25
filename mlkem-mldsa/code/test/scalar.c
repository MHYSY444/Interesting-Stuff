/* scalar.c - scalar NTTs for ML-DSA compared. Build with -fno-tree-vectorize */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../src/mldsa_arith.h"
#include "../src/pq.h"
extern const uint64_t dsa_plantard[256];
/*[plantard]*/
/* a * z mod q for the constant c = -z 2^64 / q mod 2^64 */
static inline int32_t dsa_plantard_mul(int32_t a, uint64_t c) {
  int64_t t = (int64_t)((uint64_t)(int64_t)a * c) >> 32;
  return (int32_t)(((t + 256) * MLDSA_Q) >> 32);
}
/*[end]*/
static void ntt_plantard_c(int32_t a[256]) {
  unsigned i = 1;
  for (unsigned len = 128; len >= 1; len >>= 1)
    for (unsigned s = 0; s < 256; s += 2 * len) {
      uint64_t z = dsa_plantard[i++];
      for (unsigned j = s; j < s + len; j++) {
        int32_t t = dsa_plantard_mul(a[j + len], z);
        a[j + len] = a[j] - t; a[j] += t;
      }
    }
}
#if defined(__x86_64__)
#include <x86intrin.h>
void dsa_ntt_scalar_x86(int32_t *, const uint64_t *);
#define ASMNTT dsa_ntt_scalar_x86
static uint64_t now(void) { unsigned x; uint64_t t = __rdtscp(&x); _mm_lfence(); return t; }
#else
void dsa_ntt_scalar_arm(int32_t *, const uint64_t *);
#define ASMNTT dsa_ntt_scalar_arm
static uint64_t now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return (uint64_t)t.tv_sec * 1000000000u + (uint64_t)t.tv_nsec; }
#endif
static int cmp(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return (x > y) - (x < y); }
#define B(l, code) do { static uint64_t s[1001]; for (int i = 0; i < 1001; i++) { memset(a, 1, sizeof a); uint64_t t = now(); for (int j = 0; j < 20; j++) { memcpy(a, src, 1024); code; } s[i] = now() - t; } qsort(s, 1001, 8, cmp); printf("%s|%.1f\n", l, (double)s[500] / 20); } while (0)
int main(void) {
  static int32_t a[256] PQ_ALIGN, b[256] PQ_ALIGN, c[256] PQ_ALIGN, src[256];
  uint64_t s = 1; int bad = 0;
  for (int it = 0; it < 20000; it++) {
    for (int i = 0; i < 256; i++) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; src[i] = it & 1 ? (int32_t)(s % (2u * MLDSA_Q - 1)) - (MLDSA_Q - 1) : (s & 1 ? MLDSA_Q - 1 : 1 - MLDSA_Q); }
    memcpy(a, src, 1024); memcpy(b, src, 1024); memcpy(c, src, 1024);
    dsa_ntt_c(a); ntt_plantard_c(b); ASMNTT(c, dsa_plantard);
    for (int i = 0; i < 256; i++) bad += (a[i] - b[i]) % MLDSA_Q != 0 || c[i] != b[i] || abs(c[i]) > 5 * MLDSA_Q;
  }
  printf("mismatches|%d\n", bad);
  B("montgomery C", dsa_ntt_c(a)); B("plantard C", ntt_plantard_c(a)); B("plantard asm", ASMNTT(a, dsa_plantard));
  return bad != 0;
}
