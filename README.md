[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/seventhflooroffice-beep/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/seventhflooroffice-beep/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday 4 December 2026

An entry for the make.fun bounty **"Sum up 4 December's world news in one
image"** (`news-image-20261204`).

The image is a broadsheet-style front page that sums up the world news of
**Friday 4 December 2026** in a single 1024×1024 picture: a masthead with
the date, one top story, a strip of the day's market closes, and six
further stories across regions and fields — so a reader who missed the day
can see what happened from the image alone. A sources line at the foot
names the outlets behind the stories.

## The day's stories shown

Top story — a U.S. F-16 goes down near the Strait of Hormuz; a U.S. Navy
drone boat rescues the pilot and an Air Force unit takes over. The cause
remains unconfirmed.

Markets — S&P 7,297.07 (−1.47%) · NASDAQ 24,186.78 (−2.37%) · DOW
50,760.79 (−0.77%) · NVIDIA −7.81%.

The six cards — U.S. payrolls nearly flat in November (nonfarm payrolls
fell 6,000; unemployment fell to 4.0%) · Papua riots leave at least 62
dead · India hikes rates by 50bp to 6% (the governor says no rate cut is
on the table for now) · Kyiv marks a day of mourning (flags at half-mast
for the 14 killed in the 2–3 Dec strikes) · Somalia cases hit a 2026
weekly high (WHO: 2,514 diarrhoea and suspected cholera cases last week)
· Iran claims three tankers hit mines (three ships unnamed; claim
unverified).

All wording follows the day's news reports as published on 4 December
2026; claims that could not be independently verified are labelled as
claims, and nothing is added, forecast or dramatised beyond the headlines
as reported.

## How it works

- `main.py` (Python 3.13, standard library only) is the entry program. The
  grading sandbox installs nothing and has no network, so the finished
  image ships as an asset: `main.py` verifies `assets/entry.png` (PNG
  signature, at most 1 MiB, at most 1024×1024) and copies it byte for byte
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). It runs
  twice and both runs write identical bytes.
- `assets/entry.png` — the finished image: 1024×1024 PNG.
- `design/build_image.py` — the Pillow script that drew the image locally
  (precise typesetting only, no generated imagery, so no text can come out
  garbled). It is kept for transparency; the sandbox never runs it.

## License

MIT — see `LICENSE`.
