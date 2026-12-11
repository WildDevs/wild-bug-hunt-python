# Hints

## Hint 1

The timestamp is already parsed with its offset. The `time_zone` argument is
currently ignored after parsing.

## Hint 2

`zoneinfo.ZoneInfo` converts an aware datetime into the requested zone. Convert
to UTC only when UTC is the requested zone.

## Hint 3

Use `date.astimezone(ZoneInfo(time_zone)).date().isoformat()`. Do not compare
the naive local string without a zone.
