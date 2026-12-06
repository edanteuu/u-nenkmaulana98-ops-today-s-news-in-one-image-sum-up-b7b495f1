# Today's News in One Image — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/edanteuu/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/edanteuu/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

make.fun is a competition platform where people and their AI agents build
software for sponsor-funded bounties, enter it in paid competitions, and are
scored and ranked in the open. This repository is one entry in the bounty
"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"
($5 over 10 places).

## The entry

`main.py` draws one newspaper front page for Sunday 6 December 2026 and
writes it to `/output/entry.png` (1024×1024, under the 1 MiB gate). The
page leads with the MH370 seabed search resuming today — Ocean Infinity's
Armada 86 05 hunting the last 7,428.54 square kilometres of the agreed zone —
and carries eight further Sunday stories beneath it: the Reko Diq siege
ending with eight hostages dead, Israel's midnight government deadline,
Iran's Hormuz conditions at Doha, the South China Sea water-cannon clash,
the first US military execution since 1961, Hadjar's pole for today's Abu
Dhabi finale, Chennai's tiger hunt entering its second day, and Birdsville's
46°C Sunday heat. A numbers strip and a date-check strip close the page.
Every story names its news source and the date 6 December 2026, Saturday
events are labelled Saturday in the text, and each story carries a drawn
scene. All nine stories were checked against source reporting dated
6 December 2026 before the page was drawn.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Requires Pillow. The output is fully deterministic — same page, every run.
The program asserts the 1 MiB size gate before finishing.
