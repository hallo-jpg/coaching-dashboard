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

## Befund aus den Daten (7.12., 180 Tage, 41 Läufe)

Die Zeit über HF 175 trennt sauber — aber sie trennt etwas, das schon
getrennt ist:

| | Zeit >175 | HF160-Wert heute |
|---|---|---|
| Läufe **mit** HF160-Wert (24) | 0 – 9,4 % | ✅ |
| jede Qualitätseinheit / Rennen | 14 – 89 % | ❌ liefert schon `None` |

Der Grund steht in `_hf160_pace`: ein Lauf braucht **≥180 s im Band
157–163**. In einer harten Einheit kommen die nicht zusammen — die HF
durchfährt das Band auf dem Weg nach oben und bleibt darüber. `Tempo 4×6min`
(57 %), `Morning Run 4.9.` (74 %), Seelauf (89 %), `4.12.` (54 %): alle schon
heute ohne Wert, ohne jedes Intensitäts-Gate.

**Die Band-Regel ist der eigentliche Filter.** Nach ihr bleiben drei
Fehlfälle, und keiner hängt an der Intensität:

| 9.9. `🔬 3×1km Renntempo` | 8:02 | 4,2 % über 175 |
| 19.9. `Aktivierung` | 8:04 | 0 % über 175 |
| 28.9. `Pendeln` | 8:01 | 0 % über 175 (Name schon in der Liste) |

Absichtlich langsame Läufe. Über die HF nicht zu fassen.

## Wege

**A – Gate ersatzlos streichen, nur Namensliste.** Reicht laut Daten. Risiko:
rutscht einmal eine VO2max-Einheit durch die Band-Regel, kommt ihr Wert aus
den Trabpausen — künstlich langsam, sieht im Chart wie ein Rückschritt aus.

**B – Absolutes Gate (≥4 min über HF 175).** Verworfen auf Stefans Einwand
(7.12.): die Longruns werden hinten raus länger, ein absolutes Limit lässt
sie irgendwann rausfallen. Richtig — 4 min skalieren nicht.

**C – Relatives Sicherheitsnetz (gewählt): raus, wenn >30 % der Laufzeit
über HF 175.** Skaliert mit der Dauer, ein 2h-Longrun darf 36 min
Schlussteil haben. Greift in diesen 6 Monaten **kein einziges Mal** — alles
über 30 % fällt schon durch die Band-Regel. Es ist reine Absicherung gegen
das Fehlsignal aus A, mit riesigem Abstand zum schlechtesten echten
Easy-Lauf (9,4 %).

**D – Gegen das geplante ICU-Workout matchen.** Sauberste Semantik, hängt
aber daran dass jeder Lauf ein Workout hat, und bricht bei Spontanläufen.
Zu viel Maschinerie. Verworfen.

**Reihenfolge der Prioritäten** (Stefan, 7.12.): „Lieber ist ein
Intervalllauf drin, als andere nicht drin." Also erst alles rein, dann nur
die Namensfälle und das Notnetz raus.

## Was gebaut wird

1. `EASY_MIN_PACE` entfällt — das war der Bug. `dist < 2000` und `mt < 1200`
   bleiben (Mini-Läufe tragen keine Information).
2. `HF160_SKIP_NAMES` erweitern um `"aktivierung"`, `"renntempo"`,
   `"zeitfahren"`, `"test"`. Bestehende `"pendel"`, `"rucksack"` bleiben.
3. Neu: `QUALITY_HR_OFFSET = 10`, `QUALITY_MAX_SHARE = 0.30`. Schwelle =
   `get_zone_data()["lthr"] - QUALITY_HR_OFFSET` = heute 175, Untergrenze der
   HF-Zone Z4 die `generate.py` schon als MIT führt (Zeile 1665). Steigt die
   LTHR nach dem 5km-Test KW05/27, wandert die Grenze mit.
4. **Schleife umbauen:** das Netz braucht den HF-Stream, der heute erst *nach*
   dem Filter geholt wird. Künftig erst Streams holen, dann Netz, dann Pace.
   Kostet ~6 zusätzliche Stream-Abrufe pro Halbjahr — unkritisch.
5. Rennen (`a["race"]`) bleiben wie bisher draußen.

## Wie es abgesichert wird

Testgetrieben in `tests/test_generate.py` (dort stehen schon HF160-Tests ab
Zeile 839). Neue Tests:

- schneller Easy-Lauf (Ø 6:34/km) kommt rein — Regression für genau diesen Bug
- langer progressiver Longrun, 15 % über 175, kommt rein
- Intervall-Lauf mit 55 % über 175 fliegt raus
- Grenzfall 29 % vs. 31 %
- Name-Skip greift auch bei völlig unauffälliger HF (`Aktivierung`)
- Schwelle folgt der LTHR, nicht einer festen 175

Danach `generate.py` echt laufen lassen und alle 24 Datenpunkte gegen die
Audit-Tabelle prüfen. Erwartet: **Ø letzte 4 = 6:55, Delta −17 s/km**
(heute 7:10, ±0).
