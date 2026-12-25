/* asm.h - the few differences between ELF and Mach-O */
#if defined(__APPLE__)
#define SYM(x) _##x
#define END_FILE
#else
#define SYM(x) x
#define END_FILE .section .note.GNU-stack,"",%progbits
#endif
