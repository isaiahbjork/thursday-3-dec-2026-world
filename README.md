# thursday-3-dec-2026-world

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/isaiahbjork/thursday-3-dec-2026-world/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/isaiahbjork/thursday-3-dec-2026-world/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The world's news of **Thursday 3 December 2026** on one 1024 × 1024 page: thirteen drawn stories
(a Russian strike on a Kyiv mall, Houthi missile debris in Riyadh, India's vote for an 850-seat
lower house, Ethiopia's switch to a presidential system, Nepal's flood dead, the record El Niño,
Europa Clipper's Earth flyby and more), a map, a UTC timeline, and a list of the rest of the day,
every story with its outlets and a tag for how sure the reporting is.

Every story was checked against sources dated 3 December. Items that other summaries filed
under that day but that belong to 1 or 2 December (or to 2025) are named in the page's
DATE CHECK box rather than shown as the day's news.

## How it is made

- `stories.py` holds the text: each story's headline, one fact line, outlets and certainty tag,
  its region and field (the header's counts are computed from these), and the date check.
- `scenes.py` draws the thirteen pictures as flat SVG illustrations.
- `worldmap.py` draws the map from hand-simplified coastlines.
- `build.py` lays the page out in HTML and renders it with headless Chrome to `page.png`
  (`--check` reports any text that overflows its box; `PAGE_STYLE=clear|dense` picks the density).
- `main.py` is the entry program: it copies `page.png` to `/output/entry.png`, byte for byte.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
