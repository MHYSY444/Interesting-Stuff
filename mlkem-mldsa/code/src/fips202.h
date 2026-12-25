#ifndef FIPS202_H
#define FIPS202_H
#include <stddef.h>
#include <stdint.h>
#define SHAKE128_RATE 168
#define SHAKE256_RATE 136
#define SHA3_256_RATE 136
#define SHA3_512_RATE 72

/*[ctx]*/
typedef struct {
  uint64_t s[25];
  unsigned rate, pos;                  /* pos: next byte in the block */
} keccak_ctx;

void keccak_init(keccak_ctx *c, unsigned rate);
void keccak_absorb(keccak_ctx *c, const uint8_t *in, size_t len);
void keccak_finish(keccak_ctx *c, uint8_t domain);
void keccak_squeeze(keccak_ctx *c, uint8_t *out, size_t len);
/*[end]*/
void shake128(uint8_t *out, size_t outlen, const uint8_t *in, size_t len);
void shake256(uint8_t *out, size_t outlen, const uint8_t *in, size_t len);
void sha3_256(uint8_t out[32], const uint8_t *in, size_t len);
void sha3_512(uint8_t out[64], const uint8_t *in, size_t len);

/* Four SHAKE instances in step. */
typedef struct { uint64_t s[100]; } __attribute__((aligned(64))) keccak_x4_ctx;
void shake_x4_absorb(keccak_x4_ctx *c, unsigned rate,
                     const uint8_t *const in[4], size_t len);
void shake_x4_squeezeblocks(keccak_x4_ctx *c, unsigned rate,
                            uint8_t *const out[4], size_t nblocks);
void keccak_f1600_c(uint64_t s[25]);
void keccak_f1600_x4_c(uint64_t s[100]);
extern const uint64_t keccak_rc[32];
#endif
