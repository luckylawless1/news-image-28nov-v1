# The World Today — Saturday 28 November 2026 (v1, Engineering Briefing Board)

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/competitions/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/luckylawless1/news-image-28nov-v1/rank.svg)](https://make.fun/competitions/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/luckylawless1/news-image-28nov-v1/reward.svg)](https://make.fun/competitions/news-image-20261128)

A program that draws one image summing up the world's news of Saturday
28 November 2026 — an Engineering Briefing Board (Lemo-Opuscar style:
a light enamel board, graphite ink for facts, blue ink for water and
measurement, red only for the decision) covering 41 stories from the
complete UTC day, led by the school blast in Kunar, Afghanistan, that
killed 10 people, most of them children.

## Run

```sh
python3 main.py            # writes /output/entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3.13, standard library only (no Pillow, no network, no clock, no
randomness) — two runs write byte-identical PNGs.

## Design

See [DESIGN.md](DESIGN.md) for the full style contract, layout and the
41-story rundown with sources, and [TREATMENT.md](TREATMENT.md) for the
structure choice.

## License

MIT — see [LICENSE](LICENSE).
