# 02: Zwei Anfragen, ein Ladevorgang

## Szenario

`ValueCache` soll einen Wert einmal laden und danach wiederverwenden. Bei
gleichzeitigen Anfragen können zwei Coroutinen den Cache verfehlen, bevor eine
den Wert speichert. Dann rufen beide den Loader auf und erhalten
möglicherweise verschiedene Werte.

## Aufgabe

Repariere `src/cache.py`, sodass gleichzeitige Fehlschläge denselben laufenden
Ladevorgang teilen.

Ändere die Tests nicht. Verschiedene Keys müssen weiterhin unabhängig geladen
werden, und spätere Reads müssen den Cache verwenden.

## Start

```bash
python scripts/bug_hunt.py check 02-cache-race
```

## Erwartetes Verhalten

- Zwei gleichzeitige Reads auf denselben fehlenden Key rufen den Loader einmal auf.
- Beide Aufrufer erhalten denselben Wert.
- Ein späterer Read ruft den Loader nicht erneut auf.
- Verschiedene Keys werden unabhängig geladen.

## Hinweis

```bash
python scripts/bug_hunt.py hint 02-cache-race
```
