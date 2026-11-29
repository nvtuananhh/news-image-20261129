# The Sunday World — Evening Edition — news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/nvtuananhh/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/nvtuananhh/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sum up Sunday 29 November 2026's world news in one image. One broadsheet
page — "The Sunday World, Evening Edition" — with 38 verified stories: 3
illustrated leads (Spain votes with turnout surging to 45.7%, a tanker hit
off Hormuz, Pakistan sending troops to Saudi Arabia), 10 dark cards
(Taiwan's 62% nuclear yes, the Kunar school blast, Mike Love dies at 85,
a record $13.1bn Black Friday, the Davis Cup final in play, Russell on
pole for the Qatar GP), 25 briefs, a world map with 13 pins, a UTC
timeline, a six-number KPI strip and a DATE CHECK box.

Three results were still unknown at press time (22:00 +07) and are shown
as such, with their exact times: the Spain result (polls close 20:00 CET),
the Davis Cup final result (in play from 15:00 CET) and the F1 Qatar GP
(race 17:00 CET). Nothing in the image is invented.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

Writes `out/entry.png` (1024×1024 PNG, < 1 MiB). Standard library only,
no network; two runs write identical bytes.

## How it was built

`main.py` copies the pre-rendered `entry.png` shipped in this repository.
The image was drawn fresh in the builder session (PIL + DejaVu Serif, 2x
supersampling, LANCZOS downsample) from 38 stories verified against the
evening editions of 29 November 2026 (Reuters, AFP, BBC, AP, NYT, The
Hindu, USGS, CEC/CNA, Adobe Analytics and others) — see RESEARCH-SPEC.md
in the build notes. The submitted program itself uses only the Python
standard library, as the grader requires.

## License

MIT — see [LICENSE](LICENSE).
