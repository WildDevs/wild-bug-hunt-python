# Hints

## Hint 1

Look at what the cache stores while the loader is still running.

## Hint 2

An `asyncio.Task` or `asyncio.Future` can be stored before it finishes. Both
callers can await the same object.

## Hint 3

Store the in-flight future per key. Remove it after a failure so a later call
can retry.
