[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Mitselwixel/perfect-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/Mitselwixel/perfect-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

# One Pan, One Perfect Omelette

make.fun bounty entry: [One Pan, One Perfect Omelette](https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93) — $2, winner-takes-all.

A complete omelette recipe as plain text: exact amounts, step-by-step cooking with times and heat, two variation ideas, and three tips for an omelette that stays fluffy and golden and never turns rubbery.

## Entry

```
One Pan, One Perfect Omelette

3 eggs, 2 tbsp milk, 15 g butter, 30 g cheddar, 40 g ham, 30 g mushrooms, salt, pepper, 1 tsp chives.

1. Whisk eggs, milk, salt and pepper 20 seconds.
2. Melt butter in a 20 cm non-stick pan on medium-low heat, 60 seconds, until foaming.
3. Pour in eggs; after 10 seconds pull set edges to the centre, 60-90 seconds.
4. When the top is just wet, scatter cheese, ham and mushrooms on one half; cook 30 seconds.
5. Fold, plate it, rest 30 seconds off the heat, sprinkle chives, serve.

Variation 1 - Mushroom-Swiss: 30 g Swiss instead of cheddar, 40 g sauteed mushrooms instead of ham, plus thyme.
Variation 2 - Spanish-style: add 50 g diced cooked potato and smoked paprika; lid on for 1 minute.

Tip 1: Medium-low heat only - high heat makes eggs rubbery.
Tip 2: Pull curds to the centre, don't stir - that keeps it creamy.
Tip 3: Stop while the top still looks wet; residual heat finishes it golden, never dry.
```

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/omelette-test python3 main.py
cat /tmp/omelette-test/entry.txt
```

`main.py` (stdlib only) self-checks the entry (1–1000 chars, exact amounts, numbered steps 1–5, two variations, three tips, no leading/trailing whitespace, no control characters), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), chmods the file 0644, then reads it back and verifies it is byte-identical.
