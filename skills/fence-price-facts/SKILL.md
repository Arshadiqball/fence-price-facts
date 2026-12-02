---
name: fence-price-facts
description: "Checks that the fence price you repeat is one of the quotes. Use when replying to a fence estimate."
license: MIT
---

# Fence quote

The price is copied from one of the quotes.

This is for People choosing a fence price they were quoted. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the quotes you were actually given, then the one you are choosing.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "quotes": [
    "Cedar fence 2800",
    "Pine fence 1900"
  ],
  "chosen": "Pine fence 1900"
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show which quote you picked. Do not type a third price.

Ask: Ship it, or change it?
