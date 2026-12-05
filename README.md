# GSMG.io 5 BTC Puzzle — Cleanroom Investigation

> Draft README for a proposed public repo `oneRoads/gsmg-cleanroom-investigation`.
> Status 2026-12-05: DRAFT ONLY, not published. Publish only with the owner's consent.
> This puzzle is unsolved. E04 / E05 / E06 are still unopened.

## What this is

An independent, reproducible investigation of the open GSMG.io 5 BTC puzzle.

- Cleanroom report, M20 baseline, 2026-12-05: `report/gsmg-investigation-report.html`
- Reproduced through Phase 3.2 (E01–E03).
- Community pseudo-chain eliminated: Sal 79B → WIF → Chain2 → Cosmic → E07.
- 4,833 on-chain 1a addresses checked, 0 pre-publication hits.

Prize address: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
Second address: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`
Unopened author envelopes: E04 96B (salt `3ab5…`), E05 96B (salt `b45a…`), E06 1,344B Cosmic Duality (salt `2d3f…`).

## Breakthrough, 2026-12-05: T570 is a Bifid ciphertext

T570 is not filler. It is a Bifid ciphertext, missing from the M01–M20 ledger.

- 5×5 keyed square `DBIFHCEG` (row-major, J-skipped), period 570
- Decrypts to a plaintext starting `BTCSEED`
- Re-encrypts byte-for-byte back to T570 (chance of `BTCSEED` by accident ≈ 25⁻⁷)

It splits into two streams:

- Odd positions, 285 chars, alphabet only {B, C, D, E} (B54 C90 D72 E69) — `data/bifid_stream_odd_base4.txt`
- Even positions, 285 chars, minus 29 I/O letters = 256 chars, 23-letter alphabet — `data/bifid_stream_even256.txt`, `data/bifid_stream_even_full.txt`
- Full 570-char decryption — `data/bifid_dec.txt`

The Bifid step is real, but what it decrypts to is not the end: both streams are high-entropy, not a direct message, key, or password in any natural reading tested so far.

## What was excluded, 2026-12-05

Summary: 12 confirmed, 41 excluded, 10 pad=1 false positives, 6 items remaining.
Full table: `results/gsmg-2026-12-05-results-table.md` and `results/gsmg-2026-12-05-summary.xlsx`.

Tested and found random-level, 0 real hits:

- Bifid / Trifid / second Bifid (1,736 + 540 tests), Hill (89 decryptions), Vigenère / Beaufort, autokey / transposition / Playfair / Four-square / Two-square
- AES EVP trials across E04 / E05 / E06 — 0 valid pads except pad=1 false positives
- Third-door non-textual rules from the 14×14 puzzle image (prime positions, colour masks, rabbit pixels, 274 keys) — 0 hits
- Tail32 as password / numeric decode / mod-9 Vigenère key — 0 hits, controls show the apparent signals are artefacts

### On pad=1 false positives

8 pad=1 hits in this session, all high-entropy gibberish, all unproven. A pad=1 hit is expected 1/256 per trial. Dynamic replay (1,308 decryptions) gave exactly 5, matching the expected 5.1. Pad=1 is noise, not a signal. This matches the community's own withdrawal in `tested.md` §14 (2026-09-01): the Cosmic Duality "decryption" was a padding accident.

A real decryption should give pad=16 (two 32-byte keys) or readable text, not pad=1 binary gibberish.

## How to reproduce

```bash
python3 code/T570-work.py
# Smoke test on report fragments. Paste the full 570-char T570 to run the full battery.
```

`code/T570-work.py` is the test battery used on 2026-12-05: chunked decodes, transposition-then-decode, Vigenère / Beaufort mod-9, interleaved streams, pair/triple reads — all scored for printable English.

## Still open

1. Third door: the no-information check address `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`. Community swept 25.5M candidates; 274 more specific forms tried 2026-12-05, 0 hits.
2. Liquid Studio neighbour-address claim (2021 transaction, "GSMG.io neighbors, half and double"): verify the four k+1 / k−1 / 2k / k/2 addresses against the transaction outputs. If confirmed, the answer is a raw integer, not a text password.
3. Community issue #125 (colour grid, 2026-11-17–23) and the original source of the 2026 hints — find the source before chasing them.
4. The next layer on the Bifid streams: a combination of the two streams, not another direct read.

## Sources and credit

- Puzzle: gsmg.io
- Community ledger read in full 2026-12-05: floflo777 `tested.md` (729 lines), README (688 lines), `leads.md` (318 lines); Naddiseo `gsmgio-5btc-puzzle` phase3.2.ipynb (E05 source); jackdevs66 `GSMG5_CDuality` (E06 claim reproduced and rejected as P03).
- Those community repos are references only, not this repo's work. This repo is the author's own cleanroom investigation and test code.
