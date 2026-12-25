/* frodo.c - FrodoKEM: the same construction as ML-KEM, without the ring */
#include <string.h>
#include "../src/ct.h"
#include "../src/fips202.h"
#include "../src/pq.h"
#include "frodo.h"

#define NBAR FRODO_NBAR
#define MAXN FRODO_MAXN

static const uint16_t cdf640[13] = {4643,  13363, 20579, 25843, 29227,
                                    31145, 32103, 32525, 32689, 32745,
                                    32762, 32766, 32767};
static const uint16_t cdf976[11] = {5638,  15915, 23689, 28571, 31116, 32217,
                                    32613, 32731, 32760, 32766, 32767};
static const uint16_t cdf1344[7] = {9142,  23462, 30338, 32361,
                                    32725, 32765, 32767};

#define P(n, logq, b, len, tab, aes, xof)                                  \
  {n, logq, b, len, sizeof(tab) / 2, tab, aes, xof,                        \
   FRODO_SEEDA + (size_t)logq * n * NBAR / 8,                              \
   2 * (size_t)len + FRODO_SEEDA + (size_t)logq * n * NBAR / 8 +           \
       2 * (size_t)n * NBAR,                                               \
   (size_t)logq * (n + NBAR) * NBAR / 8 + 2 * (size_t)len}
const frodo_params frodo640 = P(640, 15, 2, 16, cdf640, 1, shake128);
const frodo_params frodo976 = P(976, 16, 3, 24, cdf976, 1, shake256);
const frodo_params frodo1344 = P(1344, 16, 4, 32, cdf1344, 1, shake256);
const frodo_params frodo640shake = P(640, 15, 2, 16, cdf640, 0, shake128);
const frodo_params frodo976shake = P(976, 16, 3, 24, cdf976, 0, shake256);
const frodo_params frodo1344shake = P(1344, 16, 4, 32, cdf1344, 0, shake256);

/*[sample]*/
/* Replace each 16-bit word by a sample from the noise distribution.
   The table is a cumulative distribution scaled by 2^15. */
static void sample(const frodo_params *p, uint16_t *s, size_t n) {
  for (size_t i = 0; i < n; i++) {
    uint16_t prnd = s[i] >> 1, sign = s[i] & 1, v = 0;
    for (unsigned j = 0; j + 1 < p->cdf_len; j++)
      v = (uint16_t)(v + ((uint16_t)(p->cdf[j] - prnd) >> 15));
    s[i] = (uint16_t)(((uint16_t)(0u - sign) ^ v) + sign);
  }
}
/*[end]*/

/*[pack]*/
/* logq bits of each entry, most significant bit first. */
static void pack(const frodo_params *p, uint8_t *r, const uint16_t *a,
                 size_t n) {
  unsigned acc = 0, have = 0;
  for (size_t i = 0; i < n; i++) {
    acc = acc << p->logq | (a[i] & ((1u << p->logq) - 1));
    have += p->logq;
    while (have >= 8) *r++ = (uint8_t)(acc >> (have -= 8));
  }
}

static void unpack(const frodo_params *p, uint16_t *a, const uint8_t *r,
                   size_t n) {
  unsigned acc = 0, have = 0;
  for (size_t i = 0; i < n; i++) {
    while (have < p->logq) acc = acc << 8 | *r++, have += 8;
    a[i] = (uint16_t)((acc >> (have -= p->logq)) & ((1u << p->logq) - 1));
  }
}
/*[end]*/

/*[encode]*/
/* Put `bits` message bits in the top of each entry, and take them back
   by rounding to the nearest multiple of q / 2^bits. */
static void encode(const frodo_params *p, uint16_t *c, const uint8_t *m) {
  unsigned shift = p->logq - p->bits, acc = 0, have = 0;
  for (unsigned i = 0; i < NBAR * NBAR; i++) {
    if (have < p->bits) acc |= (unsigned)*m++ << have, have += 8;
    c[i] = (uint16_t)((acc & ((1u << p->bits) - 1)) << shift);
    acc >>= p->bits;
    have -= p->bits;
  }
}

static void decode(const frodo_params *p, uint8_t *m, const uint16_t *c) {
  unsigned shift = p->logq - p->bits, acc = 0, have = 0;
  for (unsigned i = 0; i < NBAR * NBAR; i++) {
    unsigned v = ((c[i] & ((1u << p->logq) - 1)) + (1u << (shift - 1))) >> shift;
    acc |= (v & ((1u << p->bits) - 1)) << have;
    have += p->bits;
    if (have >= 8) *m++ = (uint8_t)acc, acc >>= 8, have -= 8;
  }
}
/*[end]*/

/*[genrow]*/
/* Row i of the n x n public matrix A. */
static void gen_row(const frodo_params *p, uint16_t *row, unsigned i,
                    const uint8_t *seed, const uint32_t *rk) {
  unsigned n = p->n;
  if (p->aes) {
    for (unsigned j = 0; j < n; j += 8) {      /* one AES block each  */
      memset(row + j, 0, 16);
      row[j] = (uint16_t)i;
      row[j + 1] = (uint16_t)j;
    }
    aes_ecb((uint8_t *)row, (const uint8_t *)row, n / 8, rk, 10);
  } else {
    uint8_t in[2 + FRODO_SEEDA];
    in[0] = (uint8_t)i;
    in[1] = (uint8_t)(i >> 8);
    memcpy(in + 2, seed, FRODO_SEEDA);
    shake128((uint8_t *)row, 2 * (size_t)n, in, sizeof in);
  }
}
/*[end]*/


#if defined(__x86_64__)
#include <immintrin.h>
/*[avx2]*/
/* Sixteen 16-bit lanes, and no reduction: arithmetic modulo 2^16 is
   what the vector unit does anyway. */
__attribute__((target("avx2"))) static uint16_t hsum(__m256i a) {
  __m128i s = _mm_add_epi16(_mm256_castsi256_si128(a),
                            _mm256_extracti128_si256(a, 1));
  s = _mm_add_epi16(s, _mm_srli_si128(s, 8));
  s = _mm_add_epi16(s, _mm_srli_si128(s, 4));
  s = _mm_add_epi16(s, _mm_srli_si128(s, 2));
  return (uint16_t)_mm_extract_epi16(s, 0);
}

/* One row of A against all eight columns of S: the row is loaded once
   and used eight times. */
__attribute__((target("avx2"))) static void row_as(uint16_t *b,
                                                   const uint16_t *row,
                                                   const uint16_t *s,
                                                   unsigned n) {
  __m256i acc[NBAR];
  for (unsigned k = 0; k < NBAR; k++) acc[k] = _mm256_setzero_si256();
  for (unsigned j = 0; j < n; j += 16) {
    __m256i a = _mm256_loadu_si256((const __m256i *)(row + j));
    for (unsigned k = 0; k < NBAR; k++) {
      __m256i t = _mm256_loadu_si256((const __m256i *)(s + k * n + j));
      acc[k] = _mm256_add_epi16(acc[k], _mm256_mullo_epi16(a, t));
    }
  }
  for (unsigned k = 0; k < NBAR; k++) b[k] = (uint16_t)(b[k] + hsum(acc[k]));
}

/* The transposed product is a rank-one update: one scalar times a row. */
__attribute__((target("avx2"))) static void row_sa(uint16_t *b,
                                                   const uint16_t *row,
                                                   const uint16_t *s,
                                                   unsigned n, unsigned j) {
  for (unsigned k = 0; k < NBAR; k++) {
    __m256i sj = _mm256_set1_epi16((short)s[k * n + j]);
    uint16_t *o = b + k * n;
    for (unsigned i = 0; i < n; i += 16) {
      __m256i t = _mm256_loadu_si256((const __m256i *)(row + i));
      __m256i u = _mm256_loadu_si256((const __m256i *)(o + i));
      _mm256_storeu_si256((__m256i *)(o + i),
                          _mm256_add_epi16(u, _mm256_mullo_epi16(sj, t)));
    }
  }
}
/*[end]*/
static int have_avx2(void) {
  static int v = -1;
  if (v < 0) v = __builtin_cpu_supports("avx2");
  return v;
}
#endif

/*[matmul]*/
/* B = A S + E, with A generated a row at a time.
   S and E are nbar x n and n x nbar; B comes out n x nbar. */
static void mul_as_e(const frodo_params *p, uint16_t *b, const uint16_t *s,
                     const uint16_t *e, const uint8_t *seed,
                     const uint32_t *rk) {
  unsigned n = p->n;
  uint16_t row[MAXN];
  memcpy(b, e, (size_t)n * NBAR * sizeof(uint16_t));
  for (unsigned i = 0; i < n; i++) {
    gen_row(p, row, i, seed, rk);
#if defined(__x86_64__)
    if (have_avx2()) {
      row_as(b + i * NBAR, row, s, n);
      continue;
    }
#endif
    for (unsigned k = 0; k < NBAR; k++) {
      uint16_t sum = 0;
      for (unsigned j = 0; j < n; j++) sum = (uint16_t)(sum + row[j] * s[k * n + j]);
      b[i * NBAR + k] = (uint16_t)(b[i * NBAR + k] + sum);
    }
  }
}

/* B' = S' A + E', where S' and E' are nbar x n.  Row j of A contributes
   a rank-one update, so the same row-at-a-time generation serves. */
static void mul_sa_e(const frodo_params *p, uint16_t *b, const uint16_t *s,
                     const uint16_t *e, const uint8_t *seed,
                     const uint32_t *rk) {
  unsigned n = p->n;
  uint16_t row[MAXN];
  memcpy(b, e, (size_t)n * NBAR * sizeof(uint16_t));
  for (unsigned j = 0; j < n; j++) {
    gen_row(p, row, j, seed, rk);
#if defined(__x86_64__)
    if (have_avx2()) {
      row_sa(b, row, s, n, j);
      continue;
    }
#endif
    for (unsigned k = 0; k < NBAR; k++) {
      uint16_t sj = s[k * n + j];
      uint16_t *o = b + k * n;
      for (unsigned i = 0; i < n; i++) o[i] = (uint16_t)(o[i] + sj * row[i]);
    }
  }
}
/*[end]*/

/* V = S' B + E'', all small: nbar x n times n x nbar. */
static void mul_sb_e(const frodo_params *p, uint16_t *v, const uint16_t *b,
                     const uint16_t *s, const uint16_t *e) {
  unsigned n = p->n, mask = (1u << p->logq) - 1;
  for (unsigned k = 0; k < NBAR; k++)
    for (unsigned i = 0; i < NBAR; i++) {
      uint16_t sum = e[k * NBAR + i];
      for (unsigned j = 0; j < n; j++)
        sum = (uint16_t)(sum + s[k * n + j] * b[j * NBAR + i]);
      v[k * NBAR + i] = (uint16_t)(sum & mask);
    }
}

/* W = B' S, with B' nbar x n and S held as nbar x n. */
static void mul_bs(const frodo_params *p, uint16_t *w, const uint16_t *b,
                   const uint16_t *s) {
  unsigned n = p->n, mask = (1u << p->logq) - 1;
  for (unsigned i = 0; i < NBAR; i++)
    for (unsigned j = 0; j < NBAR; j++) {
      uint16_t sum = 0;
      for (unsigned k = 0; k < n; k++)
        sum = (uint16_t)(sum + b[i * n + k] * s[j * n + k]);
      w[i * NBAR + j] = (uint16_t)(sum & mask);
    }
}

static void load_le(uint16_t *a, size_t n) {
  (void)a;
  (void)n; /* little-endian hosts only, as elsewhere in this library */
}

/*[keygen]*/
int frodo_keypair_derand(const frodo_params *p, uint8_t *pk, uint8_t *sk,
                         const uint8_t *rand) {
  unsigned n = p->n, len = p->len;
  uint16_t S[2 * MAXN * NBAR], *E = S + (size_t)n * NBAR;
  uint16_t B[MAXN * NBAR];
  uint8_t in[1 + 64];
  uint32_t rk[44];

  p->xof(pk, FRODO_SEEDA, rand + 3 * len, FRODO_SEEDA);   /* seed A    */
  if (p->aes) aes_expand(rk, pk, 16);

  in[0] = 0x5f;                                           /* domain    */
  memcpy(in + 1, rand + len, 2 * len);
  p->xof((uint8_t *)S, 2 * (size_t)n * NBAR * 2, in, 1 + 2 * len);
  load_le(S, 2 * (size_t)n * NBAR);
  sample(p, S, (size_t)n * NBAR);
  sample(p, E, (size_t)n * NBAR);
  mul_as_e(p, B, S, E, pk, rk);
  pack(p, pk + FRODO_SEEDA, B, (size_t)n * NBAR);

  memcpy(sk, rand, len);                                  /* s         */
  memcpy(sk + len, pk, p->pk_len);
  memcpy(sk + len + p->pk_len, S, 2 * (size_t)n * NBAR);
  p->xof(sk + len + p->pk_len + 2 * (size_t)n * NBAR, len, pk, p->pk_len);
  pq_zeroize(S, sizeof S);
  pq_zeroize(in, sizeof in);
  return 0;
}
/*[end]*/

/*[encaps]*/
int frodo_encaps_derand(const frodo_params *p, uint8_t *ct, uint8_t *ss,
                        const uint8_t *pk, const uint8_t *rand) {
  unsigned n = p->n, len = p->len, mu = NBAR * NBAR * p->bits / 8;
  size_t c1 = (size_t)p->logq * n * NBAR / 8;
  size_t c2 = (size_t)p->logq * NBAR * NBAR / 8;
  uint16_t Sp[(2 * MAXN + NBAR) * NBAR];
  uint16_t *Ep = Sp + (size_t)n * NBAR, *Epp = Sp + 2 * (size_t)n * NBAR;
  uint16_t Bp[MAXN * NBAR], B[MAXN * NBAR], V[NBAR * NBAR], C[NBAR * NBAR];
  uint8_t g2in[32 + 32 + 64], g2out[64 + 32], in[1 + 64], fin[32];
  uint32_t rk[44];

  p->xof(g2in, len, pk, p->pk_len);                       /* H(pk)     */
  memcpy(g2in + len, rand, mu + 2 * (size_t)len);         /* mu, salt  */
  p->xof(g2out, 2 * (size_t)len + len, g2in, len + mu + 2 * (size_t)len);

  if (p->aes) aes_expand(rk, pk, 16);
  in[0] = 0x96;
  memcpy(in + 1, g2out, 2 * len);
  p->xof((uint8_t *)Sp, (2 * (size_t)n + NBAR) * NBAR * 2, in, 1 + 2 * len);
  load_le(Sp, (2 * (size_t)n + NBAR) * NBAR);
  sample(p, Sp, (size_t)n * NBAR);
  sample(p, Ep, (size_t)n * NBAR);
  sample(p, Epp, NBAR * NBAR);

  mul_sa_e(p, Bp, Sp, Ep, pk, rk);
  pack(p, ct, Bp, (size_t)n * NBAR);
  unpack(p, B, pk + FRODO_SEEDA, (size_t)n * NBAR);
  mul_sb_e(p, V, B, Sp, Epp);
  encode(p, C, g2in + len);
  for (unsigned i = 0; i < NBAR * NBAR; i++)
    C[i] = (uint16_t)((C[i] + V[i]) & ((1u << p->logq) - 1));
  pack(p, ct + c1, C, NBAR * NBAR);
  memcpy(ct + c1 + c2, g2in + len + mu, 2 * (size_t)len);  /* salt     */

  memcpy(fin, g2out + 2 * len, len);                       /* k        */
  {
    keccak_ctx h;
    keccak_init(&h, p->len == 16 ? SHAKE128_RATE : SHAKE256_RATE);
    keccak_absorb(&h, ct, p->ct_len);
    keccak_absorb(&h, fin, len);
    keccak_finish(&h, 0x1f);
    keccak_squeeze(&h, ss, len);
    pq_zeroize(&h, sizeof h);
  }
  pq_zeroize(Sp, sizeof Sp);
  pq_zeroize(V, sizeof V);
  pq_zeroize(g2in, sizeof g2in);
  pq_zeroize(g2out, sizeof g2out);
  pq_zeroize(fin, sizeof fin);
  pq_zeroize(in, sizeof in);
  return 0;
}
/*[end]*/

/*[decaps]*/
int frodo_decaps(const frodo_params *p, uint8_t *ss, const uint8_t *ct,
                 const uint8_t *sk) {
  unsigned n = p->n, len = p->len, mu = NBAR * NBAR * p->bits / 8;
  size_t c1 = (size_t)p->logq * n * NBAR / 8;
  size_t c2 = (size_t)p->logq * NBAR * NBAR / 8;
  const uint8_t *pk = sk + len, *skS = pk + p->pk_len;
  const uint8_t *pkh = skS + 2 * (size_t)n * NBAR;
  uint16_t Sp[(2 * MAXN + NBAR) * NBAR];
  uint16_t *Ep = Sp + (size_t)n * NBAR, *Epp = Sp + 2 * (size_t)n * NBAR;
  uint16_t S[MAXN * NBAR], Bp[MAXN * NBAR], BBp[MAXN * NBAR], B[MAXN * NBAR];
  uint16_t W[NBAR * NBAR], C[NBAR * NBAR], CC[NBAR * NBAR];
  uint8_t g2in[32 + 32 + 64], g2out[64 + 32], in[1 + 64], fin[32];
  uint32_t rk[44];
  uint32_t bad;

  memcpy(S, skS, 2 * (size_t)n * NBAR);
  load_le(S, (size_t)n * NBAR);
  unpack(p, Bp, ct, (size_t)n * NBAR);
  unpack(p, C, ct + c1, NBAR * NBAR);
  mul_bs(p, W, Bp, S);
  for (unsigned i = 0; i < NBAR * NBAR; i++)
    W[i] = (uint16_t)((C[i] - W[i]) & ((1u << p->logq) - 1));
  decode(p, g2in + len, W);                               /* mu'       */

  memcpy(g2in, pkh, len);
  memcpy(g2in + len + mu, ct + c1 + c2, 2 * (size_t)len); /* salt      */
  p->xof(g2out, 2 * (size_t)len + len, g2in, len + mu + 2 * (size_t)len);

  if (p->aes) aes_expand(rk, pk, 16);
  in[0] = 0x96;
  memcpy(in + 1, g2out, 2 * len);
  p->xof((uint8_t *)Sp, (2 * (size_t)n + NBAR) * NBAR * 2, in, 1 + 2 * len);
  load_le(Sp, (2 * (size_t)n + NBAR) * NBAR);
  sample(p, Sp, (size_t)n * NBAR);
  sample(p, Ep, (size_t)n * NBAR);
  sample(p, Epp, NBAR * NBAR);
  mul_sa_e(p, BBp, Sp, Ep, pk, rk);
  unpack(p, B, pk + FRODO_SEEDA, (size_t)n * NBAR);
  mul_sb_e(p, CC, B, Sp, Epp);
  encode(p, C, g2in + len);
  for (unsigned i = 0; i < NBAR * NBAR; i++)
    CC[i] = (uint16_t)((CC[i] + C[i]) & ((1u << p->logq) - 1));
  for (size_t i = 0; i < (size_t)n * NBAR; i++)
    BBp[i] &= (uint16_t)((1u << p->logq) - 1);
  unpack(p, C, ct + c1, NBAR * NBAR);

  bad = ct_mask_nonzero(
      ct_differ((const uint8_t *)Bp, (const uint8_t *)BBp,
                2 * (size_t)n * NBAR) |
      ct_differ((const uint8_t *)C, (const uint8_t *)CC, 2 * NBAR * NBAR));
  memcpy(fin, sk, len);                                   /* s         */
  ct_cmov(fin, g2out + 2 * len, len, ~bad);               /* else k'   */
  {
    keccak_ctx h;
    keccak_init(&h, p->len == 16 ? SHAKE128_RATE : SHAKE256_RATE);
    keccak_absorb(&h, ct, p->ct_len);
    keccak_absorb(&h, fin, len);
    keccak_finish(&h, 0x1f);
    keccak_squeeze(&h, ss, len);
    pq_zeroize(&h, sizeof h);
  }
  pq_zeroize(Sp, sizeof Sp);
  pq_zeroize(S, sizeof S);
  pq_zeroize(W, sizeof W);
  pq_zeroize(g2in, sizeof g2in);
  pq_zeroize(g2out, sizeof g2out);
  pq_zeroize(fin, sizeof fin);
  pq_zeroize(in, sizeof in);
  return 0;
}
/*[end]*/

int frodo_keypair(const frodo_params *p, uint8_t *pk, uint8_t *sk) {
  uint8_t r[3 * 32 + FRODO_SEEDA];
  if (pq_randombytes(r, 3 * (size_t)p->len + FRODO_SEEDA)) return -1;
  int ret = frodo_keypair_derand(p, pk, sk, r);
  pq_zeroize(r, sizeof r);
  return ret;
}
int frodo_encaps(const frodo_params *p, uint8_t *ct, uint8_t *ss,
                 const uint8_t *pk) {
  uint8_t r[32 + 64];
  size_t need = NBAR * NBAR * p->bits / 8 + 2 * (size_t)p->len;
  if (pq_randombytes(r, need)) return -1;
  int ret = frodo_encaps_derand(p, ct, ss, pk, r);
  pq_zeroize(r, sizeof r);
  return ret;
}
