# iPhone-Widget „Coach Heute“ – Design

Stand 17.12.2026 · von Stefan freigegeben („Sieht gut aus“, Vorschau `widget-ios/vorschau.png`)

## Wozu
Stefan will die wichtigsten Dashboard-Zahlen auf dem Home- und Sperrbildschirm sehen, ohne das Dashboard zu öffnen:
Wie erholt bin ich, was steht heute an, wo steht die Woche.

## Ziele
- Readiness (Ring, Farbe nach Wert, Wort gut/mittel/niedrig), heutige und nächste Einheiten, Kern-Markierung 🎯, erledigt ✓, Ruhetag.
- Form (TSB), Fitness (CTL), Wochen-TSS Ist/Soll; in Extra groß die CTL-Kurve 6 Wochen + Prognose.
- Sperrbildschirm: Readiness-Ring, Rechteck (Readiness, heute, Form), Zeile „Heute: …“.
- Aktualisierung ca. alle 30 min (wie das Dashboard), Refresh-Knopf ab Mittel.

## Nicht-Ziele / Anti-Ziele
- Keine Planänderungen aus dem Widget (nur Anzeige).
- Kein API-Schlüssel im Widget, kein Zugriff auf intervals.icu vom iPhone.
- Keine neuen Kennzahlen oder Berechnungen: das Widget zeigt dieselben Werte wie das Dashboard.

## Ansätze
1. **Generator schreibt `docs/widget.json`** (gewählt): bei jedem Rebuild (30 min) mit dem Dashboard; Widget liest die Datei von GitHub Pages. Einfach, so aktuell wie das Dashboard. Nachteil: die Datei ist öffentlich lesbar – wie Dashboard und Repo heute schon (Repo ist öffentlich, Passwort nur im Browser; Stefan informiert 17.12.).
2. Morgen-Check-in schreibt die Werte direkt ins Widget-Artefakt: privat, aber nur 1× am Tag aktuell und abhängig vom Check-in.
3. Widget fragt intervals.icu selbst ab: bräuchte den API-Schlüssel im Widget – ausgeschlossen.

## Datenformat `docs/widget.json`
```json
{"at": "ISO-UTC", "kw": 51, "readiness": 75 | null, "ctl": 41.2, "atl": 49.0, "tsb": -7.8,
 "tss_done": 123, "tss_plan": 414,
 "days": [{"date": "2026-12-14", "name": "LIT 45min – 186W (Rolle) + Kraft O", "short": "LIT 45min",
           "tss": 33, "kern": false, "done": true, "rest": false}],
 "ctl_hist": [42 Werte, letzter = heute], "ctl_fc": [heute, Prognose bis 14 Tage]}
```
- `readiness` ist `null`, solange die Biometrie des Tages fehlt (Dashboard zeigt dann „–“).
- `short`: höchstens 15 Zeichen (passt in Klein): Emojis weg, Teil vor „ – “, Klammern weg, „Lauf-…“ → „Lauf “ + Intervallangabe, Füllwörter (progressiv, locker) weg, Plyo-Vorsatz weg; notfalls an Wortgrenze gekürzt.
- Keine HRV, kein Schlaf, kein Gewicht in der Datei (nicht nötig fürs Widget).

## Widget
Entwurf in `widget-ios/` (widget.js, widget.json), Prüfung mit dem Widget-Checker; wird als privates Claude-Artefakt veröffentlicht, sobald `docs/widget.json` live ist.

## Dem Umsetzer überlassen
Wo genau im Generator die Datei geschrieben wird; Tests in `tests/test_generate.py`.
