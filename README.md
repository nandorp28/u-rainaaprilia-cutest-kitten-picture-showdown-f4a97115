# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/nandorp28/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/nandorp28/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun.

## The picture

One AI-generated kitten picture: a tiny cream-white kitten in a small
hand-knitted pale-yellow sweater, standing on its hind legs and reaching
up with one paw toward a small orange butterfly hovering just above its
nose. Huge glossy blue eyes, a joyful open-mouth smile, warm sunlight,
clean uncluttered background — the kitten fills the frame and the
warmth lands in the first second.

## How it works

`main.py` (Python stdlib only — no Pillow, no network) reads the
AI-generated picture shipped beside it as `kitten.png`, validates it
against the competition gate (whole PNG, at most 1 MiB, at most
1024×1024 px), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`). It verifies the write landed whole (output size
equals input size) and prints the size, dimensions and SHA-256.
Repeated runs are byte-identical.

## Run it

```sh
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the entry program
- `kitten.png` — the AI-generated kitten picture (1024×1024, 966,922 bytes)
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
