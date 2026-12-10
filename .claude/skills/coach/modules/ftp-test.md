# Modul: FTP-Testwoche, Auswertung & FTP-Update

*Geladen aus `SKILL.md` – wenn eine Testwoche geplant wird (Check A „ja"), Stefan ein Testergebnis meldet
(„neues FTP", „10min: XXX W") oder ein PR-basiertes FTP-Update bestätigt wurde.*

## Setup (entschieden, Stefan 24.9.2026 – Regel R-6.11)

**Tarmac SL8 mit XCadey auf den Tacx Flux.** **Nur eine Datei: XCadey → COROS DURA** – keine
Parallelaufzeichnung (Offset Rolle ÷ XCadey = 1,00, R-6.8). **Kein ERG-Modus** – freie Fahrt (`freeride`,
Sim-Modus, flache Strecke), geschaltet wird am Tarmac. Ventilator an, XCadey vor dem Start nullen, Tacx-Spindown nach 10min Warmfahren.
Flache Strecke in MyWhoosh (R-6.9, Auswahl offen: R-8.1). Alle Wintertests (KW40, KW48, KW05/27, KW09/27) identisch
aufbauen – nur die Differenz zählt.

## Testwoche (Mini-Taper)

| Tag | Einheit | TSS ca. |
|---|---|---|
| T-3 | Ruhetag | – |
| T-2 | LIT 1h locker | ~30 |
| T-1 | Easy-Lauf 30min **oder** LIT 45min mit 3×1min zügig | ~25 |
| **T-0** | **🔬 FTP-Test 3+10min** | ~75 |
| T+1 | Ruhetag | – |
| T+2/3 | LIT lang, Recovery-Charakter | ~40–55 |

**T-0 liegt immer auf Sa oder So** (R-3.7 – werktags nach der Arbeit mental zu zehrend). Keine Qualität in den 3 Tagen davor. Readiness ≥ 70 am Testtag, sonst um 1–2 Tage schieben.

**Indoor-App MyWhoosh:** Der Test läuft ohne ERG (R-6.11 – maßgeblich). In MyWhoosh schalten `freeride`-Schritte
das ERG ab, dann zählt das reale Streckenprofil (Sim-Modus) – Stefan, 10.12.2026: „ja tut es und dann zählt die
reale Strecke“ (R-6.12). Deshalb **flache Strecke Pflicht** (R-6.9); welche, wird vor dem Test KW05/27 mit Stefan
festgelegt (R-8.1) – nicht selbst wählen (R-5.1). DURA koppelt **nur den XCadey**, nie den Flux.

**Workout in intervals.icu:** `type: "Ride"`, Name ohne Emoji: „FTP-Test Sentiero 3+10min", Zeile 1 der
Description: „Kein ERG (freie Fahrt), flache Strecke [Name aus R-8.1]. XCadey an DURA." plus Pacing-Vorgabe mit absoluten
Startwatt und Checkpoint (R-6.11 – nie nur „All-Out“). Schritte als Description-Route (freie Fahrt in den
All-Outs).

## Protokoll Sentiero 3+10min

1. **20 min progressiv warmfahren** in Stufen à 5 min: ~50 / 60 / 70 / 80% der aktuellen FTP
   (`athlete/profil.md` → Kennzahlen) – jede Stufe sauber gleichmäßig.
2. 3 min locker (~50% FTP) – nicht direkt aus der 80%-Stufe ins All-Out
3. 3 min All-Out (nicht überpacen)
4. **10 min** aktive Erholung (~50% FTP) – seit 30.9.2026, vorher 5 min: zu kurz, W' ist danach nicht zurück
   und die 10 min (→ FTP und CP) fallen zu tief aus
5. 10 min All-Out (gleichmäßig, letzte 2 min alles)
6. 10 min ausfahren

Gesamt ~58 min. **Keine Abbruchregeln in die Description** (Stefan, 28.9.).

## Auswertung (wenn Stefan das Ergebnis meldet oder die Aktivität in intervals.icu liegt)

1. **FTP = XCadey-10min-Ø × 0,90** (aus der DURA-Datei).
2. **Offset:** fest 1,00 (R-6.8) – kein Offset-Faktor mehr aus dem Test, Indoor-Zielwatt = XCadey-Zielwatt.
3. **CP/W'** (wenn 3min-Ø bekannt): `CP = (P10 × 600 − P3 × 180) / 420` · `W' = (P3 − P10) × 180 × 600 / 420 / 1000` kJ.
4. **Doppelzählung:** Liegt doch eine zweite Datei vor (Rolle/App), Stefan einmal erinnern, sie in intervals.icu
   zu löschen oder von der Belastungsrechnung auszunehmen (R-6.11).
5. **Verdorbener Test** (belegter Ausführungsfehler, z.B. Pacing): rechnen statt verwerfen – Ablauf R-6.10.

```
📊 FTP-Test [Datum]
10min XCadey: [P10]W → FTP [FTP]W ([W/kg] W/kg @ [Gewicht aus profil.md]) · vorher [alt]W ([±%])
3min: [P3]W → CP ~[CP]W · W' ~[W'] kJ

Neue Zonen (Sentiero): Z0 <[.52] · Z1 [.52–.62] · Z2 [.62–.70] · Z3 [.70–.93] · Z4 [.93–1.03] · Z5 [1.03–1.38] · Z6 >[1.38]
Zielwatt: LIT 60% [x] · SwSp 89% [x] · KA 91% [x] · MIT 101% [x]
Übernehmen? [ja / nein]
```

## FTP übernehmen (bei „ja")

1. `athlete/profil.md`: Kennzahl `ftp_w` (+ „gültig seit“) im Block „Kennzahlen“, W/kg (Gewicht = aktueller
   30d-Schnitt aus profil.md), Zonen, Workout-Zielwatt.
2. `athlete/fortschritt.md`: FTP-Verlauf (Methode „3+10 Rolle/XCadey"), Power-PR-Referenz mit den neuen
   XCadey-Werten aktualisieren (nur dieselbe Messquelle vergleichen, Check B), CP/W'-Verlauf.
3. `generate.py` → `get_zone_data()`: `"ftp"` + alle 7 Rad-Zonen (`round(ftp × Grenze)`, untere Grenze +1W).
4. `CLAUDE.md`: FTP-Zeile und Fixpunkte der Kopftabelle.
5. Alle weiteren Stellen der Zeile `ftp_w` in „Kennzahlen – wo sie stehen“ (`CLAUDE.md`) mitziehen, ✋-Stellen von Hand (u.a. `COACH_MEMORY.md` R-6.6 LIT-Watt
   und R-6.8 FTP-Satz, `planung/workout_index.md` Wattangaben) – `python3 consistency_check.py` muss danach
   grün sein.
6. `COACHING_AKTE.md` (oben): `## [Datum] – FTP-Test KW[N]` mit 10min/3min, FTP alt → neu, CP/W'.
7. **Stefan erinnern, die FTP überall zu setzen:** intervals.icu, **COROS DURA** (outdoor) und
   **MyWhoosh** (indoor) – R-6.11. Die Tacx-App wird nicht mehr genutzt.
8. Bereits angelegte Rad-Workouts der nächsten 2 Wochen prüfen: Zeile-1-Watt an die neue FTP anpassen.
9. Commit + push.

**Grundsatz:** FTP-Update nur nach formalem Test oder ausdrücklich bestätigtem PR (Check B) – nie wegen
„fühlt sich schwerer/leichter an". Auswirkung auf den laufenden Block kurz kommentieren.
