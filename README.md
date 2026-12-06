# THE WORLD TODAY — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Moustakimm/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Moustakimm/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A dense one-page broadsheet summing up Sunday 6 December 2026: a giant date
masthead, 3 illustrated lead stories (the Jikeng Tunnel fire in China, the
Reko Diq mine attack in Pakistan, the Saudi coalition's response to the
Houthi strikes on Riyadh), 12 illustrated medium stories, a 32-item numbered
news-in-brief list, a pinned world map with 24 labelled locations, a
DATE CHECK box, and a sources line.

## Files

- `entry.png` — the 1024×1024 broadsheet (≤ 1 MiB).
- `render.py` — the Python/PIL script that draws `entry.png` from scratch
  (no external images; all illustrations and the map are drawn with PIL shapes).
  Run it with `python3 render.py`.
- `main.ts` — copies `entry.png` to `/output/entry.png` (plain deterministic
  file copy; both runs byte-identical). Run locally with
  `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.

## Sources

Reuters, AP, AFP, BBC, Al Jazeera, CNN, The Guardian, UN News.
