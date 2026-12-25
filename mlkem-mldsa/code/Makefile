# make            build for this machine
# make check      kernel tests, then the NIST ACVP vectors
# make bench      timings
# make scalar     the general-register ML-DSA NTTs
# make check KAT=<dir>  adds the FrodoKEM known-answer tests
# make ct         valgrind: no branch or address depends on a secret
# make arm        cross-compile and test under qemu (Linux x86 host)
CC     ?= cc
CFLAGS ?= -O3
CFLAGS += -std=gnu11 -Wall -Wextra
FRODO = frodo/frodo.c frodo/aes.c
SRC  = src/fips202.c src/util.c src/mlkem.c src/mlkem_ntt.c src/mldsa.c \
       src/mldsa_ntt.c src/backend_c.c src/zetas.c
X86  = x86/backend_x86.c x86/consts.c x86/kem_ntt.S x86/dsa_ntt.S x86/keccak.S
ARM  = arm/backend_arm.c arm/consts.c arm/kem_ntt.S arm/dsa_ntt.S arm/keccak.S
HDR  = $(wildcard src/*.h) frodo/frodo.h
ARCH := $(shell uname -m)
ifeq ($(ARCH),x86_64)
ASM = $(X86)
else
ASM = $(ARM)
endif
BIN = build/test_kernels build/test_acvp build/test_frodo build/bench

all: $(BIN)
build/%: test/%.c $(SRC) $(FRODO) $(ASM) $(HDR)
	@mkdir -p build
	$(CC) $(CFLAGS) -o $@ $(SRC) $(FRODO) $(ASM) $<
# FrodoKEM known-answer tests; KAT=<dir> holds the .rsp files from
# https://github.com/microsoft/PQCrypto-LWEKE (FrodoKEM/KAT)
KAT ?= test/kat
check: all
	build/test_kernels
	build/test_acvp test/acvp.txt c
	build/test_acvp test/acvp.txt
	build/test_frodo $(KAT)
bench: all
	build/bench
ifeq ($(ARCH),x86_64)
SCA = x86/dsa_ntt_scalar.S
else
SCA = arm/dsa_ntt_scalar.S
endif
scalar:
	@mkdir -p build
	$(CC) $(CFLAGS) -fno-tree-vectorize -o build/scalar test/scalar.c \
	  src/mldsa_ntt.c src/zetas.c src/plantard.c $(SCA)
	build/scalar
ct:
	@mkdir -p build
	$(CC) $(CFLAGS) -g -o build/test_ct $(SRC) $(FRODO) $(ASM) test/test_ct.c
	valgrind -q --error-exitcode=1 build/test_ct kem c
	valgrind -q --error-exitcode=1 build/test_ct kem
	valgrind -q build/test_ct dsa
gen:
	python3 tools/gen_zetas.py
	python3 tools/gen_keccak.py
ACC = aarch64-linux-gnu-gcc -static -march=armv8-a
arm:
	@mkdir -p build
	$(ACC) $(CFLAGS) -o build/arm_kernels $(SRC) $(FRODO) $(ARM) test/test_kernels.c
	$(ACC) $(CFLAGS) -o build/arm_acvp $(SRC) $(FRODO) $(ARM) test/test_acvp.c
	$(ACC) $(CFLAGS) -o build/arm_frodo $(SRC) $(FRODO) $(ARM) test/test_frodo.c
	qemu-aarch64-static build/arm_kernels
	qemu-aarch64-static build/arm_acvp test/acvp.txt neon
	qemu-aarch64-static build/arm_acvp test/acvp.txt sha3
	qemu-aarch64-static build/arm_frodo $(ARMKAT)
clean:
	rm -rf build
.PHONY: all check bench scalar ct gen arm clean
profile:                # x86-64 only: time spent in each kernel group
	@mkdir -p build
	$(CC) $(CFLAGS) -o build/profile test/profile.c $(SRC) $(FRODO) $(X86)
	build/profile
.PHONY: profile
