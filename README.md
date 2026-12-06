# THE SUNDAY WORLD — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/candaraz/news-image-20261206-v7/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/candaraz/news-image-20261206-v7/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Built for the [make.fun "Sum up 6 December's world news in one image" bounty](https://make.fun/bounty/news-image-20261206).

One image that sums up the world's news of Sunday 6 December 2026: four
pictured lead stories, eight more pictured stories, a numbered pin map with
an enlarged Gulf inset, a numbers strip, 22 more stories in the digest, and
a DATE CHECK box naming the adjacent-day stories deliberately left out.
34 stories in all, every one checked against a dated article.

## Lead stories

- **Five tankers ablaze off Hormuz, IRGC says** — five "violating" tankers
  hit by blasts and fire east of the strait; UKMTO reports three vessels
  struck. (IRNA / Al Jazeera)
- **Eisenkot's last day to oust Netanyahu** — six Bennett MKs join Yashar,
  tying Likud 27–27; the mandate to form a government ends at 23:59.
  (Jerusalem Post)
- **Floods sweep cars through the Azores** — overnight rain turns Lagoa's
  streets into rivers; 13 lightly hurt, 23 homeless. (Al Jazeera)
- **Gambia counts its marbles** — Barrow leads with 49.9% as 64% of the
  count is in; 1,146,474 registered to vote with glass marbles. (AP / Reuters)

## How it is built

`render.py` draws the whole front page with Pillow and writes `entry.png`
(1024×1024, under 1 MiB). `main.ts` (Node, standard library only) copies
that committed image to the output directory. The graded program reads
nothing else and needs no network.

```sh
python3 render.py                                  # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts  # run the graded program
```

## Date rule

Every story above happened, or was first reported, on Sunday 6 December
2026 in some time zone. Claims are labelled CLAIM; nothing unverified is
shown as fact. Stories from Friday or Saturday — the Machado convoy attack,
the Anthropic–OpenAI disclosure, the Fort Hood execution, the Jikeng tunnel
fire and the rest — are named in the DATE CHECK box on the page, not
presented as Sunday news.
