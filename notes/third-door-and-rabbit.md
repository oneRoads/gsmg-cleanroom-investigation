# Third door and rabbit — notes, 2026-12-05

## The poem (Naddiseo README, 2020-01-14)

> "Roses are White but often Red. Yellow has a number and so does Blue. Go back to the first puzzle piece without further ado. It might have shown you only one door, beware that the rabbits nest may contain a whole lot more. Hush hush."

2023-02-23 hint, decoded from binary:

> "yellow blue primes matrix sumlist last words before archichoice yinyang / we wont give away thepassword its in front of your eyes but youre not seeing it / very last step is a true give away promised"

Primes hint, 2021-03-01 (Telegram screenshot): solver asks "just say which primes 2,3,5,7 we need use", Jrk: "You are at the prime part already???" then "Oh wait, shouldn't have said that. That might have been a hint".

## The 14x14 grid (puzzle.png, 1048x1556)

Parsed programmatically, validated: CCW spiral from top-left, white/yellow=0, black/blue=1 → exactly "gsmg.io/theseedisplanted".

Counts: white 85, black 86, blue 15, yellow 9, plus one off-white (254,254,254) cell at row 8 col 5 (1-indexed, = r7c4 0-indexed).

Yellow row-major indices: [14, 66, 77, 81, 96, 111, 133, 148, 178]
Blue row-major indices: [6, 17, 25, 36, 47, 58, 88, 99, 118, 126, 129, 163, 170, 185, 193]

Third-door tests, 2026-12-05: 274 keys (202 grid + 72 Bifid prime), 6 constructions each, compressed + uncompressed, vs prize / second / third-door addresses — 0 hits. Community had already swept 25.5M third-door candidates.

Third-door check address (no-information address, not the prize): `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`

## The rabbit

A black line-drawing bunny on white, inside 7 white cells (0-indexed (6,6), (6,7), (7,6), (7,7), (7,8), (7,9), (8,6)), drawn on a 15px grid (5x5 per 14x14 cell), 37 black pixels, trimmed bbox 13x14 (182 bits), verified stable across two independent extractions (centre vs majority sampling). Images: `assets/rabbit_centre.jpg`, `assets/rabbit_wide.jpg`.

Rabbit bits tested as keys (4 reading orders × bytes/bit-string × 6 constructions, plus full 15x20 bits, rabbit-cell indices [91, 92, 105, 106, 107, 108, 119], numbers 37 / 13x14 / bbox — 72 keys, comp+uncomp, vs prize/second/third door) — 0 hits; as AES passwords (24 decryptions across E04/E05/E06 × SHA256+MD5) — 0 valid pads.

Conclusion: the rabbit is a thematic picture ("follow the white rabbit"), not a data channel. The image's data is the 14x14 grid (URL) and the text (SalPhaseIon hash).
