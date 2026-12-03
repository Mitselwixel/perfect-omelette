#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - make.fun bounty entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. Self-checks the entry before writing.
"""

import argparse
import os
import re
import sys

ENTRY = """One Pan, One Perfect Omelette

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
Tip 3: Stop while the top still looks wet; residual heat finishes it golden, never dry."""


def self_check(text):
    errors = []
    if not 1 <= len(text) <= 1000:
        errors.append(f"length {len(text)} not in 1-1000")
    if text != text.strip():
        errors.append("leading/trailing whitespace")
    if any(ord(c) < 32 and c not in "\n\t" for c in text):
        errors.append("control characters present")
    # Exact amounts for eggs, fillings and extras.
    for amount in ("3 eggs", "2 tbsp milk", "15 g butter", "30 g cheddar",
                   "40 g ham", "30 g mushrooms", "1 tsp chives"):
        if amount not in text:
            errors.append(f"missing amount: {amount}")
    # Numbered steps 1-5.
    for n in range(1, 6):
        if not re.search(rf"^{n}\. ", text, re.MULTILINE):
            errors.append(f"missing numbered step {n}")
    # Two variations.
    if text.count("Variation") < 2:
        errors.append("fewer than two variations")
    # Three tips.
    if len(re.findall(r"^Tip \d:", text, re.MULTILINE)) < 3:
        errors.append("fewer than three tips")
    # Cooking times and heat mentioned.
    if "medium-low" not in text:
        errors.append("missing heat level")
    if "seconds" not in text:
        errors.append("missing timings")
    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Write the One Pan, One Perfect Omelette entry.")
    parser.add_argument("--output-dir", default=None,
                        help="override MAKEFUN_OUTPUT_DIR")
    args = parser.parse_args()

    errors = self_check(ENTRY)
    if errors:
        for e in errors:
            print(f"SELF-CHECK FAIL: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"self-check passed ({len(ENTRY)} chars)")

    out_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # chmod the FILE only, never the output directory itself.
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        print("VERIFY FAIL: read-back differs from entry", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {out_path} ({len(data)} bytes), read-back byte-identical")


if __name__ == "__main__":
    main()
