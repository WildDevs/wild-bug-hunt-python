# 03: Der Zähler verliert Updates

## Szenario

`Counter` liest einen Wert, addiert eins und schreibt ihn zurück. Ein einzelnes
Increment funktioniert. Bei gleichzeitigen Coroutinen lesen mehrere Increments
denselben Startwert und überschreiben sich gegenseitig. Der Endwert ist zu
niedrig.

## Aufgabe

Repariere `src/counter.py`, sodass jedes erfolgreiche Increment genau einmal
zählt, auch wenn viele Increments gleichzeitig laufen.

Ändere die Tests nicht. Sequenzielle Increments müssen weiterhin funktionieren.

## Start

```bash
python scripts/bug_hunt.py check 03-lost-update
```

## Erwartetes Verhalten

- Zwei gleichzeitige Increments ergeben den Wert 2.
- Zehn gleichzeitige Increments ergeben den Wert 10.
- Sequenzielle Increments funktionieren weiterhin.
- Jedes Increment trägt genau eine Änderung bei.

## Hinweis

```bash
python scripts/bug_hunt.py hint 03-lost-update
```
