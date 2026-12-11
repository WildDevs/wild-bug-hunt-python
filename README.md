# Wild Bug Hunt: Python

<div align="center">

<img src="docs/assets/hero-python.svg" alt="Wild Bug Hunt: Python terminal banner" width="900">

<p><strong>Nine broken projects. One bug each. Learn to read the failure.</strong></p>

<a href="https://git.wild-devs.net/WildDevs/wild-bug-hunt-python/actions"><img src="https://img.shields.io/badge/CI-Gitea%20Actions-2088FF?logo=gitea&logoColor=white" alt="CI"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
<a href="https://discord.wild-devs.net"><img src="https://img.shields.io/badge/Discord-join%20the%20community-5865F2?logo=discord&logoColor=white" alt="Discord"></a>

</div>

A hands-on debugging playground for IT learners. Nine small Python projects,
each with one realistic bug and a failing test. Read the failure, form a
hypothesis, change the smallest amount of code, and run the test again. The
failing test is the lesson.

The track uses the standard library and `unittest` only. There is no account,
no cloud, no Docker, no telemetry and no install step. Python 3.13 or newer is
enough.

Built by [Wild Devs](https://wild-devs.net). Questions and feedback are welcome
in the [Discord](https://discord.wild-devs.net).

All language tracks are listed in the [Wild Bug Hunt hub](https://git.wild-devs.net/WildDevs/wild-bug-hunt).

## Quick start

```bash
git clone https://git.wild-devs.net/WildDevs/wild-bug-hunt-python.git
cd wild-bug-hunt-python
python scripts/bug_hunt.py list
python scripts/bug_hunt.py check 01-pagination-off-by-one
```

Open `challenges/01-pagination-off-by-one/README.md` for the scenario, the
expected behavior and three hints. German translations are in `README.de.md`.

`python scripts/bug_hunt.py test` is expected to fail on a fresh checkout. Every
challenge starts red on `main`; that is the exercise, not a broken project.

## Why this exists

Most debugging practice is either a quiz with an answer or a large codebase
where the bug is hidden from view. This playground is smaller and more honest:
one project, one bug, one failing test. You can see the whole system, run it
locally and explain the fix in a writeup.

The challenges cover the failures that show up in real code: an off-by-one page
boundary, a cache race, an overwritten counter, a wrong status code, a duplicate
slug, a retried payment, a time-zone boundary, a half-applied transfer and an
authorization check after the write. Each one leaves room for a small, correct
fix and a clear explanation.

## What you get

- Nine challenges across easy, medium and hard.
- A visible, deterministic `unittest` suite for every challenge.
- Three hints per challenge, revealed one at a time.
- A local result with JSON, Markdown and SVG output.
- A `SOLUTION.md` writeup flow for a portfolio or a Discord post.
- A reference fix on the `solutions` branch when you are stuck.
- No backend, no database, no third-party package.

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

`python scripts/bug_hunt.py result` writes `.bug-hunt/result.json`,
`.bug-hunt/result.md` and `.bug-hunt/result.svg`. It contains challenge status,
level, hints used and elapsed time, with no personal data. `share` prints a
copyable block and never uploads anything.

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

## How it works

Work inside one challenge at a time. Read the scenario, run the tests, form a
hypothesis, and change the smallest amount of code that proves it. Do not edit
the tests. The point is to understand the root cause, not to make the output
look green.

The tests are deterministic. They do not use the network, the clock or random
values. If a test fails, the failure is in the project.

A challenge contains a scenario, a failing test suite, three hints, a
`challenge.json` and a reference solution on `solutions`. The `main` branch is
intentionally red; `solutions` is the green reference. Do not merge `solutions`
into `main`.

## German

Die deutsche Einstiegsseite liegt in [README.de.md](README.de.md).

## Community

Built by [Wild Devs](https://wild-devs.net). Join the
[Discord](https://discord.wild-devs.net) for questions, feedback and show and
tell. Contributions are welcome; open an issue with a concrete challenge idea
or a failing edge case.

## License

[MIT](LICENSE). See [LICENSE](LICENSE) for the full text.
