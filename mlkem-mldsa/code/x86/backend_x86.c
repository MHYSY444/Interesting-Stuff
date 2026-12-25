/* backend_x86.c - wrappers and the small AVX2 kernels, in intrinsics */
#include <immintrin.h>
#include <string.h>
#include "../src/fips202.h"
#include "../src/mldsa_arith.h"
#include "../src/mlkem_arith.h"
#include "../src/pq.h"

#define AVX2 __attribute__((target("avx2,bmi2,popcnt")))

extern const int16_t kem_fwd_x86[], kem_inv_x86[], kem_cache_x86[];
extern const int32_t dsa_fwd_x86[], dsa_inv_x86[];
extern const uint8_t rej_idx[2048];
void kem_ntt_avx2(int16_t *, const int16_t *);
void kem_invntt_avx2(int16_t *, const int16_t *);
void kem_mulcache_avx2(int16_t *, const int16_t *, const int16_t *);
void kem_basemul_acc_avx2(int16_t *, const int16_t *, const int16_t *,
                          const int16_t *, unsigned);
void dsa_ntt_avx2(int32_t *, const int32_t *);
void dsa_invntt_avx2(int32_t *, const int32_t *);
void dsa_pointwise_acc_avx2(int32_t *, const int32_t *, const int32_t *,
                            unsigned);
void keccak_f1600_bmi2(uint64_t *, const uint64_t *);
void keccak_x4_avx2(uint64_t *, const uint64_t *);
void keccak_x5_hybrid(uint64_t *, const uint64_t *, uint64_t *);
void keccak_x4_avx512(uint64_t *, const uint64_t *);

static void ntt_k(int16_t a[256]) { kem_ntt_avx2(a, kem_fwd_x86); }
static void inv_k(int16_t a[256]) { kem_invntt_avx2(a, kem_inv_x86); }
static void cache_k(int16_t z[256], const int16_t b[256]) {
  kem_mulcache_avx2(z, b, kem_cache_x86);
}
static void ntt_d(int32_t a[256]) { dsa_ntt_avx2(a, dsa_fwd_x86); }
static void inv_d(int32_t a[256]) { dsa_invntt_avx2(a, dsa_inv_x86); }
static void f1600(uint64_t s[25]) { keccak_f1600_bmi2(s, keccak_rc); }

/*[transpose]*/
/* four states of 25 lanes <-> 25 vectors of four lanes */
AVX2 static inline void tr4(__m256i *a, __m256i *b, __m256i *c, __m256i *d) {
  __m256i t0 = _mm256_unpacklo_epi64(*a, *b);
  __m256i t1 = _mm256_unpackhi_epi64(*a, *b);
  __m256i t2 = _mm256_unpacklo_epi64(*c, *d);
  __m256i t3 = _mm256_unpackhi_epi64(*c, *d);
  *a = _mm256_permute2x128_si256(t0, t2, 0x20);
  *b = _mm256_permute2x128_si256(t1, t3, 0x20);
  *c = _mm256_permute2x128_si256(t0, t2, 0x31);
  *d = _mm256_permute2x128_si256(t1, t3, 0x31);
}
/*[end]*/

AVX2 static void to_soa(__m256i v[25], const uint64_t s[100]) {
  for (int i = 0; i < 24; i += 4) {
    for (int j = 0; j < 4; j++)
      v[i + j] = _mm256_loadu_si256((const __m256i *)(s + 25 * j + i));
    tr4(v + i, v + i + 1, v + i + 2, v + i + 3);
  }
  v[24] = _mm256_set_epi64x((long long)s[99], (long long)s[74],
                            (long long)s[49], (long long)s[24]);
}
AVX2 static void from_soa(uint64_t s[100], __m256i v[25]) {
  for (int i = 0; i < 24; i += 4) {
    tr4(v + i, v + i + 1, v + i + 2, v + i + 3);
    for (int j = 0; j < 4; j++)
      _mm256_storeu_si256((__m256i *)(s + 25 * j + i), v[i + j]);
  }
  for (int j = 0; j < 4; j++) s[25 * j + 24] = ((uint64_t *)(v + 24))[j];
}
AVX2 static void f1600_x4(uint64_t s[100]) {
  __m256i v[25];
  to_soa(v, s);
  keccak_x4_avx2((uint64_t *)v, keccak_rc);
  from_soa(s, v);
}
AVX2 static void f1600_x4_512(uint64_t s[100]) {
  __m256i v[25];
  to_soa(v, s);
  keccak_x4_avx512((uint64_t *)v, keccak_rc);
  from_soa(s, v);
}
/* four states and a fifth, for the mixed kernel's benchmark */
AVX2 void keccak_f1600_x5_x86(uint64_t s[100], uint64_t s4[25]) {
  __m256i v[25];
  to_soa(v, s);
  keccak_x5_hybrid((uint64_t *)v, keccak_rc, s4);
  from_soa(s, v);
}

/*[rejkem]*/
AVX2 static unsigned rej_k(int16_t *r, unsigned want, const uint8_t *buf,
                           size_t len) {
  const __m256i q = _mm256_set1_epi16(MLKEM_Q);
  const __m256i low12 = _mm256_set1_epi16(0xfff);
  const __m256i pick = _mm256_setr_epi8(
      0, 1, 1, 2, 3, 4, 4, 5, 6, 7, 7, 8, 9, 10, 10, 11,
      4, 5, 5, 6, 7, 8, 8, 9, 10, 11, 11, 12, 13, 14, 14, 15);
  const __m128i one = _mm_set1_epi8(1);
  unsigned n = 0;
  size_t pos = 0;
  while (n + 16 <= want && pos + 32 <= len) {
    /* 24 bytes -> 16 fields of 12 bits */
    __m256i f = _mm256_loadu_si256((const __m256i *)(buf + pos));
    f = _mm256_permute4x64_epi64(f, 0x94);         /* qwords 0 1 1 2  */
    f = _mm256_shuffle_epi8(f, pick);
    f = _mm256_and_si256(
        _mm256_blend_epi16(f, _mm256_srli_epi16(f, 4), 0xaa), low12);
    /* vector -> scalar: one bit per accepted field */
    __m256i ok = _mm256_cmpgt_epi16(q, f);
    ok = _mm256_packs_epi16(ok, _mm256_setzero_si256());
    uint32_t m = (uint32_t)_mm256_movemask_epi8(ok);
    uint32_t m0 = m & 0xff, m1 = (m >> 16) & 0xff;
    /* scalar -> vector: a table row moves them to the front */
    __m128i s0 = _mm_loadl_epi64((const __m128i *)(rej_idx + 8 * m0));
    __m128i s1 = _mm_loadl_epi64((const __m128i *)(rej_idx + 8 * m1));
    s0 = _mm_add_epi8(s0, s0);
    s1 = _mm_add_epi8(s1, s1);
    s0 = _mm_unpacklo_epi8(s0, _mm_add_epi8(s0, one));
    s1 = _mm_unpacklo_epi8(s1, _mm_add_epi8(s1, one));
    __m128i lo = _mm_shuffle_epi8(_mm256_castsi256_si128(f), s0);
    __m128i hi = _mm_shuffle_epi8(_mm256_extracti128_si256(f, 1), s1);
    _mm_storeu_si128((__m128i *)(r + n), lo);
    n += (unsigned)__builtin_popcount(m0);
    _mm_storeu_si128((__m128i *)(r + n), hi);
    n += (unsigned)__builtin_popcount(m1);
    pos += 24;
  }
  return n + kem_rej_c(r + n, want - n, buf + pos, len - pos);
}
/*[end]*/

/*[rejdsa]*/
AVX2 static unsigned rej_d(int32_t *r, unsigned want, const uint8_t *buf,
                           size_t len) {
  const __m256i q = _mm256_set1_epi32(MLDSA_Q);
  const __m256i low23 = _mm256_set1_epi32(0x7fffff);
  const __m256i pick = _mm256_setr_epi8(
      0, 1, 2, -1, 3, 4, 5, -1, 6, 7, 8, -1, 9, 10, 11, -1,
      4, 5, 6, -1, 7, 8, 9, -1, 10, 11, 12, -1, 13, 14, 15, -1);
  unsigned n = 0;
  size_t pos = 0;
  while (n + 8 <= want && pos + 32 <= len) {
    __m256i f = _mm256_loadu_si256((const __m256i *)(buf + pos));
    f = _mm256_permute4x64_epi64(f, 0x94);
    f = _mm256_and_si256(_mm256_shuffle_epi8(f, pick), low23);
    uint32_t m = (uint32_t)_mm256_movemask_ps(
        _mm256_castsi256_ps(_mm256_cmpgt_epi32(q, f)));
    __m256i idx = _mm256_cvtepu8_epi32(
        _mm_loadl_epi64((const __m128i *)(rej_idx + 8 * m)));
    _mm256_storeu_si256((__m256i *)(r + n),
                        _mm256_permutevar8x32_epi32(f, idx));
    n += (unsigned)__builtin_popcount(m);
    pos += 24;
  }
  return n + dsa_rej_c(r + n, want - n, buf + pos, len - pos);
}
/*[end]*/

const pq_backend pq_backend_avx2 = {
    "AVX2",   f1600, f1600_x4, ntt_k, inv_k, kem_basemul_acc_avx2,
    cache_k,  rej_k, ntt_d,    inv_d, dsa_pointwise_acc_avx2, rej_d};
const pq_backend pq_backend_avx512 = {
    "AVX2 + AVX-512VL Keccak", f1600, f1600_x4_512, ntt_k, inv_k,
    kem_basemul_acc_avx2, cache_k, rej_k, ntt_d, inv_d,
    dsa_pointwise_acc_avx2, rej_d};
