# 08: Die fehlgeschlagene Überweisung behielt die Abbuchung

## Szenario

Ein Transfer-Service belastet das Quellkonto und prüft danach das
Überweisungslimit. Wenn die Prüfung die Überweisung ablehnt, bleibt die
Belastung stehen. Der Kunde verliert Geld bei einer fehlgeschlagenen Operation.

## Aufgabe

Repariere `src/transfers.py`, sodass eine abgelehnte Überweisung beide Konten
im ursprünglichen Zustand lässt.

Ändere die Tests nicht. Der erfolgreiche Pfad muss weiterhin funktionieren.

## Start

```bash
python scripts/bug_hunt.py check 08-partial-transaction
```

## Erwartetes Verhalten

- Eine gültige Überweisung aktualisiert Quell- und Zielkonto genau einmal.
- Eine Überweisung über dem Limit wird abgelehnt.
- Nach der Ablehnung ist der Kontostand der Quelle unverändert.
- Zielkonto und unbeteiligte Konten bleiben unverändert.

## Hinweis

```bash
python scripts/bug_hunt.py hint 08-partial-transaction
```
