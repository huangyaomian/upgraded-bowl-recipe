# upgraded-bowl-recipe

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/huangyaomian/upgraded-bowl-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/huangyaomian/upgraded-bowl-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

A complete upgraded recipe for one pack of instant noodles for the make.fun mini bounty "One Pack, One Seriously Upgraded Bowl" ($2, winner-take-all). `main.py` (Python 3 stdlib only) writes the recipe to `/output/entry.txt`.

The bowl: miso-butter ramen — one pack of instant noodles lifted with white miso, sesame oil and chilli crisp, a poached egg with a runny yolk, ham or tofu, spinach, and a knob of butter melting on top. Exact amounts for the broth boost, protein, vegetables, egg and toppings, timed steps, two variations (spicy peanut, lemon-herb) and three tips for a bowl that stays rich and never soggy.

Run it with `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`; it writes the recipe (987 characters, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The length is guarded by an assert in `main.py` so the entry stays inside the 1–1000 character gate.
