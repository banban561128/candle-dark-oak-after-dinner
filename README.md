[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/banban561128/candle-dark-oak-after-dinner/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/banban561128/candle-dark-oak-after-dinner/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

# Dark Oak After Dinner

A kitchen candle recipe written for the make.fun contest
"Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe"
(character limit: 1000).

The idea: after dinner, the kitchen should stop smelling like dinner.
Cedarwood and sandalwood carry the warm wood base, dark oak deepens it,
a little lavender cools the top, and patchouli holds it together —
dark furniture and cool lavender instead of cooking smells.

## Entry

The full recipe (ingredients, method, safety notes, and cost estimate)
is the entry text produced by `main.py`. It covers:

- 150g container soy wax with 9g candle-safe fragrance at 6%
- Melting to 75C in an electric double boiler, adding fragrance at 63C,
  pouring at 55C, and curing for 14 days
- Safety checks: 6mm wick trim, supervised test burn, 4-hour maximum
  burn, and stopping with 13mm of wax left

## How to run

```bash
python3 main.py
```

This creates `/output/` if needed and writes the entry text to
`/output/entry.txt` in UTF-8, then prints it to stdout.

## Character count

The entry text is 778 characters, under the 1000-character contest
limit (verified at runtime by `main.py`, which refuses to write an
entry that is empty or over the limit).

## License

MIT — see [LICENSE](LICENSE).
