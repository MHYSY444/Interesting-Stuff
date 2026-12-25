#!/usr/bin/env python3
"""mca_ntt.py - static estimates for the Neon loops, from the object file"""
import subprocess, re, sys
def loops(obj, fn):
    t = subprocess.run(['aarch64-linux-gnu-objdump', '-d', '--no-show-raw-insn', obj], capture_output=True, text=True).stdout
    body = re.search(r'<%s>:\n(.*?)(\n\n|\Z)' % fn, t, re.S).group(1)
    ins = [re.match(r'\s*([0-9a-f]+):\s+(.*?)(\s*//.*)?$', l) for l in body.split('\n')]
    ins = [(int(m.group(1), 16), re.sub(r'\s*<.*>', '', m.group(2)).replace('\t', ' ')) for m in ins if m]
    ad = {a: i for i, (a, _) in enumerate(ins)}
    out = []
    for i, (a, x) in enumerate(ins):
        m = re.match(r'b\.ne ([0-9a-f]+)', x)
        if m and int(m.group(1), 16) <= a: out.append([y for _, y in ins[ad[int(m.group(1), 16)]:i]])
    return out
def mca(body, cpu, it=50):
    r = subprocess.run(['llvm-mca', '-mtriple=aarch64', f'-mcpu={cpu}', f'-iterations={it}'], input='\n'.join(body) + '\n', capture_output=True, text=True)
    return int(re.search(r'Total Cycles:\s+(\d+)', r.stdout).group(1)) / it
for obj, fn, it in (('/tmp/kem_ntt.o', 'kem_ntt_neon', (4, 8)), ('/tmp/kem_ntt.o', 'kem_invntt_neon', (8, 4)), ('/tmp/dsa_ntt.o', 'dsa_ntt_neon', (8, 8)), ('/tmp/dsa_ntt.o', 'dsa_invntt_neon', (8, 8))):
    L = loops(obj, fn)
    print(fn, 'instr', sum(len(b) * n for b, n in zip(L, it)), *[f'{c}: {sum(mca(b, c) * n for b, n in zip(L, it)):.0f}' for c in ('cortex-a55', 'neoverse-n1', 'neoverse-n2', 'neoverse-v1', 'neoverse-v2')], sep=' | ')
