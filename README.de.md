# Wild Bug Hunt: Python

Eine lokale Debugging-Werkstatt für Entwickler. Jede Challenge ist ein kleines,
absichtlich kaputtes Python-Projekt mit genau einem Bug und einem
fehlschlagenden Test. Repariere den Code, bis die Tests grün sind.

Kein Konto, keine Cloud, kein Docker, keine Runtime-Dependencies. Python 3.13
oder neuer reicht.

Alle Sprach-Tracks stehen im [Wild-Bug-Hunt-Hub](https://git.wild-devs.net/WildDevs/wild-bug-hunt).

## Schnellstart

```bash
git clone <repo>
cd wild-bug-hunt-python
python scripts/bug_hunt.py list
python scripts/bug_hunt.py check 01-pagination-off-by-one
```

Die Tests verwenden den `unittest`-Runner aus der Standardbibliothek. Es gibt
keinen Installationsschritt.

## Befehle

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

Der native Testbefehl für eine Challenge ist ebenfalls verfügbar:

```bash
python -m unittest discover -s challenges/01-pagination-off-by-one/tests -v
```

## Challenges

| Level | Challenge | Fokus |
| --- | --- | --- |
| Leicht | `01-pagination-off-by-one` | Grenzen, Slices, Tests |
| Leicht | `04-wrong-status-code` | Fehler, Statuscodes |
| Leicht | `05-duplicate-slug` | Strings, Normalisierung |
| Mittel | `02-cache-race` | asyncio, Cache, Nebenläufigkeit |
| Mittel | `06-retry-duplicate` | Retries, Idempotenz, Zustand |
| Mittel | `07-timezone-boundary` | Datetimes, Zeitzonen |
| Schwer | `03-lost-update` | asyncio, Atomarität, Zustand |
| Schwer | `08-partial-transaction` | Transaktionen, Rollback |
| Schwer | `09-auth-after-write` | Authorization, Seiteneffekte |

Jede Challenge enthält ein Szenario, eine fehlschlagende Testsuite, drei
Hinweise, eine `challenge.json` und eine Referenzlösung im Branch `solutions`.

## Ergebnis teilen

`python scripts/bug_hunt.py result` schreibt `.bug-hunt/result.json`,
`.bug-hunt/result.md` und `.bug-hunt/result.svg`. Die Dateien enthalten Status,
Level, verwendete Hinweise und die benötigte Zeit, aber keine persönlichen
Daten.

`python scripts/bug_hunt.py share` gibt einen kopierbaren Ergebnisblock aus.
`python scripts/bug_hunt.py solution <slug>` legt eine `SOLUTION.md` im
Challenge-Ordner an. Das Discord-Format steht in
[docs/sharing.md](docs/sharing.md).

## Lizenz

MIT. Siehe [LICENSE](LICENSE).
