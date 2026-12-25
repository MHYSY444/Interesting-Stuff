/* fips202.c - Keccak-f[1600], SHA-3 and SHAKE */
#include "fips202.h"
#include <string.h>
#include "pq.h"

const uint64_t keccak_rc[32] __attribute__((aligned(256))) = {
    0x0000000000000001, 0x0000000000008082, 0x800000000000808a,
    0x8000000080008000, 0x000000000000808b, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009, 0x000000000000008a,
    0x0000000000000088, 0x0000000080008009, 0x000000008000000a,
    0x000000008000808b, 0x800000000000008b, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800a, 0x800000008000000a, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008};

/*[perm]*/
#define ROL(x, n) (((x) << (n)) | ((x) >> (64 - (n))))

/* chi on one output row, from five rotated lanes */
#define ROW(o, y, b0, b1, b2, b3, b4)          \
  do {                                         \
    uint64_t t0 = b0, t1 = b1, t2 = b2;        \
    uint64_t t3 = b3, t4 = b4;                 \
    o[5 * y + 0] = t0 ^ (~t1 & t2);            \
    o[5 * y + 1] = t1 ^ (~t2 & t3);            \
    o[5 * y + 2] = t2 ^ (~t3 & t4);            \
    o[5 * y + 3] = t3 ^ (~t4 & t0);            \
    o[5 * y + 4] = t4 ^ (~t0 & t1);            \
  } while (0)

static inline void keccak_round(uint64_t o[25], const uint64_t a[25],
                                uint64_t rc) {
  uint64_t c[5], d0, d1, d2, d3, d4;
  for (int x = 0; x < 5; x++)
    c[x] = a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20];
  d0 = c[4] ^ ROL(c[1], 1);
  d1 = c[0] ^ ROL(c[2], 1);
  d2 = c[1] ^ ROL(c[3], 1);
  d3 = c[2] ^ ROL(c[4], 1);
  d4 = c[3] ^ ROL(c[0], 1);
  ROW(o, 0, (a[0] ^ d0), ROL(a[6] ^ d1, 44), ROL(a[12] ^ d2, 43),
      ROL(a[18] ^ d3, 21), ROL(a[24] ^ d4, 14));
  ROW(o, 1, ROL(a[3] ^ d3, 28), ROL(a[9] ^ d4, 20), ROL(a[10] ^ d0, 3),
      ROL(a[16] ^ d1, 45), ROL(a[22] ^ d2, 61));
  ROW(o, 2, ROL(a[1] ^ d1, 1), ROL(a[7] ^ d2, 6), ROL(a[13] ^ d3, 25),
      ROL(a[19] ^ d4, 8), ROL(a[20] ^ d0, 18));
  ROW(o, 3, ROL(a[4] ^ d4, 27), ROL(a[5] ^ d0, 36), ROL(a[11] ^ d1, 10),
      ROL(a[17] ^ d2, 15), ROL(a[23] ^ d3, 56));
  ROW(o, 4, ROL(a[2] ^ d2, 62), ROL(a[8] ^ d3, 55), ROL(a[14] ^ d4, 39),
      ROL(a[15] ^ d0, 41), ROL(a[21] ^ d1, 2));
  o[0] ^= rc;
}

void keccak_f1600_c(uint64_t s[25]) {
  uint64_t t[25];
  for (int r = 0; r < 24; r += 2) {
    keccak_round(t, s, keccak_rc[r]);
    keccak_round(s, t, keccak_rc[r + 1]);
  }
}
/*[end]*/

void keccak_f1600_x4_c(uint64_t s[100]) {
  for (int i = 0; i < 4; i++) pq_be->keccak(s + 25 * i);
}

/*[sponge]*/
static inline void xor_byte(uint64_t *s, unsigned i, uint8_t b) {
  s[i >> 3] ^= (uint64_t)b << (8 * (i & 7));
}

void keccak_init(keccak_ctx *c, unsigned rate) {
  memset(c, 0, sizeof *c);
  c->rate = rate;
}

void keccak_absorb(keccak_ctx *c, const uint8_t *in, size_t len) {
  while (len) {
    if (len >= 8 && c->pos % 8 == 0) {     /* a whole lane at a time  */
      uint64_t w;
      memcpy(&w, in, 8);                   /* little-endian hosts     */
      c->s[c->pos / 8] ^= w;
      c->pos += 8, in += 8, len -= 8;
    } else {
      xor_byte(c->s, c->pos++, *in++);
      len--;
    }
    if (c->pos == c->rate) {
      pq_be->keccak(c->s);
      c->pos = 0;
    }
  }
}

void keccak_finish(keccak_ctx *c, uint8_t domain) {
  xor_byte(c->s, c->pos, domain);          /* 0x1f SHAKE, 0x06 SHA-3 */
  xor_byte(c->s, c->rate - 1, 0x80);
  c->pos = c->rate;                        /* first squeeze permutes */
}

void keccak_squeeze(keccak_ctx *c, uint8_t *out, size_t len) {
  while (len) {
    if (c->pos == c->rate) {
      pq_be->keccak(c->s);
      c->pos = 0;
    }
    if (len >= 8 && c->pos % 8 == 0) {     /* a whole lane at a time  */
      memcpy(out, (const uint8_t *)c->s + c->pos, 8);
      c->pos += 8, out += 8, len -= 8;
    } else {
      *out++ = (uint8_t)(c->s[c->pos >> 3] >> (8 * (c->pos & 7)));
      c->pos++;
      len--;
    }
  }
}
/*[end]*/

static void oneshot(unsigned rate, uint8_t dom, uint8_t *out, size_t outlen,
                    const uint8_t *in, size_t len) {
  keccak_ctx c;
  keccak_init(&c, rate);
  keccak_absorb(&c, in, len);
  keccak_finish(&c, dom);
  keccak_squeeze(&c, out, outlen);
  pq_zeroize(&c, sizeof c);
}
void shake128(uint8_t *o, size_t ol, const uint8_t *in, size_t len) {
  oneshot(SHAKE128_RATE, 0x1f, o, ol, in, len);
}
void shake256(uint8_t *o, size_t ol, const uint8_t *in, size_t len) {
  oneshot(SHAKE256_RATE, 0x1f, o, ol, in, len);
}
void sha3_256(uint8_t o[32], const uint8_t *in, size_t len) {
  oneshot(SHA3_256_RATE, 0x06, o, 32, in, len);
}
void sha3_512(uint8_t o[64], const uint8_t *in, size_t len) {
  oneshot(SHA3_512_RATE, 0x06, o, 64, in, len);
}

/*[x4]*/
/* Absorb four equal-length strings, each shorter than one block. */
void shake_x4_absorb(keccak_x4_ctx *c, unsigned rate,
                     const uint8_t *const in[4], size_t len) {
  memset(c, 0, sizeof *c);
  for (int j = 0; j < 4; j++) {
    uint64_t *s = c->s + 25 * j;
    for (size_t i = 0; i < len; i++) xor_byte(s, (unsigned)i, in[j][i]);
    xor_byte(s, (unsigned)len, 0x1f);
    xor_byte(s, rate - 1, 0x80);
  }
}

void shake_x4_squeezeblocks(keccak_x4_ctx *c, unsigned rate,
                            uint8_t *const out[4], size_t nblocks) {
  for (size_t b = 0; b < nblocks; b++) {
    pq_be->keccak_x4(c->s);
    for (int j = 0; j < 4; j++)            /* little-endian hosts only */
      memcpy(out[j] + b * rate, c->s + 25 * j, rate);
  }
}
/*[end]*/
