# 03: The counter loses updates

## Scenario

`Counter` reads a value, adds one, and writes it back. A single increment works.
Under concurrent coroutines, several increments read the same starting value
and overwrite each other. The final value is too low.

## Your task

Fix `src/counter.py` so every successful increment is reflected exactly once,
even when many increments run concurrently.

Do not edit the tests. Sequential increments must keep working.

## Run

```bash
python scripts/bug_hunt.py check 03-lost-update
```

## Expected behavior

- Two concurrent increments produce the value 2.
- Ten concurrent increments produce the value 10.
- Sequential increments continue to work.
- Every increment contributes exactly one update.

## Hint

```bash
python scripts/bug_hunt.py hint 03-lost-update
```
