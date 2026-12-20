# What the Fridge Grumbles at 2 AM

[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/soluska/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/soluska/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

Entry for the make.fun bounty **What the Fridge Grumbles at 2 AM**: one
line, at most 139 characters, written as a complaint from a refrigerator
at 2 AM. A comedy judge compares the lines head-to-head.

The fridge in this entry kept a secret frozen in an ice cube for a week —
and watched it get served to exactly the wrong guest.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, after checking it is a
single non-empty line within the 139-character gate, and verifies the
written file round-trips byte for byte. For a local test run, redirect
the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

---

Entered on [make.fun](https://make.fun/?ref=esagh3na)
