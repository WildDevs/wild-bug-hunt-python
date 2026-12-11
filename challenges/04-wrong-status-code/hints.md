# Hints

## Hint 1

The endpoint already knows which exception means bad input. Follow that type
into `status_for_error`.

## Hint 2

`ValidationError` is a client error. The fallback for every other error should
stay `500`.

## Hint 3

Change the status for the `ValidationError` branch. Do not turn every failure
into a `400`.
