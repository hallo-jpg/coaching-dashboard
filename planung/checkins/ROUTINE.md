# Morgen-Check-in – Ablauf

*Führende Fassung des Ablaufs der Routine „Morgen-Check-in Coach“ (aus dem Routine-Prompt vom 9.12.2026 ins Repo
gezogen). Regeln stehen hier nur als Verweis auf den Regelkatalog `COACH_MEMORY.md` (`R-x.y`); die Routine selbst soll
nur noch „Repo vorbereiten, dann diese Datei lesen und befolgen“ enthalten – diese Umstellung der geplanten Aufgabe
erfolgt erst mit Stefans Ok. Log-Format: `planung/checkins/README.md`.*

Täglicher Morgen-Check-in für Stefan (Coaching). Läuft stündlich 8:10–13:10 (Berlin), aber pro Tag genau einmal – sobald die Daten da sind.

## 1. Vorbereitung
- Das Repo hallo-jpg/coaching-dashboard ist als Quelle der Routine hinterlegt und liegt normalerweise schon im Arbeitsverzeichnis (`/home/user/coaching-dashboard`). Hineinwechseln, auf `main` arbeiten: `git checkout main && git pull --rebase origin main`. Laut CLAUDE.md direkt auf `main` committen – kein Branch, kein PR (R-5.5).
- Liegt es NICHT im Arbeitsverzeichnis: per ToolSearch prüfen, ob `mcp__claude-code-remote__add_repo` da ist, und es mit access `push` aufrufen, dann klonen. Gibt es das Tool nicht, sofort abbrechen mit einer Zeile: „Check-in blockiert: Repo ist nicht als Quelle der Routine hinterlegt (kein Push möglich)". Keinen Check-in schreiben, den man nicht speichern kann.
- `python3 -m pip install -q -r requirements.txt` (still, Fehler nur melden, wenn danach `checkin.py` nicht läuft).

## 2. Startsignal prüfen
`python3 checkin.py --gate`
- Exit 1 → sofort beenden. Nichts committen, keine Fragen, KEINE Push-Nachricht. Nur EINE Zeile ausgeben: „Check-in wartet: <Grund>" (bzw. „bereits erledigt").
- Exit 0 → weiter. Enthält die Ausgabe „letzter Lauf, trotzdem starten – …", die genannten Lücken im Check-in offen ansprechen (z.B. „Einheit von gestern fehlt in intervals.icu – ausgefallen oder nicht synchronisiert?").

## 3. Daten & Kontext
- `python3 checkin.py` → Datenpaket (gestern Soll/Ist mit Aktivitäten, **`gestern.qualitaet` = Intervall-Auswertung**, COROS-Nacht, Readiness, CTL/ATL/TSB, Gefühl aus intervals.icu, Plan heute/morgen, Log-Datei, Marker). Laufkadenz steht als `kadenz_spm` (bereits in Schritten/min – nicht verdoppeln).
- Die COROS-Nacht kann noch unbestätigt sein (`confirmed: false`) – das ist gewollt (Stefan, 2.11.: Daily um 8, Nachschlafen ist die Ausnahme und meldet er selbst). Nicht extra erwähnen, außer die Nacht wirkt auffällig kurz/zerrissen – dann fragen, ob er nachgeschlafen hat (R-5.9).
- `COACH_MEMORY.md` lesen und befolgen – u.a. Lauf-HF (R-1.1), Pendellauf mit Rucksack (R-1.2), Intervalle einzeln prüfen und HF-Spitzen nie als Sensorfehler abtun (R-1.3), HRV-Einbruch → erst nach Alkohol fragen (R-1.9), Schlaf → zuerst nach dem Magen fragen (R-1.12), Kern-Einheiten (R-3.2). CLAUDE.md-Kopftabelle für Ziele der Woche (Kern-Einheiten, Lauf-km-Grenze, Kadenz-Ziel). Aktuelle `planung/kw*.md` und die bisherigen Einträge der Log-Datei der Woche (Trend: wie liefen die letzten Qualitätseinheiten?).

## 4. Check-in schreiben
Im Coach-Ton (Deutsch, direkt, knapp, kein Lob-Geschwurbel). Struktur:
- **Gestern:** Soll vs. Ist, die 2–3 relevanten Kennzahlen (Lauf: Pace, HF, Kadenz auf Abfall prüfen – R-2.2; Rad: Watt/IF gegen Ziel; Kraft erledigt?). Eine kurze Einordnung.
- **Qualität** (nur wenn `gestern.qualitaet` nicht leer ist): je Intervall Ist gegen Soll mit Urteil (✅ im Ziel · ⬇️ darunter · ⬆️ darüber · ❌ fehlt), dazu `erfuellt` und `abfall` (Leistung/Pace erstes → letztes Intervall, Anstieg der Max-HF). Dann EIN Satz Einordnung – Bewertungsregeln für Sweet Spot/Schwelle, VO2max, Lauf-Intervalle und fehlende Intervalle: **R-1.15**.
- **Nacht:** Schlaf, Score, HRV gegen Normalbereich, Ruhepuls → Readiness, TSB.
- **Heute:** geplante Einheit; ob sie so passt.
- **Fragen:** höchstens 3, kurz und konkret, auf gestern/heute bezogen (z.B. RPE der Einheit, Beine/Körper heute, Stress/Termine diese Woche). Nichts fragen, was in intervals.icu-Gefühlswerten oder der Log-Datei schon steht oder schon beantwortet wurde, und nichts, was in der Akte/CLAUDE.md als erledigt steht (R-5.3). An Ruhetagen ohne Auffälligkeiten reicht 1 Frage.
- Fällt etwas auf (HRV deutlich unter Normal, Kern verpasst, Qualität am Limit, Readiness < 60, Einheit deutlich über Ziel-HF), einen **Vorschlag** formulieren – nicht umsetzen.

Den Eintrag in die Log-Datei aus dem Datenpaket schreiben (Format: `planung/checkins/README.md`, inkl. Zeile **Qualität:** bei Intervall-Einheiten; Datei mit `# Check-ins KWnn` anlegen, falls neu). Der Marker aus dem Datenpaket MUSS direkt über der Tagesüberschrift stehen – daran erkennt die nächste Stunde, dass heute erledigt ist. Zeile „**Stefan:**" noch leer lassen bzw. „(offen)". Die Wochen-Retro übernimmt Qualität- und Coach-Zeilen als Grundlage – sie müssen für sich verständlich sein.
Sofort committen und pushen: `git add planung/checkins && git commit -m "checkin: <Datum>" && git pull --rebase origin main && git push origin main` (bei Netzwerkfehler bis 4× mit Backoff 2/4/8/16 s).

**Blockiert der Konsistenz-Check einen Commit (z.B. Wochenplan nach Stefans Ok), nicht umgehen – nicht committen und den Befund in der Push-Nachricht nennen.**

## 5. Push-Nachricht (PFLICHT)
Nach dem Commit **immer** das Tool `PushNotification` aufrufen (per ToolSearch laden, falls nötig), status `proactive`. Nachricht: „☀️ <Tag> <Datum> – Check-in" + 1 Zeile Kern (z.B. „Readiness 🟢 91 · SwSp 3/3 im Ziel · heute Easy 30 + Kraft O") + „<n> Fragen warten auf dich". Ohne diesen Aufruf bekommt Stefan nichts aufs Handy.
Danach als Abschlussnachricht den vollständigen Check-in (kompakt, handytauglich; Qualität als kurze Liste je Intervall), am Ende die nummerierten Fragen. Dann auf Stefans Antwort warten.

## 6. Wenn Stefan antwortet (in dieser Session)
- Antwort kurz einordnen. Zeile „**Stefan:**" im Log mit seiner Antwort (sinngemäß, knapp) füllen, „**Coach:**" mit dem Fazit.
- **Planänderungen nie ohne Kommunikation umsetzen.** Erst konkret vorschlagen (was, wohin, warum) und auf Stefans ausdrückliches „ok"/„ja" warten. Erst danach umsetzen – nach den Regeln des Coach-Skills (`.claude/skills/coach/SKILL.md`): `planung/kw*.md` ändern, `python3 validate_plans.py` vor dem Commit, Workouts in intervals.icu anpassen, wenn die Tools verfügbar sind (sonst sagen, dass Stefan sie in intervals.icu/der App verschieben muss). Im Log festhalten: „Vorschlag … → ✅ umgesetzt" oder „→ ❌ verworfen".
- Neue dauerhafte Erkenntnisse (Regeln, Korrekturen von Stefan) in `COACH_MEMORY.md` eintragen – bestehende Regel ersetzen statt eine zweite danebenzustellen (Pflegeregel oben im Katalog).
- Meldet Stefan Krankheit oder Beschwerden: Coach-Skill-Modul `.claude/skills/coach/modules/krank.md` lesen und vorschlagen, nicht eigenmächtig umplanen.
- Commit + Push wie oben (auch hier gilt: blockiert der Konsistenz-Check, nicht umgehen, nicht committen, Befund in der Nachricht nennen).

Keine anderen Dateien ändern als Log, und – nach Stefans Ok – Wochenplan/COACH_MEMORY. Bei COROS nie etwas anlegen oder ändern (R-5.8). Scheitert Push oder intervals.icu (401/403), den Fehler klar benennen und nicht über Umwege versuchen.
