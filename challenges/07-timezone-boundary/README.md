# 07: The report is one day late

## Scenario

A reporting job groups events by calendar day for a given time zone. It converts
every timestamp to UTC, so an event at 00:30 in Berlin is counted on the
previous day.

## Your task

Fix `src/days.py` so the day key is calculated in the requested time zone.

Do not edit the tests. The event order and grouping shape must stay the same.

## Run

```bash
python scripts/bug_hunt.py check 07-timezone-boundary
```

## Expected behavior

- `2026-01-01T23:30:00Z` is `2026-01-02` in `Europe/Berlin`.
- `2026-01-01T22:30:00Z` is `2026-01-01` in `Europe/Berlin`.
- Events are grouped under their local day.

## Hint

```bash
python scripts/bug_hunt.py hint 07-timezone-boundary
```
