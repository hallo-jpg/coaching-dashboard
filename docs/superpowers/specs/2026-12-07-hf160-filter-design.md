# HF160-Chart: Lauf-Filter reparieren

**Datum:** 7.12.2026 · **Status:** Entwurf, wartet auf Stefans Okay · **Größe:** klein

## Worum es geht

Die Karte „Pace bei HF 160 · 6 Monate" soll zeigen, wie sich die Lauf-Aerobie
entwickelt: je Easy-Lauf die Median-Pace in den Sekunden mit HF 157–163. Der
Filter, der entscheidet welcher Lauf reinkommt, ist kaputt.

Aktuell (`generate.py`, `get_hf160_trend`):

```python
EASY_MIN_PACE = 410   # nur Läufe mit Ø-Pace langsamer als 6:50/km
if dist < 2000 or mt < 1200 or mt / (dist / 1000) < EASY_MIN_PACE:
    continue
```

Das Gate prüft die **Durchschnitts-Pace des ganzen Laufs**. Das ist der falsche
Hebel, und er irrt in beide Richtungen:

| Datum | Einheit | Ø-Pace | heute | richtig |
|---|---|---|---|---|
| 28.11. | Easy | 6:34 | ❌ raus | ✅ rein |
| 6.12. | Longrun progressiv | 6:39 | ❌ raus | ✅ rein (HF160 = **6:52**, Bestwert des Halbjahres) |
| 9.9. | 🔬 3×1km Renntempo | 8:02 | ✅ rein | ❌ raus |
| 19.9. | Aktivierung | 8:04 | ✅ rein | ❌ raus |

Je schneller du wirst, desto mehr gute Läufe wirft das Gate weg — genau die,
die den Fortschritt zeigen. Die Karte liest heute „Ø letzte 4 = 7:10, ±0";
mit korrektem Filter: **Ø letzte 4 = 6:55, −17 s/km**.

## Ziel

Jeder Lauf, dessen HF-160-Pace etwas über die Aerobie aussagt, kommt rein.
Qualitätseinheiten (Intervalle, Tempo, Tests) bleiben draußen.

## Nicht-Ziel

- Keine Änderung an `_hf160_pace` selbst (Band 157–163, ab Minute 10, ≥180 s im
  Band, Gehen raus) — die Messung ist in Ordnung, nur die Auswahl nicht.
- Keine Änderung am Aussehen der Karte.
- Keine anderen Charts anfassen.

## Wege

**A – Gate ersatzlos streichen.** Einfachste Lösung, aber dann zählen Intervalle
mit. Bei einem 5×3-Lauf liegen die Trabpausen im HF-Band und sind deutlich
langsamer als ein Easy-Lauf → Datenpunkt wäre künstlich schlecht. Verworfen.

**B – Intensitäts-Gate über die HF (gewählt).** Nicht die Ø-Pace entscheidet,
sondern wie viel echte Arbeit im Lauf steckt: ein Lauf fliegt raus, wenn er
**≥4 Minuten über HF 175** hat. 175 = LTHR 185 − 10 = Untergrenze der
HF-Zone Z4, die `generate.py` schon als MIT/Qualität führt (Zeile 1665).
Belegt an 6 Monaten Daten: Easy-Läufe und progressive Longruns liegen bei
**0–3 min** über 175, jede Qualitätseinheit bei **5–58 min**. Die Lücke ist
groß, die Grenze liegt nicht auf der Kippe.

**C – Gegen das geplante Workout matchen.** Sauberste Semantik, aber hängt davon
ab dass jeder Lauf ein ICU-Workout hat, und bricht bei Spontanläufen. Zu viel
Maschinerie für die Frage. Verworfen.

## Was gebaut wird

1. `EASY_MIN_PACE` entfällt; `dist < 2000` und `mt < 1200` bleiben (Mini-Läufe
   tragen keine Information).
2. Neu: `QUALITY_HR_OFFSET = 10` und `QUALITY_MAX_SECS = 240`. Schwelle =
   `get_zone_data()["lthr"] - QUALITY_HR_OFFSET`, also heute 175. Steigt die
   LTHR nach dem 5km-Test KW05/27, wandert die Grenze automatisch mit.
3. **Schleife umbauen:** das Gate braucht den HF-Stream, der heute erst *nach*
   dem Filter geholt wird. Künftig erst Streams holen, dann Gate, dann Pace.
   Kostet ~6 zusätzliche Stream-Abrufe pro Halbjahr — unkritisch.
4. `HF160_SKIP_NAMES` erweitern um die Fälle, die das HF-Gate nicht sehen kann,
   weil sie *absichtlich* langsam sind: `"aktivierung"`, `"renntempo"`,
   `"zeitfahren"`, `"test"`. (Bestehende Einträge `"pendel"`, `"rucksack"`
   bleiben.)
5. Rennen (`a["race"]`) bleiben wie bisher draußen.

## Wie es abgesichert wird

Testgetrieben in `tests/test_generate.py` (dort stehen schon HF160-Tests ab
Zeile 839). Neue Tests: Longrun mit 2 min >175 kommt rein · Intervall-Lauf mit
12 min >175 fliegt raus · schneller Easy-Lauf (6:34) kommt rein (war der Bug) ·
Grenzfall 239 s vs. 241 s · Name-Skip greift auch ohne HF-Auffälligkeit ·
Schwelle folgt der LTHR. Danach `generate.py` real laufen lassen und die
6-Monats-Punkte gegen die Audit-Tabelle oben prüfen.
