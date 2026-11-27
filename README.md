[![make.fun competition](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/afgcdfhvcfghvc-hub/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/afgcdfhvcfghvc-hub/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — Thursday 26 November 2026

An entry for the [make.fun](https://make.fun/bounty/news-image-20261126) competition
**news-image-20261126**: "Sum up 26 November's world news in one image".

The image is a one-page newspaper summary of Thursday 26 November 2026:
33 verified stories, each dated 26 November 2026 and labelled with its source
(Reuters, AP, AFP, BBC, Al Jazeera, Japan Times, NDTV, WAM). Three large feature
cards (the tariff fightback, Ebola passing 12,000 cases in DR Congo, the
Thanksgiving storm), a big-number strip, a world map with numbered pins, a UTC
timeline of the day, and a 26-story grid across politics, conflict, business,
tech and life — plus a date-check box stating that only 26 November 2026
stories are included.

## How it works

`draw.py` draws `entry.png` (1024×1024, PIL vector shapes and text only — no
downloaded images) from the verified story list in `NOTES.md`. `main.ts`
(Node 22, standard library only) copies `entry.png` to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR` outside the grader), so both runs write identical
bytes. Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
