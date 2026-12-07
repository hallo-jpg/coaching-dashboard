# HF160-Karte: Kennzahlen auf Langfrist umstellen

**Datum:** 7.12.2026 · **Status:** Entwurf, wartet auf Stefans Okay · **Größe:** klein

## Worum es geht

Stefan (7.12.): *„Ich will die Entwicklung die ich im Graphen sehe auch anhand
von Zahlen sehen und das wichtigste ist mir die langfristige Entwicklung."*

Die drei Kacheln zeigen heute überwiegend Tagesform, nicht Entwicklung:

| Kachel | Wert | Problem |
|---|---|---|
| Letzter Lauf | 6:52 | Einzelwert. Streuung ±16 s, Spanne der letzten 8 Läufe 53 s |
| Ø letzte 4 | 6:55 | in Ordnung |
| vs. 4 Läufe davor | −17 s/km | Fehlerbalken ≈ ±11 s → kaum über dem Rauschen, Fenster nur ~3 Wochen |

Der Graph erzählt eine ganz andere Geschichte, die nirgends als Zahl steht:
Jul 7:37 · Aug 7:44 · Sep 7:34 · Okt 7:08 · Nov 7:05 · Dez 6:59 —
**−42 s/km seit Fensterbeginn, −11 s/km pro Monat.**

## Ziel

Die drei Zahlen sollen dasselbe sagen wie die Kurve darüber: wo stehe ich,
wie weit bin ich gekommen, wie schnell geht es voran.

## Nicht-Ziel

- Keine Änderung am Filter (gerade erledigt), am Graphen oder an der Datenbasis.
- Keine vierte Kachel — das Layout trägt drei.

## Entscheidung: rollendes 6-Monats-Fenster

Zur Wahl stand ein **fester Anker** (Saisonstart KW40). Verworfen auf Stefans
Einwand (7.12.): *„Wobei das ja trotzdem die Entwicklung zeigt. Und 6 Monate
ist eine gute Zeit für sichtbare Veränderung. Wenn also −15 steht, bin ich ja
schneller geworden. Immerhin 15 als vor 6 Monaten. Am Ende wird es ja eh immer
langsamer vorangehen."*

Richtig: „bin ich schneller als vor 6 Monaten" ist immer dieselbe Frage und
immer mit sich selbst vergleichbar. Dass die Zahl mit den Jahren kleiner wird,
ist die Realität eines Trainingsjahres, kein Messfehler. Zusatznutzen: Zahl und
Kurve zeigen denselben Zeitraum, es gibt keine zweite Zeitachse zu erklären.

## Die drei Kacheln

| | Label | heute | Rechnung |
|---|---|---|---|
| 1 | **Ø letzte 4** | 6:55 /km | unverändert |
| 2 | **vs. 6 Monate** | −42 s/km | Ø letzte 4 − Ø **erste 4** im Fenster |
| 3 | **Trend** | −11 s/km pro Monat | Steigung der Regressionsgeraden über alle Punkte im Fenster |

- **„Letzter Lauf" entfällt.** Einzelwerte streuen um ±16 s; die Zahl sagt mehr
  über den Tag als über die Form. Im Graphen bleibt der letzte Punkt sichtbar.
- Kachel 2 trägt als Unterzeile den tatsächlichen Vergleichszeitraum
  (z.B. `Jul–Sep · 7:38`), weil die ersten vier Läufe am Fensterrand dünn
  liegen und nicht exakt „vor 6 Monaten" sind. Ehrlicher als ein pauschales
  Label.
- Kachel 3 nutzt alle 21 Punkte statt nur acht und ist damit die robusteste
  der drei. Sie flacht von selbst ab, wenn der Fortschritt abflacht — genau
  das, was Stefan erwartet.
- Farben wie bisher: schneller = grün, langsamer = rot.
- Weniger als 8 Punkte im Fenster → Kacheln 2 und 3 zeigen `–`.

## Wie es abgesichert wird

Testgetrieben in `tests/test_generate.py`. Neue Tests: Delta über das ganze
Fenster statt über 4 Läufe · Trend-Steigung an einer synthetischen Geraden
mit bekannter Steigung · Vorzeichen (schneller = negativ) · Fallback `–` bei
zu wenigen Punkten · Unterzeile nennt den echten Zeitraum. Danach `generate.py`
echt laufen lassen; erwartet: **6:55 · −42 s/km · −11 s/km pro Monat**.
