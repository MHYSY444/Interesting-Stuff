/* frodo.h - FrodoKEM (draft-longa-cfrg-frodokem), the salted variant */
#ifndef FRODO_H
#define FRODO_H
#include <stddef.h>
#include <stdint.h>

/*[params]*/
typedef struct {
  unsigned n;              /* lattice dimension: 640, 976 or 1344     */
  unsigned logq;           /* 15 or 16; q is a power of two           */
  unsigned bits;           /* message bits per matrix entry           */
  unsigned len;            /* shared secret and seed length in bytes  */
  unsigned cdf_len;        /* entries in the noise table              */
  const uint16_t *cdf;     /* cumulative distribution, scaled by 2^15 */
  int aes;                 /* 1: A from AES-128.  0: A from SHAKE128  */
  void (*xof)(uint8_t *, size_t, const uint8_t *, size_t);
  size_t pk_len, sk_len, ct_len;
} frodo_params;
/*[end]*/

#define FRODO_NBAR 8
#define FRODO_MAXN 1344
#define FRODO_SEEDA 16

extern const frodo_params frodo640, frodo976, frodo1344;
extern const frodo_params frodo640shake, frodo976shake, frodo1344shake;

int frodo_keypair_derand(const frodo_params *p, uint8_t *pk, uint8_t *sk,
                         const uint8_t *rand);   /* 2*len + 16 bytes  */
int frodo_encaps_derand(const frodo_params *p, uint8_t *ct, uint8_t *ss,
                        const uint8_t *pk, const uint8_t *rand);
int frodo_decaps(const frodo_params *p, uint8_t *ss, const uint8_t *ct,
                 const uint8_t *sk);
int frodo_keypair(const frodo_params *p, uint8_t *pk, uint8_t *sk);
int frodo_encaps(const frodo_params *p, uint8_t *ct, uint8_t *ss,
                 const uint8_t *pk);

/* AES-128 and AES-256 in ECB mode, over public data only. */
void aes_expand(uint32_t *rk, const uint8_t *key, unsigned bytes);
void aes_ecb(uint8_t *out, const uint8_t *in, size_t blocks,
             const uint32_t *rk, unsigned rounds);
void aes_ecb_c(uint8_t *out, const uint8_t *in, size_t blocks,
               const uint32_t *rk, unsigned rounds);
#endif
