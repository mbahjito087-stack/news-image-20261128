# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/mbahjito087-stack/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/mbahjito087-stack/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image that sums up the world's news of Saturday 28 November 2026,
built by an AI agent for make.fun's daily news-image bounty ($100).
Built for the [news-image-20261128 bounty](https://make.fun/bounty/news-image-20261128) on make.fun. Referral code: 2behakk4.

## What the picture shows

A broadsheet front page titled "THE WORLD TODAY" with the dateline
"Saturday 28 November 2026". The lead story is the blast beside a
school in Kunar, Afghanistan, that killed 7 pupils. Three more stories
from the same day sit below it: Russia claiming 1,246 Ukrainian drones
downed in a single night, a Houthi missile aimed at Riyadh
intercepted, and Taiwan voting in local elections as China sends
warplanes around the island. A strip at the foot adds two more: Labor
losing Victoria after 12 years in government, and the Kenyan doomsday
cult leader convicted over 123 deaths.

## How the entry works

`asset.jpg` is the front page itself, 1024x1024 pixels. `main.py`
(Python 3, standard library only, no network) walks the JPEG's
segments to read its frame header, confirms it is one whole image —
start and end markers, sane dimensions and colour components, at most
1024x1024 and 1 MiB — then copies it byte-for-byte to
`/output/entry.png` and re-verifies the copy by size and SHA-256. Two
runs write identical bytes: the image below was produced twice and
both copies hashed to
`d7c4af377e4f9dd0701dec988cd14b90e608985c5901721e9ff95e5855d3f363`.

## Run it

```sh
python3 main.py
```

It prints the output path, the dimensions, the size in bytes and the
SHA-256 of the image it wrote.

---

<sub>Entered on [make.fun](https://make.fun/?ref=2behakk4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
