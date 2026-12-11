# Hints

## Hint 1

List the order in which concurrent coroutines read, add, and write.

## Hint 2

The problem is the gap between `read()` and `write()`. The critical section has
to run one coroutine at a time.

## Hint 3

An `asyncio.Lock` around the read-modify-write sequence fixes it. Do not use a
blocking `threading.Lock` inside async code.
