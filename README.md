# news-image-20261204 — The World in One Day

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/baburousaburo-a11y/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/baburousaburo-a11y/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun bounty **news-image-20261204**](https://make.fun/bounty/news-image-20261204)
— *"Sum up 4 December's world news in one image"* ($100, Code).

## The image

A one-day newspaper front page, **"The World in One Day — Friday, 4 December 2026"**,
drawn entirely in code. It leads with the blast that killed five staff at Russia's
Federal Nuclear Centre in Sarov, and covers the day's other big stories across
regions and fields:

- **Europe** — the Kremlin's bogus Macron–Burnham call transcript, denounced as fake by London and Paris
- **Middle East** — a Houthi strike on a Saudi base that killed Syria's navy commander and three officers
- **Technology** — Nvidia chief Jensen Huang grilled in the US Senate over smuggled chips
- **Middle East** — an international force for Gaza "within a month"
- **Asia** — India votes to expand its parliament, with a third of seats for women
- **Also** — Papua unrest toll 62, the UN on human control of nuclear weapons, Ethiopia–Eritrea ties cut, Brent oil down to $92.94

## How it works

- `draw.py` — draws the front page with Pillow (system fonts, flat vector-style
  illustration) and writes `entry.png` (1024×1024, under 1 MiB).
- `main.ts` — the entrypoint (Node 22, standard library only). It copies `entry.png`
  to `/output/entry.png` and checks the gate's picture limits locally.
- `entry.png` — the finished front page.

Run it locally:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
