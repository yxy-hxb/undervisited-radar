[![Undervisited Radar on make.fun](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/yxy-hxb/undervisited-radar/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/yxy-hxb/undervisited-radar/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
# Undervisited Radar

A deterministic, standard-library Python forecaster for Roblox games below
25,000 visits. It combines recent traffic, robust growth, favorites and session
length, discounts sudden spikes and uncertain launches, and adjusts its
shortlist to platform drift. Names, creators, IDs and dates provide no signal.

Run locally with Python 3.13:

```sh
python3 main.py snapshot.in answer.out
python3 main.py < snapshot.in
```

In the contest, `python3 main.py` discovers `/input/*.in` and creates the matching
`/output/*.out`. Output is a JSON object with a `ranked` list of at most ten
eligible IDs. No packages, network, randomness or fitted data files are needed.

The score uses the median of the latest three daily counts relative to the
remaining gap to 100,000, a median of pairwise log slopes, and engagement
adjustments. Large jumps and short histories receive penalties. Median traffic
drift among established games controls the shortlist: below -0.018 returns an
empty list, below -0.003 allows two picks, above 0.015 allows ten, and otherwise
up to eight picks clear a 0.5 confidence cutoff. Quiet and viral cutoffs are
-0.8. These are confidence scores, with constants tuned on public practice data.

Validation: the supplied checker passes all 13 cases for 100/100 development
points; all nine breakout practice cases also exceed 0.6. Two runs per case
were byte-identical, valid, and under 0.10 seconds including startup on local
Python 3.12.3. The code targets Python 3.13 using only shared standard APIs.
The process grader could not initialize git in this sandbox, so validation
used the kit's documented per-case checker fallback. Future growth without
any snapshot signal and launches with little history remain uncertain.
