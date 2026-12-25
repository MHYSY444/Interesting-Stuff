#!/usr/bin/env python3
"""mca.py - static throughput estimates of the AArch64 round bodies"""
import subprocess, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_keccak as g
def mca(body, cpu, ):
    src = '\n'.join(body) + '\n'
    r = subprocess.run(['llvm-mca', '-mtriple=aarch64', f'-mcpu={cpu}', '-mattr=+sha3', '-iterations=100'], input=src, capture_output=True, text=True)
    m = re.search(r'Total Cycles:\s+(\d+)', r.stdout)
    return int(m.group(1)) / 100 if m else None
s, v, h = g.arm_scalar_round(), g.arm_vec_round(0), g.arm_vec_round(1)
K = [('scalar', s, 1), ('neon x2', v, 2), ('sha3 x2', h, 2), ('neon mixed x4', g.weave(s + s, v), 4), ('sha3 mixed x4', g.weave(s + s, h), 4),
     ('neon mixed x3', g.weave(s, v), 3), ('neon seq x4', s + s + v, 4)]
for c in ['cortex-a55', 'cortex-a76', 'cortex-a78', 'neoverse-n1', 'neoverse-n2', 'neoverse-v1', 'neoverse-v2']:
    print(c, *[f'{n}: {24 * mca(b, c) / w:.0f}' for n, b, w in K], sep=' | ')
