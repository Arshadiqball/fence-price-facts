# fence-price-facts

People choosing a fence price they were quoted.

The price is copied from one of the quotes.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/fence-price-facts
```

Manual:

```bash
cp -r skills/fence-price-facts ~/.claude/skills/fence-price-facts
```

## Command

```bash
python skills/fence-price-facts/scripts/check.py check skills/fence-price-facts/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
