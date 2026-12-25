/* mlkem.c - ML-KEM (FIPS 203), portable parts */
#include <string.h>
#include "ct.h"
#include "fips202.h"
#include "mlkem_arith.h"
#include "pq.h"

#define Q MLKEM_Q
#define MAXK MLKEM_MAX_K

#define KEM(k, e1, du, dv) \
  {k, e1, du, dv, 384 * k + 32, 768 * k + 96, 32 * (du * k + dv)}
const mlkem_params mlkem512 = KEM(2, 3, 10, 4);
const mlkem_params mlkem768 = KEM(3, 2, 10, 4);
const mlkem_params mlkem1024 = KEM(4, 2, 11, 5);

typedef int16_t poly[256] PQ_ALIGN;

/*[compress]*/
/* round(2^d * x / q) mod 2^d for 0 <= x < q, without a division */
static inline uint16_t compress(uint16_t x, unsigned d) {
  uint64_t t = ((uint64_t)x << d) + Q / 2;
  t = (t * 20642679u) >> 36;               /* floor(t / 3329)        */
  return (uint16_t)(t & ((1u << d) - 1));
}

static inline int16_t decompress(uint16_t y, unsigned d) {
  return (int16_t)(((uint32_t)y * Q + (1u << (d - 1))) >> d);
}
/*[end]*/

/*[pack]*/
/* Eight d-bit fields occupy exactly d bytes. */
static inline __attribute__((always_inline)) void pack_d(
    uint8_t *r, const uint16_t a[256], unsigned d) {
  for (int i = 0; i < 256; i += 8, r += d) {
    uint64_t lo = 0, hi = 0;               /* two groups of four      */
    for (int j = 0; j < 4; j++) {
      lo |= (uint64_t)a[i + j] << (d * j);
      hi |= (uint64_t)a[i + 4 + j] << (d * j);
    }
    lo |= hi << (4 * d);                   /* join: 8d bits in all    */
    hi >>= 64 - 4 * d;
    for (unsigned b = 0; b < d; b++)
      r[b] = (uint8_t)(b < 8 ? lo >> (8 * b) : hi >> (8 * (b - 8)));
  }
}

static inline __attribute__((always_inline)) void unpack_d(
    uint16_t a[256], const uint8_t *r, unsigned d) {
  uint64_t mask = (1u << d) - 1;
  for (int i = 0; i < 256; i += 8, r += d) {
    uint64_t lo = 0, hi = 0;
    for (unsigned b = 0; b < d; b++) {
      if (b < 8) lo |= (uint64_t)r[b] << (8 * b);
      else hi |= (uint64_t)r[b] << (8 * (b - 8));
    }
    hi = (hi << (64 - 4 * d)) | (lo >> (4 * d));
    for (int j = 0; j < 4; j++) {
      a[i + j] = (uint16_t)((lo >> (d * j)) & mask);
      a[i + 4 + j] = (uint16_t)((hi >> (d * j)) & mask);
    }
  }
}

#define FOR_D(d, call)                                           \
  switch (d) {                                                   \
    case 1: call(1); break;   case 4: call(4); break;            \
    case 5: call(5); break;   case 10: call(10); break;          \
    case 11: call(11); break; default: call(12); break;          \
  }
/*[end]*/

static void poly_pack(uint8_t *r, const uint16_t a[256], unsigned d) {
#define P(D) pack_d(r, a, D)
  FOR_D(d, P)
#undef P
}
static void poly_unpack(uint16_t a[256], const uint8_t *r, unsigned d) {
#define P(D) unpack_d(a, r, D)
  FOR_D(d, P)
#undef P
}

/*[canon]*/
/* map (-q, q) to [0, q) */
static inline uint16_t canon(int16_t a) {
  return (uint16_t)(a + ((a >> 15) & Q));
}
/*[end]*/

static void poly_tobytes(uint8_t r[384], const poly a) {
  uint16_t t[256];
  for (int i = 0; i < 256; i++) t[i] = canon(a[i]);
  poly_pack(r, t, 12);
}
static void poly_frombytes(poly a, const uint8_t r[384]) {
  uint16_t t[256];
  poly_unpack(t, r, 12);
  for (int i = 0; i < 256; i++) a[i] = kem_barrett((int16_t)t[i]);
}

static void poly_compress(uint8_t *r, const poly a, unsigned d) {
  uint16_t t[256];
#define C(D) for (int i = 0; i < 256; i++) t[i] = compress(canon(a[i]), D)
  FOR_D(d, C)
#undef C
  poly_pack(r, t, d);
}
static void poly_decompress(poly a, const uint8_t *r, unsigned d) {
  uint16_t t[256];
  poly_unpack(t, r, d);
#define C(D) for (int i = 0; i < 256; i++) a[i] = decompress(t[i], D)
  FOR_D(d, C)
#undef C
}

/*[msg]*/
static void poly_frommsg(poly a, const uint8_t m[32]) {
  for (int i = 0; i < 256; i++) {
    uint32_t bit = ct_barrier((m[i >> 3] >> (i & 7)) & 1u);
    a[i] = (int16_t)((0u - bit) & ((Q + 1) / 2));
  }
}
/*[end]*/

static void poly_add(poly r, const poly a) {
  for (int i = 0; i < 256; i++) r[i] = (int16_t)(r[i] + a[i]);
}
static void poly_reduce(poly r) {
  for (int i = 0; i < 256; i++) r[i] = kem_barrett(r[i]);
}

/*[cbd]*/
static void cbd2(poly r, const uint8_t buf[128]) {
  for (int i = 0; i < 16; i++) {
    uint64_t t, d;
    memcpy(&t, buf + 8 * i, 8);
    d = (t & 0x5555555555555555) + ((t >> 1) & 0x5555555555555555);
    for (int j = 0; j < 16; j++, d >>= 4)
      r[16 * i + j] = (int16_t)((int)(d & 3) - (int)((d >> 2) & 3));
  }
}

static void cbd3(poly r, const uint8_t buf[192]) {
  for (int i = 0; i < 64; i++) {
    uint32_t t = (uint32_t)buf[3 * i] | (uint32_t)buf[3 * i + 1] << 8 |
                 (uint32_t)buf[3 * i + 2] << 16;
    uint32_t d = (t & 0x249249) + ((t >> 1) & 0x249249) +
                 ((t >> 2) & 0x249249);
    for (int j = 0; j < 4; j++, d >>= 6)
      r[4 * i + j] = (int16_t)((int)(d & 7) - (int)((d >> 3) & 7));
  }
}
/*[end]*/

/*[noise]*/
/* n <= 4 noise polynomials with consecutive nonces */
static void noise_x4(poly *r, unsigned n, const uint8_t seed[32],
                     uint8_t nonce, unsigned eta) {
  keccak_x4_ctx c;
  uint8_t in[4][33], buf[4][2 * SHAKE256_RATE];
  const uint8_t *pin[4] = {in[0], in[1], in[2], in[3]};
  uint8_t *pout[4] = {buf[0], buf[1], buf[2], buf[3]};
  for (int j = 0; j < 4; j++) {
    memcpy(in[j], seed, 32);
    in[j][32] = (uint8_t)(nonce + j);
  }
  shake_x4_absorb(&c, SHAKE256_RATE, pin, 33);
  shake_x4_squeezeblocks(&c, SHAKE256_RATE, pout, eta == 3 ? 2 : 1);
  for (unsigned j = 0; j < n; j++)
    if (eta == 3) cbd3(r[j], buf[j]);
    else cbd2(r[j], buf[j]);
  pq_zeroize(buf, sizeof buf);
  pq_zeroize(in, sizeof in);
  pq_zeroize(&c, sizeof c);
}
/*[end]*/

/*[matrix]*/
/* A (or its transpose), k*k polynomials already in the NTT domain */
static void gen_matrix(poly *A, unsigned k, const uint8_t rho[32],
                       int transpose) {
  unsigned total = k * k;
  poly spare;
  for (unsigned e = 0; e < total; e += 4) {
    keccak_x4_ctx c;
    uint8_t in[4][34], buf[4][3 * SHAKE128_RATE];
    const uint8_t *pin[4] = {in[0], in[1], in[2], in[3]};
    uint8_t *pout[4] = {buf[0], buf[1], buf[2], buf[3]};
    int16_t *dst[4];
    unsigned have[4], pending = 0;
    for (unsigned j = 0; j < 4; j++) {
      unsigned x = e + j < total ? e + j : 0;
      uint8_t row = (uint8_t)(x / k), col = (uint8_t)(x % k);
      memcpy(in[j], rho, 32);
      in[j][32] = transpose ? row : col;
      in[j][33] = transpose ? col : row;
      dst[j] = e + j < total ? A[x] : spare;
    }
    shake_x4_absorb(&c, SHAKE128_RATE, pin, 34);
    shake_x4_squeezeblocks(&c, SHAKE128_RATE, pout, 3);
    for (unsigned j = 0; j < 4; j++) {
      have[j] = pq_be->kem_rej(dst[j], 256, buf[j], 3 * SHAKE128_RATE);
      pending |= have[j] < 256;
    }
    while (pending) {
      shake_x4_squeezeblocks(&c, SHAKE128_RATE, pout, 1);
      pending = 0;
      for (unsigned j = 0; j < 4; j++) {
        have[j] += pq_be->kem_rej(dst[j] + have[j], 256 - have[j], buf[j],
                                  SHAKE128_RATE);
        pending |= have[j] < 256;
      }
    }
  }
}
/*[end]*/

/*[pkekeygen]*/
static void pke_keygen(const mlkem_params *p, uint8_t *ek, uint8_t *dk,
                       const uint8_t d[32]) {
  unsigned k = p->k;
  uint8_t g[64], in[33];
  poly A[MAXK * MAXK], s[MAXK], sz[MAXK], e[MAXK], t;

  memcpy(in, d, 32);
  in[32] = (uint8_t)k;
  sha3_512(g, in, 33);                     /* rho || sigma            */
  gen_matrix(A, k, g, 0);
  noise_x4(s, k, g + 32, 0, p->eta1);
  noise_x4(e, k, g + 32, (uint8_t)k, p->eta1);
  for (unsigned i = 0; i < k; i++) {
    pq_be->kem_ntt(s[i]);
    pq_be->kem_mulcache(sz[i], s[i]);
    pq_be->kem_ntt(e[i]);
  }
  for (unsigned i = 0; i < k; i++) {
    pq_be->kem_basemul_acc(t, A[i * k], s[0], sz[0], k);
    for (int j = 0; j < 256; j++) t[j] = kem_fqmul(t[j], KEM_R2);
    poly_add(t, e[i]);
    poly_reduce(t);
    poly_tobytes(ek + 384 * i, t);
    poly_tobytes(dk + 384 * i, s[i]);
  }
  memcpy(ek + 384 * k, g, 32);
  pq_zeroize(g, sizeof g);
  pq_zeroize(in, sizeof in);
  pq_zeroize(s, sizeof s);
  pq_zeroize(sz, sizeof sz);
  pq_zeroize(e, sizeof e);
}
/*[end]*/

/*[pkeenc]*/
static void pke_encrypt(const mlkem_params *p, uint8_t *ct,
                        const uint8_t *ek, const uint8_t m[32],
                        const uint8_t r[32]) {
  unsigned k = p->k;
  poly A[MAXK * MAXK], that[MAXK], y[MAXK], yz[MAXK], e[MAXK + 4], u, v;

  for (unsigned i = 0; i < k; i++) poly_frombytes(that[i], ek + 384 * i);
  gen_matrix(A, k, ek + 384 * k, 1);
  noise_x4(y, k, r, 0, p->eta1);
  noise_x4(e, k < 4 ? k + 1 : 4, r, (uint8_t)k, 2);
  if (k == 4) noise_x4(e + 4, 1, r, 8, 2);
  for (unsigned i = 0; i < k; i++) {
    pq_be->kem_ntt(y[i]);
    pq_be->kem_mulcache(yz[i], y[i]);
  }
  for (unsigned i = 0; i < k; i++) {       /* u = A^T y + e1          */
    pq_be->kem_basemul_acc(u, A[i * k], y[0], yz[0], k);
    pq_be->kem_invntt(u);
    poly_add(u, e[i]);
    poly_reduce(u);
    poly_compress(ct + 32 * p->du * i, u, p->du);
  }
  pq_be->kem_basemul_acc(v, that[0], y[0], yz[0], k);
  pq_be->kem_invntt(v);
  poly_add(v, e[k]);                       /* v = t^T y + e2 + mu     */
  poly_frommsg(u, m);
  poly_add(v, u);
  poly_reduce(v);
  poly_compress(ct + 32 * p->du * k, v, p->dv);
  pq_zeroize(y, sizeof y);
  pq_zeroize(yz, sizeof yz);
  pq_zeroize(e, sizeof e);
  pq_zeroize(u, sizeof u);
  pq_zeroize(v, sizeof v);
}
/*[end]*/

/*[pkedec]*/
static void pke_decrypt(const mlkem_params *p, uint8_t m[32],
                        const uint8_t *dk, const uint8_t *ct) {
  unsigned k = p->k;
  poly s[MAXK], u[MAXK], uz[MAXK], v, w;
  for (unsigned i = 0; i < k; i++) {
    poly_decompress(u[i], ct + 32 * p->du * i, p->du);
    pq_be->kem_ntt(u[i]);
    pq_be->kem_mulcache(uz[i], u[i]);
    poly_frombytes(s[i], dk + 384 * i);
  }
  poly_decompress(v, ct + 32 * p->du * k, p->dv);
  pq_be->kem_basemul_acc(w, s[0], u[0], uz[0], k);
  pq_be->kem_invntt(w);
  for (int i = 0; i < 256; i++) w[i] = kem_barrett((int16_t)(v[i] - w[i]));
  poly_compress(m, w, 1);
  pq_zeroize(s, sizeof s);
  pq_zeroize(w, sizeof w);
}
/*[end]*/

/*[kem]*/
int mlkem_keypair_derand(const mlkem_params *p, uint8_t *ek, uint8_t *dk,
                         const uint8_t d[32], const uint8_t z[32]) {
  size_t s = 384 * (size_t)p->k;
  pke_keygen(p, ek, dk, d);
  memcpy(dk + s, ek, p->ek_len);
  sha3_256(dk + s + p->ek_len, ek, p->ek_len);
  memcpy(dk + s + p->ek_len + 32, z, 32);
  return 0;
}

int mlkem_encaps_derand(const mlkem_params *p, uint8_t *ct, uint8_t ss[32],
                        const uint8_t *ek, const uint8_t m[32]) {
  uint8_t in[64], kr[64];
  /* the modulus check: every 12-bit field must be below q */
  for (unsigned i = 0; i < p->k; i++) {
    uint16_t t[256];
    poly_unpack(t, ek + 384 * i, 12);
    for (int j = 0; j < 256; j++)
      if (t[j] >= Q) return -1;            /* ek is public            */
  }
  memcpy(in, m, 32);
  sha3_256(in + 32, ek, p->ek_len);
  sha3_512(kr, in, 64);                    /* K || r                  */
  pke_encrypt(p, ct, ek, m, kr + 32);
  memcpy(ss, kr, 32);
  pq_zeroize(in, sizeof in);
  pq_zeroize(kr, sizeof kr);
  return 0;
}

int mlkem_decaps(const mlkem_params *p, uint8_t ss[32], const uint8_t *dk,
                 const uint8_t *ct) {
  const uint8_t *ek = dk + 384 * p->k, *h = ek + p->ek_len, *z = h + 32;
  uint8_t in[64], kr[64], t[32], ct2[1568];
  keccak_ctx c;
  uint32_t bad;

  sha3_256(t, ek, p->ek_len);              /* the hash check          */
  if (memcmp(t, h, 32)) return -1;         /* H(ek) is public         */

  pke_decrypt(p, in, dk, ct);              /* m'                      */
  memcpy(in + 32, h, 32);
  sha3_512(kr, in, 64);                    /* K' || r'                */

  keccak_init(&c, SHAKE256_RATE);          /* Kbar = J(z || c)        */
  keccak_absorb(&c, z, 32);
  keccak_absorb(&c, ct, p->ct_len);
  keccak_finish(&c, 0x1f);
  keccak_squeeze(&c, ss, 32);

  pke_encrypt(p, ct2, ek, in, kr + 32);
  bad = ct_mask_nonzero(ct_differ(ct, ct2, p->ct_len));
  ct_cmov(ss, kr, 32, ~bad);               /* equal: K', else Kbar    */
  pq_zeroize(in, sizeof in);
  pq_zeroize(kr, sizeof kr);
  pq_zeroize(ct2, sizeof ct2);
  pq_zeroize(&c, sizeof c);
  return 0;
}
/*[end]*/

int mlkem_keypair(const mlkem_params *p, uint8_t *ek, uint8_t *dk) {
  uint8_t r[64];
  if (pq_randombytes(r, 64)) return -1;
  int ret = mlkem_keypair_derand(p, ek, dk, r, r + 32);
  pq_zeroize(r, sizeof r);
  return ret;
}
int mlkem_encaps(const mlkem_params *p, uint8_t *ct, uint8_t ss[32],
                 const uint8_t *ek) {
  uint8_t m[32];
  if (pq_randombytes(m, 32)) return -1;
  int ret = mlkem_encaps_derand(p, ct, ss, ek, m);
  pq_zeroize(m, sizeof m);
  return ret;
}
