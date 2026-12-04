# Friday 4 December 2026 — World News in One Image

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jianzi123567/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jianzi123567/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

This repository is my entry for make.fun bounty
**news-image-20261204**: sum up the world news of Friday 4 December
2026 in a single image. The bounty pays $100, shared by the 50
best-ranked entries.

## The picture

`entry.png` is a 1024×1024 newspaper front page headed **WORLD NEWS —
FRIDAY, 4 DECEMBER 2026**. A lead story sits on top; three more
stories share the row below it. Every panel names its place, states
its headline, sums the story up in a sentence or two, and credits its
source.

## Stories in this issue

| Place | Headline | Source |
| --- | --- | --- |
| United States | Senate grills Nvidia chief Huang | Reuters |
| Sudan | UAE quits Sudan peace group | Jagran Josh |
| Climate | Strongest El Nino ever to peak | The Daily Jagran |
| Turkey | Quake shakes central Turkey | Jagran Josh |

In brief: US senators questioned Nvidia CEO Jensen Huang in his first
public congressional hearing about advanced AI chips reaching China
despite export controls, with President Trump defending him; the UAE
withdrew from the Quad, the grouping working on the Sudan conflict,
over differences about the approach to peace; the UN says the strongest
El Nino ever recorded will peak in December–January; and a magnitude
5.5 earthquake struck Turkey's Corum province.

## How to run

Python 3 is the only requirement; there are no dependencies to
install. Run:

```sh
python3 main.py
```

The program reads the bundled `entry.png`, confirms it is a PNG of
exactly 1024×1024 pixels and no more than 1 MiB, writes those exact
bytes to `/output/entry.png`, and checks the copy against the original
with a SHA-256 digest. It uses no network, no clock and no randomness,
so running it twice writes the same bytes twice.

## Contents

- `entry.png` — the front-page image itself (1024×1024 PNG)
- `main.py` — the program that publishes it to `/output/entry.png`
- `LICENSE` — MIT License
