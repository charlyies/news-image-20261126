# THE WORLD TODAY — Thursday, 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

[![rank](https://make.fun/badge/news-image-20261126/charlyies/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

[![reward](https://make.fun/badge/news-image-20261126/charlyies/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page that sums up the world's news of
**Thursday, 26 November 2026** in a single image — built for the
[news-image-20261126 bounty on make.fun](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126).

![THE WORLD TODAY — 26 November 2026](entry.png)

## The five stories in the image

1. **LEAD — U.S. proposes new tariffs on 14 partners.** Washington's trade
   chief proposed Section 301 tariffs on 14 major partners, blaming excess
   industrial capacity. Vietnam faces up to 35%, China 20%, India 25% — or
   17% with a deal — and Indonesia, Malaysia, Thailand, Cambodia and
   Bangladesh 18%. Nothing takes effect before a public hearing on
   25 January 2027.
   Sources: Reuters, 26 Nov 2026; USTR, 25 Nov 2026.

2. **Houthis claim strike on Ras Tanura refinery.** Yemen's Houthis say they
   hit Saudi Arabia's largest refinery and that it caught fire; satellite
   images show thick black smoke. Riyadh says it shot down four drones.
   Brent crude jumps past $93 a barrel.
   Sources: Reuters, 25 Nov 2026.

3. **Fuel tanker blast kills 31 on Cairo ring road.** A tanker overturned on
   the Ring Road in Giza and burst into flames: 31 people killed, 21
   injured, dozens of vehicles charred. Lawmakers demand accountability
   after a string of deadly crashes.
   Sources: Reuters, 26 Nov 2026; Egypt Health Ministry, 26 Nov 2026.

4. **RSF drone strikes kill 19 in Blue Nile.** Overnight drones hit homes in
   Damazin, killing 19 civilians — among them six women — and wounding 20.
   Strikes also hit the Roseires dam and power plants. The RSF has not
   commented.
   Sources: Al Jazeera / Emergency Lawyers, 26 Nov 2026.

5. **Pakistan's first astronaut reaches Tiangong.** Muhammad Zeeshan Ali rode
   Shenzhou-24 to China's space station — the first foreigner ever to visit
   Tiangong. Docking came 3½ hours after launch; he stays about a week of
   experiments.
   Sources: CMSA / SpacePolicyOnline, 25 Nov 2026.

Ticker: Brent crude tops $93; Shenzhou-24 docks 11:56 Beijing time; USTR
hearing 25 January; Cairo toll may rise.

## How it is built

`compose.py` draws the front page with Pillow and the Noto fonts
(1024×1024 PNG, no network at render time). `main.ts` (Node 22,
standard library only) copies `entry.png` to the grader's output
path. Run it locally with `mkdir -p out && MAKEFUN_OUTPUT_DIR=out
node main.ts` — the output is byte-identical to `entry.png`.

## License

MIT — see [LICENSE](LICENSE).
