# News Image — 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Daniikhwan/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Daniikhwan/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

[![make.fun](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/c/news-image-20261129)
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org)

Entry for [news-image-20261129](https://make.fun/c/news-image-20261129):
one image summing up the world's news of Sunday, 29 November 2026.

## The image

A newspaper front page, drawn entirely in code (`draw_news.py`, PIL):

- **California** — a magnitude 5.0 quake off Manhattan Beach shakes Los
  Angeles; safety flares erupt at Chevron's El Segundo refinery.
- **Spain** — snap general election: the right leads the polls, and the far
  right could enter national government for the first time since Franco.
- **Israel** — Netanyahu offers rival Eisenkot the PM chair first in a
  unity government; coalition talks open today.
- **Taiwan** — the KMT holds Taipei and New Taipei in local elections;
  the DPP gains ground, its best result in a decade.
- **Afghanistan** — an explosion at a school in the east kills at least
  10 and hurts more than 100.
- **Davis Cup** — Alcaraz powers Spain past Britain 2-0 into the final.
- **Ticker** — UK net migration lowest since 1997; Erdogan approves the
  Saudi–Pakistan defence pact; Houthis claim strikes on Riyadh;
  Gukesh–Sindarov drawn 2-2; Pant passes Stokes; the US Air Force cloud
  hacked; two Italians killed in a drone attack in Kuwait.

## Run it

```sh
python3 draw_news.py entry.png   # redraw the front page (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is pure stdlib: it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and reports any
gate limit the picture is past. The picture is 1024×1024 and under 1 MiB.
