#!/usr/bin/env python3
"""gen_keccak.py - Keccak-f[1600] kernels for x86-64 and AArch64.

Each round is produced as a plain list of instructions. A mixed kernel is
two such lists, on disjoint register files, merged by weave()."""
import itertools, os
here = os.path.dirname(os.path.abspath(__file__))

RHO = [0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39,
       41, 45, 15, 21, 8, 18, 2, 61, 56, 14]             # index x + 5y
def L(x, y): return x % 5 + 5 * (y % 5)
def PI(i): return L(i // 5, 2 * (i % 5) + 3 * (i // 5))  # lane i moves here
SRC = {PI(i): i for i in range(25)}

#[weave]
def weave(a, b):
    """Merge two independent streams, keeping each one's own order and
    spreading the shorter evenly through the longer."""
    out, i, j = [], 0, 0
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and i * len(b) <= j * len(a)):
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out
#[end]

# ---------------------------------------------------------------- AArch64
#[lazy]
def lazy_patterns():
    """Pending rotations p[lane] that one round maps to themselves."""
    for y0 in itertools.product(range(5), repeat=5):     # first lane of C[x]
        for ch in itertools.product((0, 1), repeat=5):   # base operand of D[x]
            q = [None] * 5
            q[4] = 0
            for _ in range(5):                           # propagate
                for X in range(5):
                    s = SRC[L(X, y0[X])]; x = s % 5
                    v = q[(x + 1) % 5] if ch[x] else q[(x - 1) % 5]
                    if v is not None and q[X] is None:
                        q[X] = (v + ch[x] + RHO[s]) % 64
            if None in q: continue
            pd = [(q[(x+1) % 5] + 1) % 64 if ch[x] else q[(x-1) % 5]
                  for x in range(5)]
            p = [(pd[SRC[i] % 5] + RHO[SRC[i]]) % 64 for i in range(25)]
            if all(p[L(x, y0[x])] == q[x] for x in range(5)):
                yield p, y0, ch, pd
#[end]

GPR = [f'x{i}' for i in list(range(18)) + list(range(19, 31))]
H, T = GPR[:25], GPR[25:]
def eor(d, a, b, r):
    r %= 64
    return f'eor  {d}, {a}, {b}' + (f', ror #{r}' if r else '')

SP_LANE, SP_RC, SP_VRC, SP_S = 0, 8, 16, 24      # stack slots

def zeros(sol):
    p, y0, ch, pd = sol
    n = 0
    for x in range(5):
        n += sum((p[L(x,y0[x])] - p[L(x,y)]) % 64 == 0 for y in range(5) if y != y0[x])
        n += sum((pd[x] - p[L(x,y)]) % 64 == 0 for y in range(5))
    return n
SOLS = list(lazy_patterns())
SOL = max(SOLS, key=zeros)

def arm_scalar_round():
    p, y0, ch, pd = SOL
    o = []
    q = [p[L(x, y0[x])] for x in range(5)]
    ys = [[y0[x]] + [y for y in range(5) if y != y0[x]] for x in range(5)]
    for x in range(5):
        a, b = L(x, ys[x][0]), L(x, ys[x][1])
        o.append(eor(T[x], H[a], H[b], q[x] - p[b]))
    for k in range(2, 5):
        for x in range(5):
            b = L(x, ys[x][k]); o.append(eor(T[x], T[x], H[b], q[x] - p[b]))
    f = 1                                        # lane that waits in memory
    o.append(f'str  {H[f]}, [sp, #{SP_LANE}]')
    def D(dst, x):
        l, r = (x - 1) % 5, (x + 1) % 5
        if ch[x]: o.append(eor(dst, T[r], T[l], q[r] + 1 - q[l]))
        else: o.append(eor(dst, T[l], T[r], q[l] - q[r] - 1))
    D(H[f], 1); D(T[2], 3); D(T[4], 0); D(T[1], 2); D(T[3], 4)
    o.append(f'mov  {T[0]}, {H[f]}')
    d = {1: T[0], 3: T[2], 0: T[4], 2: T[1], 4: T[3]}
    o.append(eor(H[0], d[0], H[0], pd[0] - p[0]))
    dst = f
    while True:
        s = SRC[dst]
        if s == f: break
        o.append(eor(H[dst], d[s % 5], H[s], pd[s % 5] - p[s])); dst = s
    o.append(f'ldr  {H[dst]}, [sp, #{SP_LANE}]')
    o.append(eor(H[dst], d[f % 5], H[dst], pd[f % 5] - p[f]))
    for y in range(5):
        for x in range(5):
            a, b, c = L(x, y), L(x + 1, y), L(x + 2, y)
            r = (p[c] - p[b]) % 64
            o.append(f'bic  {T[x]}, {H[c]}, {H[b]}' + (f', ror #{r}' if r else ''))
        for x in range(5):
            a, c = L(x, y), L(x + 2, y)
            o.append(eor(H[a], H[a], T[x], p[a] - p[c]))
    o += [f'ldr  {T[0]}, [sp, #{SP_RC}]', f'ldr  {T[1]}, [{T[0]}], #8',
          f'str  {T[0]}, [sp, #{SP_RC}]', eor(H[0], H[0], T[1], p[0])]
    return o

def arm_vec_round(sha3):
    o = []; V = lambda i: f'v{i}'
    c = [25, 26, 27, 28, 29]
    B = '.16b'
    if sha3:
        for x in range(5): o.append(f'eor3 v{c[x]}.16b, v{x}.16b, v{x+5}.16b, v{x+10}.16b')
        for x in range(5): o.append(f'eor3 v{c[x]}.16b, v{c[x]}.16b, v{x+15}.16b, v{x+20}.16b')
    else:
        for x in range(5): o.append(f'eor  v{c[x]}.16b, v{x}.16b, v{x+5}.16b')
        for k in (10, 15, 20):
            for x in range(5): o.append(f'eor  v{c[x]}.16b, v{c[x]}.16b, v{x+k}.16b')
    def D(dst, l, r):
        if sha3: o.append(f'rax1 v{dst}.2d, v{l}.2d, v{r}.2d')
        else:
            t = 31
            o.extend([f'add  v{t}.2d, v{r}.2d, v{r}.2d', f'sri  v{t}.2d, v{r}.2d, #63',
                      f'eor  v{dst}.16b, v{l}.16b, v{t}.16b'])
    D(30, c[0], c[2]); D(c[2], c[2], c[4]); D(c[4], c[4], c[1]); D(c[1], c[1], c[3]); D(c[3], c[3], c[0])
    d = {1: 30, 3: c[2], 0: c[4], 2: c[1], 4: c[3]}
    def E(dst, s):
        r = RHO[s]
        if sha3: o.append(f'xar  v{dst}.2d, v{s}.2d, v{d[s%5]}.2d, #{64-r}')
        else: o.extend([f'eor  v25.16b, v{s}.16b, v{d[s%5]}.16b',
                        f'shl  v{dst}.2d, v25.2d, #{r}', f'sri  v{dst}.2d, v25.2d, #{64-r}'])
    o.append(f'eor  v0.16b, v0.16b, v{d[0]}.16b')
    E(31, 1); dst = 1
    while SRC[dst] != 1: E(dst, SRC[dst]); dst = SRC[dst]
    o.append(f'mov  v{dst}.16b, v31.16b')
    for y in range(5):
        R = [5*y + x for x in range(5)]
        if sha3:
            o += [f'mov  v25.16b, v{R[0]}.16b', f'mov  v26.16b, v{R[1]}.16b']
            S = R + [25, 26]
            for x in range(5): o.append(f'bcax v{R[x]}.16b, v{R[x]}.16b, v{S[x+2]}.16b, v{S[x+1]}.16b')
        else:
            for x in range(5): o.append(f'bic  v{25+x}.16b, v{R[(x+2)%5]}.16b, v{R[(x+1)%5]}.16b')
            for x in range(5): o.append(f'eor  v{R[x]}.16b, v{R[x]}.16b, v{25+x}.16b')
    return o

def fn(name, arm=True):
    return [f'.globl SYM({name})', '.p2align 5', f'SYM({name}):']
ARM_SAVE = ['sub  sp, sp, #208'] + [f'stp  x{a}, x{a+1}, [sp, #{48 + 16*i}]' for i, a in enumerate(range(19, 31, 2))] + \
           [f'stp  d{a}, d{a+1}, [sp, #{144 + 16*i}]' for i, a in enumerate(range(8, 16, 2))]
ARM_REST = [l.replace('stp', 'ldp') for l in ARM_SAVE[1:]] + ['add  sp, sp, #208', 'ret']

def arm_load(reg):          # state at reg; pre-rotate into the lazy pattern
    p = SOL[0]; o = []
    seq = [i for i in range(25) if H[i] != reg]; last = H.index(reg)
    pairs = [(a, a + 1) for a in range(0, 24, 2)] + [(24,)]
    pairs.sort(key=lambda t: last in t)
    for t in pairs:
        o.append(f'ldp  {H[t[0]]}, {H[t[1]]}, [{reg}, #{8*t[0]}]' if len(t) == 2 else f'ldr  {H[t[0]]}, [{reg}, #{8*t[0]}]')
    return o + [f'ror  {H[i]}, {H[i]}, #{p[i]}' for i in range(25) if p[i]]
def arm_store(slot):
    p = SOL[0]
    o = [f'ror  {H[i]}, {H[i]}, #{(64 - p[i]) % 64}' for i in range(25) if p[i]]
    o.append(f'ldr  {T[0]}, [sp, #{slot}]')
    o += [f'stp  {H[a]}, {H[a+1]}, [{T[0]}, #{8*a}]' for a in range(0, 24, 2)] + [f'str  {H[24]}, [{T[0]}, #192]']
    return o

def arm_scalar():
    o = ['/* void keccak_f1600_arm(uint64_t s[25], const uint64_t *rc) */'] + fn('keccak_f1600_arm') + ARM_SAVE
    o += [f'str  x1, [sp, #{SP_RC}]', f'str  x0, [sp, #{SP_S}]'] + arm_load('x0') + ['1:'] + arm_scalar_round()
    o += [f'ldr  {T[1]}, [{T[0]}]', f'cbnz {T[1]}, 1b'] + arm_store(SP_S) + ARM_REST
    return o
def vload(a, b): return sum([[f'ldr  d{i}, [{a}], #8', f'ld1  {{v{i}.d}}[1], [{b}], #8'] for i in range(25)], [])
def vstore(a, b): return sum([[f'st1  {{v{i}.d}}[0], [{a}], #8', f'st1  {{v{i}.d}}[1], [{b}], #8'] for i in range(25)], [])
def arm_x2(sha3):
    n = 'keccak_x2_' + ('sha3' if sha3 else 'neon')
    o = [f'/* void {n}(uint64_t s0[25], uint64_t s1[25], const uint64_t *rc) */'] + fn(n) + ARM_SAVE
    o += ['mov  x3, x0', 'mov  x4, x1'] + vload('x3', 'x4') + ['1:'] + arm_vec_round(sha3)
    o += ['ld1r {v25.2d}, [x2], #8', 'eor  v0.16b, v0.16b, v25.16b', 'ldr  x3, [x2]', 'cbnz x3, 1b']
    return o + vstore('x0', 'x1') + ARM_REST
def arm_hybrid(sha3):
    n = 'keccak_x4_hybrid_' + ('sha3' if sha3 else 'neon')
    o = [f'/* void {n}(uint64_t s[100], const uint64_t *rc)',
         ' * states 0 and 1 in Neon registers; 2, then 3, in general registers */'] + fn(n) + ARM_SAVE
    o += [f'str  x1, [sp, #{SP_VRC}]', f'str  x1, [sp, #{SP_RC}]', f'str  x1, [sp, #40]',
          f'str  x0, [sp, #32]', 'mov  x3, x0', 'add  x4, x0, #200'] + vload('x3', 'x4')
    o += ['add  x0, x0, #400', f'str  x0, [sp, #{SP_S}]'] + ['2:'] + arm_load('x0') + ['1:']
    v = arm_vec_round(sha3); s = arm_scalar_round() + arm_scalar_round()
    o += weave(s, v)
    o += [f'ldr  {T[2]}, [sp, #{SP_VRC}]', f'ld1r {{v25.2d}}, [{T[2]}], #8',
          'eor  v0.16b, v0.16b, v25.16b', f'str  {T[2]}, [sp, #{SP_VRC}]',
          f'ldr  {T[1]}, [{T[0]}]', f'cbnz {T[1]}, 1b'] + arm_store(SP_S)
    o += ['ldr  x1, [sp, #40]', f'str  x1, [sp, #{SP_RC}]', 'ldr  x2, [sp, #32]',
          'ldr  x0, [sp, #24]', 'add  x0, x0, #200', f'str  x0, [sp, #{SP_S}]',
          'sub  x3, x0, x2', 'cmp  x3, #600', 'b.eq 2b',      # state 3 still to do
          'add  x0, x2, #200']
    return o + vstore('x2', 'x0') + ARM_REST

# ----------------------------------------------------------------- x86-64
#[x86round]
ROWS = [[SRC[L(x, y)] for x in range(5)] for y in range(5)]

def x86_scalar_round(a, b):
    """One round from memory at a to memory at b; 12 registers."""
    C = ['rax', 'rbx', 'rcx', 'rdx', 'rbp']
    D = ['r8', 'r9', 'r10', 'r11', 'r12']
    o = [f'mov  {C[x]}, [{a} + {8*x}]' for x in range(5)]
    o += [f'xor  {C[x]}, [{a} + {8*(x + 5*y)}]'
          for y in range(1, 5) for x in range(5)]
    for x in range(5):
        o += [f'rorx {D[x]}, {C[(x+1) % 5]}, 63',
              f'xor  {D[x]}, {C[(x+4) % 5]}']
    for y, row in enumerate(ROWS):
        for x, s in enumerate(row):
            o += [f'mov  {C[x]}, [{a} + {8*s}]', f'xor  {C[x]}, {D[s % 5]}']
            if RHO[s]: o.append(f'rorx {C[x]}, {C[x]}, {64 - RHO[s]}')
        for x in range(5):
            t = ['r13', 'r14'][x % 2]
            o += [f'andn {t}, {C[(x+1) % 5]}, {C[(x+2) % 5]}',
                  f'xor  {t}, {C[x]}']
            if x == y == 0: o.append(f'xor  {t}, [rsi]')
            o.append(f'mov  [{b} + {8*(x + 5*y)}], {t}')
    return o
#[end]

def x86_avx2_round(a, b, rc=None):
    C = [f'ymm{i}' for i in range(5)]; D = [f'ymm{i+5}' for i in range(5)]
    o = [f'vmovdqa {C[x]}, [{a} + {32*x}]' for x in range(5)]
    o += [f'vpxor {C[x]}, {C[x]}, [{a} + {32*(x + 5*y)}]' for y in range(1, 5) for x in range(5)]
    for x in range(5):
        r = C[(x+1) % 5]
        o += [f'vpsrlq ymm10, {r}, 63', f'vpaddq {D[x]}, {r}, {r}', f'vpor {D[x]}, {D[x]}, ymm10', f'vpxor {D[x]}, {D[x]}, {C[(x+4)%5]}']
    for y, row in enumerate(ROWS):
        for x, s in enumerate(row):
            o.append(f'vpxor {C[x]}, {D[s % 5]}, [{a} + {32*s}]')
            if RHO[s]: o += [f'vpsllq ymm10, {C[x]}, {RHO[s]}', f'vpsrlq {C[x]}, {C[x]}, {64-RHO[s]}', f'vpor {C[x]}, {C[x]}, ymm10']
        for x in range(5):
            t = f'ymm{11 + x % 2}'
            o += [f'vpandn {t}, {C[(x+1)%5]}, {C[(x+2)%5]}', f'vpxor {t}, {t}, {C[x]}']
            if x == y == 0: o += [f'vpbroadcastq ymm13, [{rc or "rsi"}]', f'vpxor {t}, {t}, ymm13']
            o.append(f'vmovdqa [{b} + {32*(x + 5*y)}], {t}')
    return o

def x86_avx512_round(w='ymm'):
    V = lambda i: f'{w}{i}'
    o = []; c = [25, 26, 27, 28, 29]
    for x in range(5): o += [f'vmovdqa64 {V(c[x])}, {V(x)}']
    for x in range(5): o += [f'vpternlogq {V(c[x])}, {V(x+5)}, {V(x+10)}, 0x96']
    for x in range(5): o += [f'vpternlogq {V(c[x])}, {V(x+15)}, {V(x+20)}, 0x96']
    def D(dst, l, r): o.extend([f'vprolq {V(31)}, {V(r)}, 1', f'vpxorq {V(dst)}, {V(l)}, {V(31)}'])
    D(30, c[0], c[2]); D(c[2], c[2], c[4]); D(c[4], c[4], c[1]); D(c[1], c[1], c[3]); D(c[3], c[3], c[0])
    d = {1: 30, 3: c[2], 0: c[4], 2: c[1], 4: c[3]}
    def E(dst, s): o.extend([f'vpxorq {V(25)}, {V(s)}, {V(d[s%5])}', f'vprolq {V(dst)}, {V(25)}, {RHO[s]}'])
    o.append(f'vpxorq {V(0)}, {V(0)}, {V(d[0])}')
    E(31, 1); dst = 1
    while SRC[dst] != 1: E(dst, SRC[dst]); dst = SRC[dst]
    o.append(f'vmovdqa64 {V(dst)}, {V(31)}')
    for y in range(5):
        R = [5*y + x for x in range(5)]; S = R + [25, 26]
        o += [f'vmovdqa64 {V(25)}, {V(R[0])}', f'vmovdqa64 {V(26)}, {V(R[1])}']
        for x in range(5): o.append(f'vpternlogq {V(R[x])}, {V(S[x+1])}, {V(S[x+2])}, 0xd2')
    o += [f'vpxorq {V(0)}, {V(0)}, [rsi]{{1to{4 if w == "ymm" else 8}}}']
    return o

PUSH = [f'push {r}' for r in ('rbx', 'rbp', 'r12', 'r13', 'r14', 'r15')]
POP = [f'pop  {r}' for r in ('r15', 'r14', 'r13', 'r12', 'rbp', 'rbx')]
STEP = ['add  rsi, 8']
def x86_scalar():
    o = ['/* void keccak_f1600_bmi2(uint64_t s[25], const uint64_t *rc) */'] + fn('keccak_f1600_bmi2') + PUSH + ['sub  rsp, 200', '1:']
    o += x86_scalar_round('rdi', 'rsp') + STEP + x86_scalar_round('rsp', 'rdi') + STEP
    return o + ['cmp  qword ptr [rsi], 0', 'jne  1b', 'add  rsp, 200'] + POP + ['ret']
FRAME = ['mov  rbp, rsp', 'and  rsp, -64', 'sub  rsp, 1088']
def x86_x4():
    o = ['/* void keccak_x4_avx2(uint64_t soa[100], const uint64_t *rc) */'] + fn('keccak_x4_avx2') + ['push rbp'] + FRAME + ['1:']
    o += x86_avx2_round('rdi', 'rsp') + STEP + x86_avx2_round('rsp', 'rdi') + STEP
    return o + ['cmp  qword ptr [rsi], 0', 'jne  1b', 'mov  rsp, rbp', 'pop  rbp', 'vzeroupper', 'ret']
def x86_x5():
    o = ['/* void keccak_x5_hybrid(uint64_t soa[100], const uint64_t *rc, uint64_t s[25]) */'] + fn('keccak_x5_hybrid') + PUSH + FRAME
    o += ['mov  [rsp + 1024], rbp', 'mov  r15, rdx', '1:']
    o += weave(x86_avx2_round('rdi', 'rsp'), x86_scalar_round('r15', 'rsp + 800')) + STEP
    o += weave(x86_avx2_round('rsp', 'rdi'), x86_scalar_round('rsp + 800', 'r15')) + STEP
    return o + ['cmp  qword ptr [rsi], 0', 'jne  1b', 'mov  rsp, [rsp + 1024]'] + POP + ['vzeroupper', 'ret']
def x86_512(w, n):
    o = [f'/* void keccak_x{n}_avx512(uint64_t soa[{25*n}], const uint64_t *rc) */'] + fn(f'keccak_x{n}_avx512')
    o += [f'vmovdqu64 {w}{i}, [rdi + {8*n*i}]' for i in range(25)] + ['1:'] + x86_avx512_round(w) + STEP
    return o + ['cmp  qword ptr [rsi], 0', 'jne  1b'] + [f'vmovdqu64 [rdi + {8*n*i}], {w}{i}' for i in range(25)] + ['vzeroupper', 'ret']

def x86_x5_512():
    n = 'keccak_x5_avx512_hybrid'
    o = [f'/* void {n}(uint64_t soa[100], const uint64_t *rc, uint64_t s[25]) */'] + fn(n) + PUSH + ['sub  rsp, 200', 'mov  r15, rdx']
    o += [f'vmovdqu64 ymm{i}, [rdi + {32*i}]' for i in range(25)] + ['1:']
    o += weave(x86_avx512_round('ymm'), x86_scalar_round('r15', 'rsp')) + STEP
    o += weave(x86_avx512_round('ymm'), x86_scalar_round('rsp', 'r15')) + STEP
    return o + ['cmp  qword ptr [rsi], 0', 'jne  1b'] + [f'vmovdqu64 [rdi + {32*i}], ymm{i}' for i in range(25)] + ['add  rsp, 200'] + POP + ['vzeroupper', 'ret']

def emit(path, head, funcs):
    with open(path, 'w') as f:
        f.write('/* generated by tools/gen_keccak.py */\n#include "../src/asm.h"\n' + head)
        for o in funcs:
            f.write('\n')
            for l in o:
                f.write((l if l[0] in './*' or l.endswith(':') or l.startswith(' *') or l.startswith('SYM') else '    ' + l) + '\n')
        f.write('END_FILE\n')

if __name__ == '__main__':
    emit(f'{here}/../arm/keccak.S', '.text\n#if !defined(__APPLE__)\n.arch armv8.2-a+sha3\n#endif\n',
         [arm_scalar(), arm_x2(0), arm_x2(1), arm_hybrid(0), arm_hybrid(1)])
    emit(f'{here}/../x86/keccak.S', '.intel_syntax noprefix\n.text\n', [x86_scalar(), x86_x4(), x86_x5(), x86_512('ymm', 4), x86_512('zmm', 8), x86_x5_512()])
    print('fixed points:', len(SOLS), ' unshifted operands:', zeros(SOL), 'q', [SOL[0][L(x, SOL[1][x])] for x in range(5)])
    for n, r in (('arm scalar', arm_scalar_round()), ('neon v8.0', arm_vec_round(0)), ('neon sha3', arm_vec_round(1)),
                 ('x86 scalar', x86_scalar_round('a','b')), ('x86 avx2', x86_avx2_round('a','b')), ('x86 avx512', x86_avx512_round())):
        print(f'{n:12s} {len(r)} instructions a round')
