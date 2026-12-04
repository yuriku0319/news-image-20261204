# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/yuriku0319/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/yuriku0319/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper in a single image: the world news of **Friday, December 4, 2026**, drawn entirely by `main.py` (Python standard library only — a small bitmap font, a layout engine and a PNG encoder, no image files and no dependencies). The program writes the picture to `$MAKEFUN_OUTPUT_DIR/entry.png`. It is deterministic: no network, no clock, no randomness, so two runs write the same bytes.

The eight stories on the page:

1. **Ukraine** — Russian strike hits Kyiv mall; four killed at a shopping mall as attacks enter a third straight day.
2. **Climate** — Supersized El Niño lasts into 2027; the WMO warns of prolonged extreme-weather risk.
3. **Mideast** — Saudi Arabia intercepts a Houthi missile; four injured by debris over Riyadh.
4. **India** — Parliament passes the women's reservation bills; the Rajya Sabha backs the package 177–65.
5. **Tech** — Nvidia CEO Jensen Huang tells a Senate panel some AI chips were smuggled to China via supply chains.
6. **Business** — Anthropic to open an applied AI lab in India in early 2027.
7. **Africa** — The UN seeks $2.8 billion as famine risk grows in the Horn of Africa.
8. **Sport** — Gukesh draws Game 7 against Sindarov at the World Chess Championship in Geneva.

## News sources

Every headline is drawn from reporting of December 4, 2026, read on these pages (which in turn credit The Hindu, dpa and wire reporting):

- Economic Times — School Assembly Headlines for December 4: https://m.economictimes.com/news/new-updates/school-assembly-headlines-for-december-4-top-national-international-sports-and-business-updates/amp_articleshow/136417915.cms
- Edex Live — School Assembly News, December 4, 2026: https://www.edexlive.com/sunshine-jottings/school-assembly-news-today-december-4-2026-top-headlines-thought-word-of-the-day-5-gk-questions
- Jagran Josh — School Assembly News Top Headlines, December 4, 2026: https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-4-2026-cat-score-wbbl-sugarcane-price-and-other-news-1800020111-1
- Qatar Tribune — World news, December 4, 2026 (dpa): https://www.qatar-tribune.com/world
- Newsmriti — World News Today (aggregating The Hindu and others): https://srihayavadhana.com/newsmriti/world/

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024×1024 PNG, well under the 1 MiB gate limit).

---
<sub>Entered on [make.fun](https://make.fun/?ref=13my5x6h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
