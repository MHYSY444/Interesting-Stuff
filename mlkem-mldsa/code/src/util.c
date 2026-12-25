/* util.c - randomness and erasure */
#include <string.h>
#include <unistd.h>
#if defined(__APPLE__)
#include <sys/random.h>
#endif
#include "pq.h"
/*[zeroize]*/
void pq_zeroize(void *p, size_t len) {
  memset(p, 0, len);
  __asm__ __volatile__("" : : "r"(p) : "memory");
}

int pq_randombytes(uint8_t *buf, size_t len) {
  while (len) {                            /* getentropy: 256 at most */
    size_t n = len > 256 ? 256 : len;
    if (getentropy(buf, n)) return -1;
    buf += n;
    len -= n;
  }
  return 0;
}
/*[end]*/
