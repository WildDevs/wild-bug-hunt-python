# Wild Bug Hunt: Python

A local debugging playground for developers. Each challenge is a small,
deliberately broken Python project with one bug and a failing test. Fix the
code until the tests pass.

No account, no cloud, no Docker, no runtime dependencies. Python 3.13 or newer
is enough.

## Quick start

```bash
git clone <repo>
cd wild-bug-hunt-python
python scripts/bug_hunt.py list
python scripts/bug_hunt.py check 01-pagination-off-by-one
```

The tests use the standard library `unittest` runner, so there is no install
step.

## Commands

```bash
python scripts/bug_hunt.py list
python scripts/bug_hunt.py check <slug>
python scripts/bug_hunt.py hint <slug>
python scripts/bug_hunt.py result
python scripts/bug_hunt.py share
python scripts/bug_hunt.py solution <slug>
python scripts/bug_hunt.py test
python scripts/bug_hunt.py validate
```

The native test command for one challenge is also available:

```bash
python -m unittest discover -s challenges/01-pagination-off-by-one/tests -v
```

## Challenges

| Level | Challenge | Focus |
| --- | --- | --- |
| Easy | `01-pagination-off-by-one` | boundaries, slices, tests |
| Easy | `04-wrong-status-code` | errors, status codes |
| Easy | `05-duplicate-slug` | strings, normalization |
| Medium | `02-cache-race` | asyncio, cache, concurrency |
| Medium | `06-retry-duplicate` | retries, idempotency, state |
| Medium | `07-timezone-boundary` | datetimes, time zones |
| Hard | `03-lost-update` | asyncio, atomicity, state |
| Hard | `08-partial-transaction` | transactions, rollback |
| Hard | `09-auth-after-write` | authorization, side effects |

Each challenge contains a scenario, a failing test suite, three hints, a
`challenge.json`, and a reference solution on the `solutions` branch.

## Share your progress

`python scripts/bug_hunt.py result` writes `.bug-hunt/result.json`,
`.bug-hunt/result.md` and `.bug-hunt/result.svg`. The files contain challenge
status, level, hints used and elapsed time, with no personal data.

`python scripts/bug_hunt.py share` prints a copyable result block.
`python scripts/bug_hunt.py solution <slug>` creates a `SOLUTION.md` writeup in
the challenge folder. See [docs/sharing.md](docs/sharing.md).

## German

Die deutsche Einstiegsseite liegt in [README.de.md](README.de.md).

## License

MIT. See [LICENSE](LICENSE).
