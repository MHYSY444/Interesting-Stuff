/* backend_arm.c - wrappers and the small Neon kernels, in intrinsics */
#include <arm_neon.h>
#include "../src/fips202.h"
#include "../src/mldsa_arith.h"
#include "../src/mlkem_arith.h"
#include "../src/pq.h"

extern const int16_t kem_fwd_arm[], kem_inv_arm[], kem_cache_arm[];
extern const int32_t dsa_fwd_arm[], dsa_inv_arm[];
extern const uint8_t rej_tbl16[4096], rej_tbl32[256];
void kem_ntt_neon(int16_t *, const int16_t *);
void kem_invntt_neon(int16_t *, const int16_t *);
void kem_mulcache_neon(int16_t *, const int16_t *, const int16_t *);
void kem_basemul_acc_neon(int16_t *, const int16_t *, const int16_t *,
                          const int16_t *, unsigned);
void dsa_ntt_neon(int32_t *, const int32_t *);
void dsa_invntt_neon(int32_t *, const int32_t *);
void dsa_pointwise_acc_neon(int32_t *, const int32_t *, const int32_t *,
                            unsigned);
void keccak_f1600_arm(uint64_t *, const uint64_t *);
void keccak_x2_neon(uint64_t *, uint64_t *, const uint64_t *);
void keccak_x2_sha3(uint64_t *, uint64_t *, const uint64_t *);
void keccak_x4_hybrid_neon(uint64_t *, const uint64_t *);
void keccak_x4_hybrid_sha3(uint64_t *, const uint64_t *);

static void ntt_k(int16_t a[256]) { kem_ntt_neon(a, kem_fwd_arm); }
static void inv_k(int16_t a[256]) { kem_invntt_neon(a, kem_inv_arm); }
static void cache_k(int16_t z[256], const int16_t b[256]) {
  kem_mulcache_neon(z, b, kem_cache_arm);
}
static void ntt_d(int32_t a[256]) { dsa_ntt_neon(a, dsa_fwd_arm); }
static void inv_d(int32_t a[256]) { dsa_invntt_neon(a, dsa_inv_arm); }
static void f1600(uint64_t s[25]) { keccak_f1600_arm(s, keccak_rc); }
static void x4_neon(uint64_t s[100]) { keccak_x4_hybrid_neon(s, keccak_rc); }
static void x4_sha3(uint64_t s[100]) {     /* two passes of two states */
  keccak_x2_sha3(s, s + 25, keccak_rc);
  keccak_x2_sha3(s + 50, s + 75, keccak_rc);
}

/*[rejkem]*/
static unsigned rej_k(int16_t *r, unsigned want, const uint8_t *buf,
                      size_t len) {
  static const uint16_t w[8] = {1, 2, 4, 8, 16, 32, 64, 128};
  const uint16x8_t q = vdupq_n_u16(MLKEM_Q), bits = vld1q_u16(w);
  unsigned n = 0;
  size_t pos = 0;
  while (n + 16 <= want && pos + 24 <= len) {
    uint8x8x3_t b = vld3_u8(buf + pos);    /* 24 bytes, 16 fields     */
    uint16x8_t lo = vorrq_u16(vmovl_u8(b.val[0]),
        vshll_n_u8(vand_u8(b.val[1], vdup_n_u8(15)), 8));
    uint16x8_t hi = vorrq_u16(vmovl_u8(vshr_n_u8(b.val[1], 4)),
        vshll_n_u8(b.val[2], 4));
    uint16x8_t f[2] = {vzip1q_u16(lo, hi), vzip2q_u16(lo, hi)};
    for (int i = 0; i < 2; i++) {
      uint16x8_t ok = vcltq_u16(f[i], q);
      unsigned m = vaddvq_u16(vandq_u16(ok, bits));    /* the mask    */
      unsigned c = vaddvq_u16(vshrq_n_u16(ok, 15));    /* its weight  */
      uint8x16_t t = vqtbl1q_u8(vreinterpretq_u8_u16(f[i]),
                                vld1q_u8(rej_tbl16 + 16 * m));
      vst1q_s16(r + n, vreinterpretq_s16_u8(t));
      n += c;
    }
    pos += 24;
  }
  return n + kem_rej_c(r + n, want - n, buf + pos, len - pos);
}
/*[end]*/

static unsigned rej_d(int32_t *r, unsigned want, const uint8_t *buf,
                      size_t len) {
  static const uint32_t w[4] = {1, 2, 4, 8};
  static const uint8_t pick[16] = {0, 1, 2, 255, 3, 4,  5,  255,
                                   6, 7, 8, 255, 9, 10, 11, 255};
  const uint32x4_t q = vdupq_n_u32(MLDSA_Q), bits = vld1q_u32(w);
  const uint32x4_t low23 = vdupq_n_u32(0x7fffff);
  const uint8x16_t p = vld1q_u8(pick);
  unsigned n = 0;
  size_t pos = 0;
  while (n + 4 <= want && pos + 16 <= len) {
    uint8x16_t b = vqtbl1q_u8(vld1q_u8(buf + pos), p);
    uint32x4_t f = vandq_u32(vreinterpretq_u32_u8(b), low23);
    uint32x4_t ok = vcltq_u32(f, q);
    unsigned m = vaddvq_u32(vandq_u32(ok, bits));
    uint8x16_t t = vqtbl1q_u8(vreinterpretq_u8_u32(f),
                              vld1q_u8(rej_tbl32 + 16 * m));
    vst1q_s32(r + n, vreinterpretq_s32_u8(t));
    n += vaddvq_u32(vshrq_n_u32(ok, 31));
    pos += 12;
  }
  return n + dsa_rej_c(r + n, want - n, buf + pos, len - pos);
}

const pq_backend pq_backend_neon = {
    "Neon + mixed Keccak", f1600, x4_neon, ntt_k, inv_k,
    kem_basemul_acc_neon, cache_k, rej_k, ntt_d, inv_d,
    dsa_pointwise_acc_neon, rej_d};
const pq_backend pq_backend_neon_sha3 = {
    "Neon + SHA3 extension", f1600, x4_sha3, ntt_k, inv_k,
    kem_basemul_acc_neon, cache_k, rej_k, ntt_d, inv_d,
    dsa_pointwise_acc_neon, rej_d};
