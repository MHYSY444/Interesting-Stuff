/* mldsa.c - ML-DSA (FIPS 204), portable parts */
#include <string.h>
#include "ct.h"
#include "fips202.h"
#include "mldsa_arith.h"
#include "pq.h"

#define Q MLDSA_Q
#define D 13
#define MAXK MLDSA_MAX_K
#define MAXL MLDSA_MAX_L

#define DSA(k, l, eta, eb, tau, om, gb, g2, wb, cl)                         \
  {k, l, eta, tau, om, tau * eta, 1 << gb, g2, gb + 1, eb, wb, cl,          \
   32 + 320 * k, 128 + 32 * ((k + l) * eb + D * k),                         \
   cl + 32 * l * (gb + 1) + om + k}
const mldsa_params mldsa44 =
    DSA(4, 4, 2, 3, 39, 80, 17, (Q - 1) / 88, 6, 32);
const mldsa_params mldsa65 =
    DSA(6, 5, 4, 4, 49, 55, 19, (Q - 1) / 32, 4, 48);
const mldsa_params mldsa87 =
    DSA(8, 7, 2, 3, 60, 75, 19, (Q - 1) / 32, 4, 64);

typedef int32_t poly[256] PQ_ALIGN;

/*[pack]*/
/* Pack 256 values of d bits each, least significant bit first. */
static inline __attribute__((always_inline)) uint8_t *pack_bits(
    uint8_t *r, const poly a, unsigned d) {
  uint64_t acc = 0;
  unsigned n = 0;
  for (int i = 0; i < 256; i++) {
    acc |= (uint64_t)(uint32_t)a[i] << n;
    n += d;
    if (n >= 32) {
      uint32_t w = (uint32_t)acc;
      memcpy(r, &w, 4);
      r += 4;
      acc >>= 32;
      n -= 32;
    }
  }
  return r;                                /* 256*d is a multiple of 32 */
}

static inline __attribute__((always_inline)) const uint8_t *unpack_bits(
    poly a, const uint8_t *r, unsigned d) {
  uint64_t acc = 0;
  unsigned n = 0;
  for (int i = 0; i < 256; i++) {
    if (n < d) {
      uint32_t w;
      memcpy(&w, r, 4);
      r += 4;
      acc |= (uint64_t)w << n;
      n += 32;
    }
    a[i] = (int32_t)(acc & ((1u << d) - 1));
    acc >>= d;
    n -= d;
  }
  return r;
}

/* BitPack: store hi - a[i], which is non-negative */
static uint8_t *pack_signed(uint8_t *r, const poly a, int32_t hi,
                            unsigned d) {
  poly t;
  for (int i = 0; i < 256; i++) t[i] = hi - a[i];
  return pack_bits(r, t, d);
}
static const uint8_t *unpack_signed(poly a, const uint8_t *r, int32_t hi,
                                    unsigned d) {
  r = unpack_bits(a, r, d);
  for (int i = 0; i < 256; i++) a[i] = hi - a[i];
  return r;
}
/*[end]*/

/*[round]*/
/* a = a1 * 2^13 + a0 with -2^12 < a0 <= 2^12, for 0 <= a < q */
static inline int32_t power2round(int32_t *a0, int32_t a) {
  int32_t a1 = (a + (1 << (D - 1)) - 1) >> D;
  *a0 = a - (a1 << D);
  return a1;
}

/* a = a1 * 2*gamma2 + a0, |a0| <= gamma2, for 0 <= a < q */
static inline int32_t highbits(int32_t a, int32_t gamma2) {
  int32_t a1 = (a + 127) >> 7;
  if (gamma2 == (Q - 1) / 32) {
    a1 = (a1 * 1025 + (1 << 21)) >> 22;
    return a1 & 15;                        /* 16 wraps to 0           */
  }
  a1 = (a1 * 11275 + (1 << 23)) >> 24;
  return a1 ^ (((43 - a1) >> 31) & a1);    /* 44 wraps to 0           */
}

static inline int32_t decompose(int32_t *a0, int32_t a, int32_t gamma2) {
  int32_t a1 = highbits(a, gamma2);
  int32_t r = a - a1 * 2 * gamma2;
  *a0 = r - ((((Q - 1) / 2 - r) >> 31) & Q);
  return a1;
}
/*[end]*/

/*[hint]*/
/* a0 = LowBits(w) - c*s2 + c*t0, a1 = HighBits(w) */
static inline int32_t make_hint(int32_t a0, int32_t a1, int32_t gamma2) {
  return a0 > gamma2 || a0 < -gamma2 || (a0 == -gamma2 && a1 != 0);
}

static inline int32_t use_hint(int32_t a, int32_t hint, int32_t gamma2) {
  int32_t m = (Q - 1) / (2 * gamma2), a0;
  int32_t a1 = decompose(&a0, a, gamma2);
  if (!hint) return a1;                    /* verification is public  */
  if (a0 > 0) return a1 + 1 == m ? 0 : a1 + 1;
  return a1 == 0 ? m - 1 : a1 - 1;
}
/*[end]*/

/*[norm]*/
/* 0xffffffff if some |a[i]| >= bound; does not reveal which one */
static uint32_t norm_exceeds(const poly a, int32_t bound) {
  uint32_t acc = 0;
  for (int i = 0; i < 256; i++) {
    int32_t s = a[i] >> 31;
    int32_t abs = (a[i] ^ s) - s;
    acc |= (uint32_t)(bound - 1 - abs);    /* sign set if too large   */
  }
  return 0u - (acc >> 31);
}
/*[end]*/

static void poly_add(poly r, const poly a) {
  for (int i = 0; i < 256; i++) r[i] += a[i];
}
static void poly_sub(poly r, const poly a) {
  for (int i = 0; i < 256; i++) r[i] -= a[i];
}
static void poly_reduce(poly r) {
  for (int i = 0; i < 256; i++) r[i] = dsa_reduce32(r[i]);
}
static void poly_caddq(poly r) {
  for (int i = 0; i < 256; i++) r[i] = dsa_caddq(r[i]);
}

/*[expanda]*/
static void expand_a(poly *A, const mldsa_params *p, const uint8_t rho[32]) {
  unsigned total = p->k * p->l;
  poly spare;
  for (unsigned e = 0; e < total; e += 4) {
    keccak_x4_ctx c;
    uint8_t in[4][34], buf[4][5 * SHAKE128_RATE];
    const uint8_t *pin[4] = {in[0], in[1], in[2], in[3]};
    uint8_t *pout[4] = {buf[0], buf[1], buf[2], buf[3]};
    int32_t *dst[4];
    unsigned have[4], pending = 0;
    for (unsigned j = 0; j < 4; j++) {
      unsigned x = e + j < total ? e + j : 0;
      memcpy(in[j], rho, 32);
      in[j][32] = (uint8_t)(x % p->l);
      in[j][33] = (uint8_t)(x / p->l);
      dst[j] = e + j < total ? A[x] : spare;
    }
    shake_x4_absorb(&c, SHAKE128_RATE, pin, 34);
    shake_x4_squeezeblocks(&c, SHAKE128_RATE, pout, 5);
    for (unsigned j = 0; j < 4; j++) {
      have[j] = pq_be->dsa_rej(dst[j], 256, buf[j], 5 * SHAKE128_RATE);
      pending |= have[j] < 256;
    }
    while (pending) {
      shake_x4_squeezeblocks(&c, SHAKE128_RATE, pout, 1);
      pending = 0;
      for (unsigned j = 0; j < 4; j++) {
        have[j] += pq_be->dsa_rej(dst[j] + have[j], 256 - have[j], buf[j],
                                  SHAKE128_RATE);
        pending |= have[j] < 256;
      }
    }
  }
}
/*[end]*/

/*[rejeta]*/
static unsigned rej_eta(int32_t *r, unsigned want, const uint8_t *buf,
                        size_t len, unsigned eta) {
  unsigned n = 0;
  for (size_t i = 0; i < 2 * len && n < want; i++) {
    int32_t t = (buf[i >> 1] >> (4 * (i & 1))) & 15;
    if (eta == 2 && t < 15) r[n++] = 2 - (t - ((205 * t) >> 10) * 5);
    if (eta == 4 && t < 9) r[n++] = 4 - t;
  }
  return n;
}
/*[end]*/

/* n <= 4 polynomials with coefficients in [-eta, eta] */
static void expand_s_x4(poly *r, unsigned n, const uint8_t seed[64],
                        uint16_t nonce, unsigned eta) {
  keccak_x4_ctx c;
  uint8_t in[4][66], buf[4][2 * SHAKE256_RATE];
  const uint8_t *pin[4] = {in[0], in[1], in[2], in[3]};
  uint8_t *pout[4] = {buf[0], buf[1], buf[2], buf[3]};
  unsigned have[4] = {0, 0, 0, 0}, pending = 1, blocks = 2;
  for (unsigned j = 0; j < 4; j++) {
    memcpy(in[j], seed, 64);
    in[j][64] = (uint8_t)(nonce + j);
    in[j][65] = (uint8_t)((nonce + j) >> 8);
  }
  shake_x4_absorb(&c, SHAKE256_RATE, pin, 66);
  while (pending) {
    shake_x4_squeezeblocks(&c, SHAKE256_RATE, pout, blocks);
    pending = 0;
    for (unsigned j = 0; j < n; j++) {
      have[j] += rej_eta(r[j] + have[j], 256 - have[j], buf[j],
                         blocks * SHAKE256_RATE, eta);
      pending |= have[j] < 256;
    }
    blocks = 1;
  }
  pq_zeroize(buf, sizeof buf);
  pq_zeroize(in, sizeof in);
  pq_zeroize(&c, sizeof c);
}

/* n <= 4 polynomials of the mask y */
static void expand_mask_x4(poly *r, unsigned n, const uint8_t seed[64],
                           uint16_t nonce, const mldsa_params *p) {
  keccak_x4_ctx c;
  uint8_t in[4][66], buf[4][5 * SHAKE256_RATE];
  const uint8_t *pin[4] = {in[0], in[1], in[2], in[3]};
  uint8_t *pout[4] = {buf[0], buf[1], buf[2], buf[3]};
  for (unsigned j = 0; j < 4; j++) {
    memcpy(in[j], seed, 64);
    in[j][64] = (uint8_t)(nonce + j);
    in[j][65] = (uint8_t)((nonce + j) >> 8);
  }
  shake_x4_absorb(&c, SHAKE256_RATE, pin, 66);
  shake_x4_squeezeblocks(&c, SHAKE256_RATE, pout, 5);
  for (unsigned j = 0; j < n; j++) {
    if (p->gamma1_bits == 18) unpack_signed(r[j], buf[j], p->gamma1, 18);
    else unpack_signed(r[j], buf[j], p->gamma1, 20);
  }
  pq_zeroize(buf, sizeof buf);
  pq_zeroize(in, sizeof in);
  pq_zeroize(&c, sizeof c);
}

/*[ball]*/
static void sample_in_ball(poly c, const uint8_t *seed, size_t len,
                           unsigned tau) {
  keccak_ctx h;
  uint8_t b[8], j;
  uint64_t signs = 0;
  keccak_init(&h, SHAKE256_RATE);
  keccak_absorb(&h, seed, len);
  keccak_finish(&h, 0x1f);
  keccak_squeeze(&h, b, 8);
  for (int i = 0; i < 8; i++) signs |= (uint64_t)b[i] << (8 * i);
  memset(c, 0, sizeof(poly));
  for (unsigned i = 256 - tau; i < 256; i++) {
    do keccak_squeeze(&h, &j, 1);
    while (j > i);
    c[i] = c[j];
    c[j] = 1 - 2 * (int32_t)(signs & 1);
    signs >>= 1;
  }
}
/*[end]*/

/*[hintpack]*/
static void pack_hint(uint8_t *y, const poly *h, const mldsa_params *p) {
  unsigned idx = 0;
  memset(y, 0, p->omega + p->k);
  for (unsigned i = 0; i < p->k; i++) {
    for (unsigned j = 0; j < 256; j++)
      if (h[i][j]) y[idx++] = (uint8_t)j;
    y[p->omega + i] = (uint8_t)idx;
  }
}

/* Rejects every encoding except the canonical one. */
static int unpack_hint(poly *h, const uint8_t *y, const mldsa_params *p) {
  unsigned idx = 0;
  for (unsigned i = 0; i < p->k; i++) {
    unsigned end = y[p->omega + i];
    memset(h[i], 0, sizeof(poly));
    if (end < idx || end > p->omega) return -1;
    for (unsigned first = idx; idx < end; idx++) {
      if (idx > first && y[idx - 1] >= y[idx]) return -1;
      h[i][y[idx]] = 1;
    }
  }
  for (; idx < p->omega; idx++)
    if (y[idx]) return -1;
  return 0;
}
/*[end]*/

static uint8_t *pack_w1(uint8_t *r, const poly a, const mldsa_params *p) {
  return p->w1_bits == 6 ? pack_bits(r, a, 6) : pack_bits(r, a, 4);
}

static void hash_w1(uint8_t *ct, const mldsa_params *p, const uint8_t mu[64],
                    const poly *w1) {
  uint8_t buf[192];
  keccak_ctx h;
  keccak_init(&h, SHAKE256_RATE);
  keccak_absorb(&h, mu, 64);
  for (unsigned i = 0; i < p->k; i++) {
    uint8_t *e = pack_w1(buf, w1[i], p);
    keccak_absorb(&h, buf, (size_t)(e - buf));
  }
  keccak_finish(&h, 0x1f);
  keccak_squeeze(&h, ct, p->ctilde_len);
}

/*[keygen]*/
int mldsa_keypair_derand(const mldsa_params *p, uint8_t *pk, uint8_t *sk,
                         const uint8_t xi[32]) {
  unsigned k = p->k, l = p->l;
  uint8_t in[34], g[128];                  /* rho || rho' || K        */
  uint8_t *r = pk + 32, *w = sk + 128;
  poly A[MAXK * MAXL], s[MAXL + MAXK], sh[MAXL], t, t0[MAXK];

  memcpy(in, xi, 32);
  in[32] = (uint8_t)k;
  in[33] = (uint8_t)l;
  shake256(g, 128, in, 34);
  expand_a(A, p, g);
  for (unsigned i = 0; i < k + l; i += 4)  /* s1 then s2 */
    expand_s_x4(s + i, k + l - i < 4 ? k + l - i : 4, g + 32, (uint16_t)i,
                p->eta);
  memcpy(sh, s, l * sizeof(poly));
  for (unsigned i = 0; i < l; i++) pq_be->dsa_ntt(sh[i]);

  memcpy(pk, g, 32);
  for (unsigned i = 0; i < k; i++) {       /* t = A s1 + s2           */
    pq_be->dsa_pointwise_acc(t, A[i * l], sh[0], l);
    pq_be->dsa_invntt(t);
    poly_add(t, s[l + i]);
    poly_reduce(t);
    poly_caddq(t);
    for (int j = 0; j < 256; j++) t[j] = power2round(&t0[i][j], t[j]);
    r = pack_bits(r, t, 10);
  }
  memcpy(sk, g, 32);
  memcpy(sk + 32, g + 96, 32);
  shake256(sk + 64, 64, pk, p->pk_len);    /* tr */
  for (unsigned i = 0; i < k + l; i++)
    w = pack_signed(w, s[i], (int32_t)p->eta, p->eta_bits);
  for (unsigned i = 0; i < k; i++) w = pack_signed(w, t0[i], 1 << (D - 1), D);
  pq_zeroize(g, sizeof g);
  pq_zeroize(in, sizeof in);
  pq_zeroize(s, sizeof s);
  pq_zeroize(sh, sizeof sh);
  pq_zeroize(t0, sizeof t0);
  return 0;
}
/*[end]*/

/*[mu]*/
/* mu = H(tr || M'), where M' = pre || m */
void mldsa_compute_mu(uint8_t mu[64], const uint8_t tr[64],
                      const uint8_t *pre, size_t prelen, const uint8_t *m,
                      size_t mlen) {
  keccak_ctx h;
  keccak_init(&h, SHAKE256_RATE);
  keccak_absorb(&h, tr, 64);
  keccak_absorb(&h, pre, prelen);
  keccak_absorb(&h, m, mlen);
  keccak_finish(&h, 0x1f);
  keccak_squeeze(&h, mu, 64);
}
/*[end]*/

/*[signsetup]*/
int mldsa_sign_mu(const mldsa_params *p, uint8_t *sig, const uint8_t mu[64],
                  const uint8_t rnd[32], const uint8_t *sk) {
  unsigned k = p->k, l = p->l;
  uint8_t in[128], rhopp[64];
  const uint8_t *r = sk + 128;
  poly A[MAXK * MAXL], s1[MAXL], s2[MAXK], t0[MAXK];
  poly y[MAXL + 1], z[MAXL], w0[MAXK], w1[MAXK], h[MAXK], c, t;
  int32_t eta = (int32_t)p->eta;

  for (unsigned i = 0; i < l; i++)
    r = unpack_signed(s1[i], r, eta, p->eta_bits);
  for (unsigned i = 0; i < k; i++)
    r = unpack_signed(s2[i], r, eta, p->eta_bits);
  for (unsigned i = 0; i < k; i++)
    r = unpack_signed(t0[i], r, 1 << (D - 1), D);
  for (unsigned i = 0; i < l; i++) pq_be->dsa_ntt(s1[i]);
  for (unsigned i = 0; i < k; i++) pq_be->dsa_ntt(s2[i]);
  for (unsigned i = 0; i < k; i++) pq_be->dsa_ntt(t0[i]);
  expand_a(A, p, sk);
  memcpy(in, sk + 32, 32);                 /* K || rnd || mu          */
  memcpy(in + 32, rnd, 32);
  memcpy(in + 64, mu, 64);
  shake256(rhopp, 64, in, 128);
  /*[end]*/

  /*[signloop]*/
  for (uint16_t kappa = 0;; kappa = (uint16_t)(kappa + l)) {
    uint32_t bad = 0;
    unsigned ones = 0;

    for (unsigned i = 0; i < l; i += 4)
      expand_mask_x4(y + i, l - i < 4 ? l - i : 4, rhopp,
                     (uint16_t)(kappa + i), p);
    memcpy(z, y, l * sizeof(poly));
    for (unsigned i = 0; i < l; i++) pq_be->dsa_ntt(z[i]);
    for (unsigned i = 0; i < k; i++) {     /* w = A y, split at once  */
      pq_be->dsa_pointwise_acc(t, A[i * l], z[0], l);
      pq_be->dsa_invntt(t);
      poly_caddq(t);
      for (int j = 0; j < 256; j++)
        w1[i][j] = decompose(&w0[i][j], t[j], p->gamma2);
    }
    hash_w1(sig, p, mu, w1);
    sample_in_ball(c, sig, p->ctilde_len, p->tau);
    pq_be->dsa_ntt(c);

    for (unsigned i = 0; i < l && !bad; i++) {      /* z = y + c s1   */
      pq_be->dsa_pointwise_acc(z[i], c, s1[i], 1);
      pq_be->dsa_invntt(z[i]);
      poly_add(z[i], y[i]);
      bad = norm_exceeds(z[i], p->gamma1 - p->beta);
    }
    for (unsigned i = 0; i < k && !bad; i++) {      /* w0 - c s2      */
      pq_be->dsa_pointwise_acc(t, c, s2[i], 1);
      pq_be->dsa_invntt(t);
      poly_reduce(t);
      poly_sub(w0[i], t);
      bad = norm_exceeds(w0[i], p->gamma2 - p->beta);
    }
    for (unsigned i = 0; i < k && !bad; i++) {      /* hints          */
      pq_be->dsa_pointwise_acc(t, c, t0[i], 1);
      pq_be->dsa_invntt(t);
      poly_reduce(t);
      bad = norm_exceeds(t, p->gamma2);
      poly_add(w0[i], t);
      for (int j = 0; j < 256; j++) {
        h[i][j] = make_hint(w0[i][j], w1[i][j], p->gamma2);
        ones += (unsigned)h[i][j];
      }
    }
    if (bad || ones > p->omega) continue;
    /*[end]*/

    uint8_t *o = sig + p->ctilde_len;
    for (unsigned i = 0; i < l; i++)
      o = pack_signed(o, z[i], p->gamma1, p->gamma1_bits);
    pack_hint(o, h, p);
    break;
  }
  pq_zeroize(in, sizeof in);
  pq_zeroize(rhopp, sizeof rhopp);
  pq_zeroize(s1, sizeof s1);
  pq_zeroize(s2, sizeof s2);
  pq_zeroize(t0, sizeof t0);
  pq_zeroize(y, sizeof y);
  pq_zeroize(z, sizeof z);
  pq_zeroize(w0, sizeof w0);
  pq_zeroize(w1, sizeof w1);
  pq_zeroize(t, sizeof t);
  return 0;
}

/*[verify]*/
int mldsa_verify_mu(const mldsa_params *p, const uint8_t *sig,
                    const uint8_t mu[64], const uint8_t *pk) {
  unsigned k = p->k, l = p->l;
  const uint8_t *r = sig + p->ctilde_len, *pt = pk + 32;
  uint8_t ct2[64];
  uint32_t bad = 0;
  poly A[MAXK * MAXL], z[MAXL], h[MAXK], w1[MAXK], c, t, u;

  for (unsigned i = 0; i < l; i++) {
    r = unpack_signed(z[i], r, p->gamma1, p->gamma1_bits);
    bad |= norm_exceeds(z[i], p->gamma1 - p->beta);
  }
  if (bad || unpack_hint(h, r, p)) return -1;
  expand_a(A, p, pk);
  sample_in_ball(c, sig, p->ctilde_len, p->tau);
  pq_be->dsa_ntt(c);
  for (unsigned i = 0; i < l; i++) pq_be->dsa_ntt(z[i]);

  for (unsigned i = 0; i < k; i++) {       /* A z - c t1 2^13         */
    pt = unpack_bits(t, pt, 10);
    for (int j = 0; j < 256; j++) t[j] <<= D;
    pq_be->dsa_ntt(t);
    pq_be->dsa_pointwise_acc(u, c, t, 1);
    pq_be->dsa_pointwise_acc(t, A[i * l], z[0], l);
    poly_sub(t, u);
    poly_reduce(t);
    pq_be->dsa_invntt(t);
    poly_caddq(t);
    for (int j = 0; j < 256; j++)
      w1[i][j] = use_hint(t[j], h[i][j], p->gamma2);
  }
  hash_w1(ct2, p, mu, w1);
  return memcmp(ct2, sig, p->ctilde_len) ? -1 : 0;
}
/*[end]*/

/*[api]*/
int mldsa_sign(const mldsa_params *p, uint8_t *sig, const uint8_t *m,
               size_t mlen, const uint8_t *ctx, size_t ctxlen,
               const uint8_t *sk) {
  uint8_t pre[2 + 255], mu[64], rnd[32];
  if (ctxlen > 255 || pq_randombytes(rnd, 32)) return -1;
  pre[0] = 0;                              /* 0: pure, 1: pre-hashed  */
  pre[1] = (uint8_t)ctxlen;
  if (ctxlen) memcpy(pre + 2, ctx, ctxlen);
  mldsa_compute_mu(mu, sk + 64, pre, 2 + ctxlen, m, mlen);
  return mldsa_sign_mu(p, sig, mu, rnd, sk);
}

int mldsa_verify(const mldsa_params *p, const uint8_t *sig, const uint8_t *m,
                 size_t mlen, const uint8_t *ctx, size_t ctxlen,
                 const uint8_t *pk) {
  uint8_t pre[2 + 255], mu[64], tr[64];
  if (ctxlen > 255) return -1;
  pre[0] = 0;
  pre[1] = (uint8_t)ctxlen;
  if (ctxlen) memcpy(pre + 2, ctx, ctxlen);
  shake256(tr, 64, pk, p->pk_len);
  mldsa_compute_mu(mu, tr, pre, 2 + ctxlen, m, mlen);
  return mldsa_verify_mu(p, sig, mu, pk);
}
/*[end]*/

int mldsa_keypair(const mldsa_params *p, uint8_t *pk, uint8_t *sk) {
  uint8_t xi[32];
  if (pq_randombytes(xi, 32)) return -1;
  int ret = mldsa_keypair_derand(p, pk, sk, xi);
  pq_zeroize(xi, sizeof xi);
  return ret;
}
