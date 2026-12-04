# Friday 4 December 2026 — the world in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/w04227518-sudo/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/w04227518-sudo/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world news of Friday 4 December 2026: 31 stories
across 6 continents, with 13 drawn scenes, a UTC timeline, the day in numbers,
a world map with pins, and a DATE CHECK box listing the near-misses that are
*not* 4 December news.

The day's three biggest stories: Kyiv holds a day of mourning for 13 killed
in Russian strikes; Iran says three tankers hit sea mines in the Strait of
Hormuz; India's central bank surprises with a half-point rate hike to 6.00%.

## How it was made

`draw.py` draws the whole image from scratch with PIL (no network, no
photos): masthead, numbers strip, UTC timeline, 3 large pictured cards, 10
more pictured cards, an ALSO list of 18 more stories, a dotted world map, a
DATE CHECK box and a sources footer. `main.ts` copies the resulting
`entry.png` to the output directory. Every story was verified against a dated
source as having happened or been first reported on 4 December 2026; see
`verification.md`.

## Run it

```sh
python3 draw.py        # writes entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```
