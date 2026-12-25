/* pq.h - public interface and back-end table */
#ifndef PQ_H
#define PQ_H
#include <stddef.h>
#include <stdint.h>

#define PQ_N 256
#define PQ_ALIGN __attribute__((aligned(64)))

/*[params]*/
typedef struct {
  unsigned k, eta1, du, dv;            /* eta2 is 2 in every set      */
  size_t ek_len, dk_len, ct_len;
} mlkem_params;

typedef struct {
  unsigned k, l, eta, tau, omega;
  int32_t beta, gamma1, gamma2;
  unsigned gamma1_bits, eta_bits, w1_bits;
  size_t ctilde_len, pk_len, sk_len, sig_len;
} mldsa_params;
/*[end]*/

extern const mlkem_params mlkem512, mlkem768, mlkem1024;
extern const mldsa_params mldsa44, mldsa65, mldsa87;

#define MLKEM_MAX_K 4
#define MLDSA_MAX_K 8
#define MLDSA_MAX_L 7

int mlkem_keypair_derand(const mlkem_params *p, uint8_t *ek, uint8_t *dk,
                         const uint8_t d[32], const uint8_t z[32]);
int mlkem_encaps_derand(const mlkem_params *p, uint8_t *ct, uint8_t ss[32],
                        const uint8_t *ek, const uint8_t m[32]);
int mlkem_decaps(const mlkem_params *p, uint8_t ss[32],
                 const uint8_t *dk, const uint8_t *ct);
int mlkem_keypair(const mlkem_params *p, uint8_t *ek, uint8_t *dk);
int mlkem_encaps(const mlkem_params *p, uint8_t *ct, uint8_t ss[32],
                 const uint8_t *ek);

int mldsa_keypair_derand(const mldsa_params *p, uint8_t *pk, uint8_t *sk,
                         const uint8_t xi[32]);
int mldsa_keypair(const mldsa_params *p, uint8_t *pk, uint8_t *sk);
void mldsa_compute_mu(uint8_t mu[64], const uint8_t tr[64],
                      const uint8_t *pre, size_t prelen,
                      const uint8_t *m, size_t mlen);
int mldsa_sign_mu(const mldsa_params *p, uint8_t *sig, const uint8_t mu[64],
                  const uint8_t rnd[32], const uint8_t *sk);
int mldsa_verify_mu(const mldsa_params *p, const uint8_t *sig,
                    const uint8_t mu[64], const uint8_t *pk);
int mldsa_sign(const mldsa_params *p, uint8_t *sig, const uint8_t *m,
               size_t mlen, const uint8_t *ctx, size_t ctxlen,
               const uint8_t *sk);
int mldsa_verify(const mldsa_params *p, const uint8_t *sig,
                 const uint8_t *m, size_t mlen, const uint8_t *ctx,
                 size_t ctxlen, const uint8_t *pk);

/*[backend]*/
typedef struct {
  const char *name;
  void (*keccak)(uint64_t s[25]);
  void (*keccak_x4)(uint64_t s[100]);          /* four states, in turn */

  void (*kem_ntt)(int16_t a[256]);             /* |in|<=q, |out|<q     */
  void (*kem_invntt)(int16_t a[256]);          /* times R/128, |out|<q */
  void (*kem_basemul_acc)(int16_t r[256], const int16_t *a,
                          const int16_t *b, const int16_t *bz,
                          unsigned k);         /* times 1/R            */
  void (*kem_mulcache)(int16_t bz[256], const int16_t b[256]);
  unsigned (*kem_rej)(int16_t *r, unsigned want,
                      const uint8_t *buf, size_t len);

  void (*dsa_ntt)(int32_t a[256]);             /* |in|<q, |out|<9q     */
  void (*dsa_invntt)(int32_t a[256]);          /* times R/256, |out|<q */
  void (*dsa_pointwise_acc)(int32_t r[256], const int32_t *a,
                            const int32_t *b, unsigned l);
  unsigned (*dsa_rej)(int32_t *r, unsigned want,
                      const uint8_t *buf, size_t len);
} pq_backend;
/*[end]*/

extern const pq_backend pq_backend_c;
#if defined(__x86_64__)
extern const pq_backend pq_backend_avx2, pq_backend_avx512;
#elif defined(__aarch64__)
extern const pq_backend pq_backend_neon, pq_backend_neon_sha3;
#endif
extern const pq_backend *pq_be;
void pq_select_best(void);                     /* run-time dispatch    */

int pq_randombytes(uint8_t *buf, size_t len);
void pq_zeroize(void *p, size_t len);
#endif
