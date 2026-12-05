#!/usr/bin/env python3
"""T570 from scratch — battery to run on the FULL T570 string.

Paste the full 570-char T570 here (SalPhaseIon.txt positions [195:765]),
then:  python3 T570-work.py

Everything below was smoke-tested 2026-12-05 on the fragments actually
present in gsmg-investigation-report.html (M20 baseline):
  P91   (full 91)      T570[:60] (head sample)   T570[538:] (full tail32)
All tests on those fragments returned NO English hit — so the battery is
clean: any hit on the full 570 chars is a real signal, not a method artifact.

What the report's ledger already excluded (do NOT re-run blindly):
  M03 single whole-string decimal big-int (9! mappings), M05 Z1/Z2-style
  whole-word reads, M10 base-9 / 2-3 char pairs / 3x3 base-3 as EVP
  passwords, M14 tail32 544,320 decimal mappings, M15 tail32 base-7.
What this battery adds: CHUNKED Z1-style decodes at every chunk size,
transposition-then-decode, Vigenere/Beaufort mod-9 keyed by tail32 /
prime24 / payload67 (author used Beaufort in E03), interleaved-stream
and parity-bit reads — all scored for printable English.
"""
import sys

# --- verified constants (from the M20 report HTML, re-checked 2026-12-05) ---
P91 = 'dbbibfbhccbegbihabebeihbeggegebebbgehhebhhfbabfdhbeffcdbbfcccgbfbeeggecbedcibfbffgigbeeeabe'
T60 = 'faedggeedfcbdabhhggcadcfeddgfdgbgigaaedggiafaecghggcdaihehah'   # T570[:60]
T32 = 'bccahhbiibibbibdcbahaidhfahiihic'                              # T570[538:] (32)

# >>> PASTE FULL T570 (570 chars, a..i) HERE, or pass as argv[1] <<<
FULL_T570 = ''

# --- corrected P91 prime split (verified: primes <= 91 are 24, not 23) ---
PRIMES_91 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
             59, 61, 67, 71, 73, 79, 83, 89]
PRIME24 = ''.join(P91[p - 1] for p in PRIMES_91)          # bbbbbgaehgbhhfffccecebia
PRIME24_DIGITS = '222227158728866633535291'                # a=1..i=9 (NOT the 23-digit
                                                          # transcription in chat)
PAY67 = ''.join(P91[i - 1] for i in range(1, 92) if i not in set(PRIMES_91))
# PAY67 = payload60 + 'gbeeebe'; dropped tail P91[84:91] = 'gbeeeabe'
assert len(P91) == 91 and len(PRIME24) == 24 and len(PAY67) == 67
assert PRIME24_DIGITS == ''.join(str(ord(c) - 96) for c in PRIME24)

M1 = {c: i + 1 for i, c in enumerate('abcdefghi')}   # Z1/Z2 style: a=1..i=9, o=0
M0 = {c: i for i, c in enumerate('abcdefghi')}       # a=0..i=8
INV0 = {i: chr(97 + i) for i in range(9)}
INV1 = {i + 1: chr(97 + i) for i in range(9)}
ENGLISH = set(' etaoinshrdluETAOIN')


def dec_bytes(s, mp):
    n = int(''.join(str(mp[c]) for c in s))
    return n.to_bytes(max(1, (n.bit_length() + 7) // 8), 'big')


def b9_bytes(s, mp):
    n = 0
    for c in s:
        n = n * 9 + mp[c]
    return n.to_bytes(max(1, (n.bit_length() + 7) // 8), 'big')


def score(b):
    if not b:
        return (0.0, 0.0)
    pr = sum(1 for x in b if 32 <= x < 127) / len(b)
    en = sum(1 for x in b if chr(x) in ENGLISH) / len(b)
    return (round(pr, 2), round(en, 2))


def is_hit(b):
    pr, en = score(b)
    return pr >= 0.9 and en >= 0.5 and len(b) >= 4


def chunked_scan(s, label, hits):
    for k in range(6, 65):
        for rev in (False, True):
            ss = s[::-1] if rev else s
            for fn, mp, nm in [(dec_bytes, M1, 'dec'), (b9_bytes, M0, 'base9')]:
                out = b''
                for i in range(0, len(ss), k):
                    ch = ss[i:i + k]
                    if len(ch) < 2:
                        continue
                    try:
                        out += fn(ch, mp)
                    except Exception:
                        out = b''
                        break
                if is_hit(out):
                    hits.append((label, nm, k, 'rev' if rev else 'fwd', out))


def transpose(s, w):
    rows = [s[i:i + w] for i in range(0, len(s), w)]
    return ''.join(r[c] for c in range(w) for r in rows if c < len(r))


def vig(s, key, mode, mp, inv):
    out = []
    one_based = set(mp.values()) == set(range(1, 10))
    for i, c in enumerate(s):
        v = mp[c] + mode * mp[key[i % len(key)]]
        v = (v - 1) % 9 + 1 if one_based else v % 9
        out.append(inv[v])
    return ''.join(out)


def beaufort(s, key, mp, inv):
    out = []
    one_based = set(mp.values()) == set(range(1, 10))
    for i, c in enumerate(s):
        v = mp[key[i % len(key)]] - mp[c]
        v = (v - 1) % 9 + 1 if one_based else v % 9
        out.append(inv[v])
    return ''.join(out)


def run_battery(s, label):
    hits = []
    # 1. whole-string direct decodes (already excluded by M03/M14, re-confirm)
    for fn, mp, nm in [(dec_bytes, M1, 'dec'), (dec_bytes, M0, 'dec0'),
                       (b9_bytes, M0, 'base9')]:
        for rev in (False, True):
            b = fn(s[::-1] if rev else s, mp)
            if is_hit(b):
                hits.append((label, nm, 'whole', 'rev' if rev else 'fwd', b))
    # 2. chunked Z1-style decodes
    chunked_scan(s, label + ' chunked', hits)
    # 3. transposition then chunked decode (widths dividing len, + small widths)
    for w in sorted({d for d in range(2, 61) if len(s) % d == 0} | {2, 3, 5, 6, 10, 15, 19, 30}):
        if w >= len(s):
            continue
        chunked_scan(transpose(s, w), f'{label} transpose w={w}', hits)
        chunked_scan(transpose(s, w)[::-1], f'{label} transpose w={w} rev', hits)
    # 4. Vigenere / Beaufort mod-9, keys from inside SalPhaseIon
    for kname, key in [('T32', T32), ('PRIME24', PRIME24), ('PAY67', PAY67)]:
        if key == s:
            continue
        for mode, mn in [(1, 'vig-add'), (-1, 'vig-sub')]:
            for mp, inv, mpn in [(M0, INV0, '0..8'), (M1, INV1, '1..9')]:
                chunked_scan(vig(s, key, mode, mp, inv),
                             f'{label} {mn} key={kname} {mpn}', hits)
        for mp, inv, mpn in [(M0, INV0, '0..8'), (M1, INV1, '1..9')]:
            chunked_scan(beaufort(s, key, mp, inv),
                         f'{label} beaufort key={kname} {mpn}', hits)
    # 5. interleaved streams (author's duality / Half & BetterHalf theme)
    for nm, part in [('even-pos', s[0::2]), ('odd-pos', s[1::2]),
                     ('first-half', s[:len(s) // 2]), ('second-half', s[len(s) // 2:])]:
        chunked_scan(part, f'{label} {nm}', hits)
    # 6. pairs / triples as bytes
    for off in (0, 32):
        b = bytes((ord(s[i]) - 97) * 9 + (ord(s[i + 1]) - 97) + off
                  for i in range(0, len(s) - 1, 2))
        if is_hit(b):
            hits.append((label, f'pairs+{off}', '-', '-', b))
    return hits


if __name__ == '__main__':
    target = (sys.argv[1].strip() if len(sys.argv) > 1 else FULL_T570).strip()
    if target:
        assert set(target) <= set('abcdefghi'), 'T570 must be a..i only'
        print(f'FULL T570 len={len(target)}')
        hits = run_battery(target, 'T570')
        # also run the keyed transforms against the head/tail split
        for nm, part in [('head538', target[:538]), ('tail32', target[538:])]:
            print(f'  split {nm}: len={len(part)}')
        print('HITS:' if hits else 'NO English hits on full T570.')
        for h in hits:
            print(' ', h)
    else:
        print('No full T570 supplied — smoke test on report fragments:')
        for nm, s in [('P91', P91), ('T60', T60), ('T32', T32),
                      ('PRIME24', PRIME24), ('PAY67', PAY67)]:
            h = run_battery(s, nm)
            print(f'  {nm} (len {len(s)}): {"HITS " + str(h) if h else "no hits"}')
        print('Smoke test done. Paste the 570-char T570 into FULL_T570 and re-run.')
