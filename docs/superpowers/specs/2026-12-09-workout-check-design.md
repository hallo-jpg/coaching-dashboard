# Workout-Check: Primer vor Qualität maschinell erzwingen

**Datum:** 9.12.2026 · **Status:** von Stefan beauftragt („Ja mach") · **Größe:** klein–mittel

## Worum es geht

Am 9.12. ging das selbst gebaute HIT_EB 4×5 aus einer flachen Rampe 50–80 % direkt ins
erste 5-min-Intervall. Stefan hat es während des Warmups gemerkt. Die Rekonstruktion
zeigte: **kein Einzelfall.** Von 13 geplanten Qualitätseinheiten seit September hatten
8 keinen Primer (Rad: 25.9., 3.11., 10.11., 17.11., 9.12.) bzw. keine Steigerungen (Lauf:
13.11., 20.11., 4.12.). Ursache: beim Umstieg auf `workout_steps` in KW45 wurde das
Warmup als „15min WU" angelegt und danach vererbt. Prosa-Regeln existierten und
haben nicht gegriffen.

Stefan: *„Ich möchte, dass sowas künftig nicht mehr passiert."*

## Ziel

`validate_plans.py` blockiert den Commit, wenn ein künftiges Qualitäts-Workout in
intervals.icu keinen Primer hat. Vorbild ist `fueling_check.py` (8.11.), das dieselbe
Fehlerklasse für Fueling seitdem verhindert.

## Die Regel – aus der Bibliothek abgeleitet, nicht erfunden

**Rad** (Workout mit Spitze ≥ 85 % FTP gilt als Qualität). Bestanden, wenn:
1. es einen lockeren Block gibt (≤ 60 % FTP, ≥ 2 min), dem ein Schritt ≥ 85 % vorausgeht
   (= Primer + Erholung), und
2. vor diesem Block kein echtes Intervall liegt (≥ 100 % ≥ 2 min, oder ≥ 95 % der
   Spitze länger als 4 min), und
3. vor diesem Block keine Serie liegt, die nach dem Block identisch weitergeht
   (unterscheidet 4×30/30-Opener von einem 30/30-Workout ohne Primer).

Geeicht an der Bibliothek: **47 von 50** Qualitäts-`.zwo` bestehen. Die drei anderen
sind echte Abweichungen (`KA_1x10_SwSp_3x12` – widerspricht der KA-Treppe im Skill ·
`IE_SwSp-FatMax-nüchtern` – bewusst · `5x12LC` – erster Satz ohne Primer). Gegen die
echten Workouts seit Juli: alle 8 Fehlfälle erkannt, alle 5 korrekten bestanden.

**Lauf** (≥ 2 Schritte ≥ 97 % Pace und ≥ 2 min gilt als Qualität): vor dem ersten
Intervall mindestens **3 Steigerungen** (≤ 60 s, ≥ 110 % Pace). Für Läufe gab es vorher
keinen Standard – er gilt ab 9.12.

**Ausnahme:** `Warmup-Abweichung: <Grund>` in der Workout-Beschreibung (Muster wie
die ⛽-Begründung). Workouts mit Freeride-Schritten (Tests) sind ausgenommen – sie
folgen dem festgelegten Testprotokoll.

**Nicht lesbar:** Qualitäts-Workout (am Namen erkannt) ohne `workout_doc` → Befund
„einmal in intervals.icu öffnen".

## Umfang

- Geprüft werden Workouts **ab heute**, die noch nicht mit einer Aktivität gepaart sind.
  Vergangenes lässt sich nicht mehr reparieren und soll keine Commits blockieren.
- intervals.icu nicht erreichbar → Hinweis, kein Block (wie beim Fueling-Check).

## Nicht umgesetzt – und warum

Vorgeschlagen war auch: *Eigenbau muss auf `· Coach` enden und im Index stehen.*
**Nicht maschinell prüfbar:** intervals.icu speichert nicht, ob ein Workout aus einer
`.zwo` kam, und den Namen vergibt der Coach in beiden Fällen frei. Jede Umsetzung würde
Bibliotheks-Workouts falsch blocken. Die Struktur-Prüfung oben gilt aber für **jedes**
Qualitäts-Workout, egal woher – sie deckt den eigentlichen Schaden ab. Die
`· Coach`-Konvention bleibt als Schritt im Coach-Skill.

## Absicherung

Testgetrieben in `tests/test_workout_check.py`: der echte 9.12.-Fall, die KW49-Variante,
SwSp/MIT/Opener-Formen, 30/30 und 6×3 ohne Primer, Läufe mit und ohne Steigerungen,
Begründung, Freeride, Zeitraum, Einbindung in `validate_plans.py` – plus ein Test, der
**die ganze Bibliothek** durch die Regel schickt, damit eine neue `.zwo` ohne Primer
auffällt.
