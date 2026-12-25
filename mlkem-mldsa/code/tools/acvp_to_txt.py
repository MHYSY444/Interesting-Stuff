#!/usr/bin/env python3
"""acvp_to_txt.py <json-files dir> <out> - flatten NIST ACVP vectors to lines"""
import sys, json, hashlib
root, out = sys.argv[1:3]
L = []
def load(d): return json.load(open(f'{root}/{d}/internalProjection.json'))['testGroups']
h = lambda s: s if s else '-'
for g in load('ML-KEM-keyGen-FIPS203'):
    for t in g['tests']: L.append(f"kg {g['parameterSet'][7:]} {t['d']} {t['z']} {t['ek']} {t['dk']}")
for g in load('ML-KEM-encapDecap-FIPS203'):
    n = g['parameterSet'][7:]; f = g['function']
    for t in g['tests']:
        if f == 'encapsulation': L.append(f"en {n} {t['ek']} {t['m']} {t['c']} {t['k']}")
        elif f == 'decapsulation':
            dk = t.get('dk') or g.get('dk'); L.append(f"de {n} {dk} {t['c']} {t['k']}")
        elif f == 'encapsulationKeyCheck': L.append(f"ec {n} {t['ek']} {int(t['testPassed'])}")
        elif f == 'decapsulationKeyCheck': L.append(f"dc {n} {t['dk']} {int(t['testPassed'])}")
OID = {'SHA2-224':4,'SHA2-256':1,'SHA2-384':2,'SHA2-512':3,'SHA2-512/224':5,'SHA2-512/256':6,'SHA3-224':7,'SHA3-256':8,'SHA3-384':9,'SHA3-512':10,'SHAKE-128':11,'SHAKE-256':12}
def ph(a, m):
    if a.startswith('SHAKE'): return getattr(hashlib, a.lower().replace('-', '_'))(m).digest(32 if a.endswith('128') else 64)
    return hashlib.new(a.lower().replace('sha2-', 'sha').replace('/', '_').replace('sha3-', 'sha3-'), m).digest()
def mprime(g, t):
    m = bytes.fromhex(t['message']); 
    if g['signatureInterface'] == 'internal': return m
    c = bytes.fromhex(t.get('context', ''))
    if g['preHash'] == 'pure': return bytes([0, len(c)]) + c + m
    a = t['hashAlg']
    return bytes([1, len(c)]) + c + bytes.fromhex('06096086480165030402%02x' % OID[a]) + ph(a, m)
def mu(g, t, pkhash):
    if g.get('externalMu'): return t['mu']
    return hashlib.shake_256(pkhash + mprime(g, t)).hexdigest(64)
for g in load('ML-DSA-keyGen-FIPS204'):
    for t in g['tests']: L.append(f"sk {g['parameterSet'][7:]} {t['seed']} {t['pk']} {t['sk']}")
for g in load('ML-DSA-sigGen-FIPS204'):
    for t in g['tests']:
        sk = t['sk']; L.append(f"si {g['parameterSet'][7:]} {sk} {mu(g, t, bytes.fromhex(sk)[64:128])} {t.get('rnd') or '00'*32} {t['signature']}")
for g in load('ML-DSA-sigVer-FIPS204'):
    for t in g['tests']:
        pk = t.get('pk') or g['pk']
        L.append(f"sv {g['parameterSet'][7:]} {pk} {mu(g, t, hashlib.shake_256(bytes.fromhex(pk)).digest(64))} {t['signature']} {int(t['testPassed'])}")
open(out, 'w').write('\n'.join(L) + '\n')
import collections; print(collections.Counter(l.split()[0] for l in L))
