# Fortschritts-Log

## FTP-Verlauf

| Datum | FTP | W/kg | Gewicht | Methode | Notiz |
|---|---|---|---|---|---|
| 01.11.2023 | 271W | – | – | intervals.icu/Strava | Historischer Wert |
| 19.02.2024 | 300W | – | – | intervals.icu/Strava | Historischer Wert |
| 18.09.2024 | 286W | – | – | intervals.icu/Strava | Historischer Wert |
| 18.12.2024 | 301W | – | – | intervals.icu/Strava | Historischer Wert |
| 04.05.2025 | 324W | – | – | intervals.icu/Strava | Historischer Wert |
| vor Projektstart | 324W | 3,34 | 97 kg | – | Historischer Wert |
| 29.03.2026 | 310W (geschätzt) | 3,48 | 89 kg | Schätzung | Projektstart |
| 04.04.2026 | 317W | 3,60 | 88 kg | 3+10min outdoor (Coggan 90%) | Feldtest, 10min Avg 352W |
| 04.04.2026 | 305W | 3,47 | 88 kg | Sentiero metabolisches Modell | 4iiii – historisch |
| 01.10.2026 | 300W | 3,21 | 93,6 kg | 3+10 Rolle/XCadey · 10min geschätzt | Baseline Winter 26/27 (Referenz für das Winterziel +8–12 %) · 3min 441W gemessen · 10min nach 2:01 @ 328W abgebrochen (mental, Arbeitstag) → Stefan: 333W wären drin gewesen → 333 × 0,90 = 300W · Ausnahme, kein vollwertiger Test |

| **29.11.2026** | **305W** | **3,26** | **93,6 kg** | **3+10 Rolle/XCadey · 10min unterpaced, Modellwert** | **Aktiver Referenzwert** · 10min 331W gemessen (= FTP 298W), Erwartungsbereich aus drei Rechenwegen 337–345W ⇒ 303–310W → **Mitte 305W gesetzt** · Entscheidung Stefan 29.11.: kein Nachtest, Bestätigung im Test KW01/27 · +1,7 % über Baseline |

## Historischer Vergleich

| | Früher | Jetzt | Δ |
|---|---|---|---|
| FTP absolut | 324W | 305W | −19W (−5,9%) |
| Gewicht | 97 kg | 93,6 kg | −3,4 kg (−3,5%) |
| W/kg | 3,34 | 3,26 | −0,08 (−2,4%) |

*Gewichtsverlauf: 97 kg (2023) → 91 kg (1.6.2026, Tiefstwert) → **93,6 kg (Ø 30 Tage, Stand 20.9.2026)**. Quelle ab jetzt: intervals.icu-Wellness, der Coach liest den Wert bei jedem Aufruf aus. Die Pause nach dem Unfall am 28.6. und das reduzierte Volumen im Sommer erklären den Wiederanstieg. Relevanz: beim Laufen wird jedes Kilo bei jedem Schritt getragen (~200 ml O₂/kg/km), auf dem flachen Rad zählen absolute Watt — Gewicht wirkt sich beim Laufen deutlich stärker aus.*

## VO2max-Verlauf

| Datum | VO2max | Quelle | Notiz |
|---|---|---|---|
| 29.03.2026 | 44 | COROS (unzuverlässig) | Projektstart |
| 04.04.2026 | **59 ml/min/kg** | **Sentiero** | Metabolisches Profil – realistischer Wert |

## Lauf-Entwicklung

| Datum | Schwellenpace | 5km Prognose | Notiz |
|---|---|---|---|
| 29.03.2026 | 6:03/km | 29:11 | Projektstart – Schätzwert, nie durch einen Wettkampf belegt |
| 20.09.2026 | **6:28/km** | ~31:15 | 🏁 10km-Wettkampf 6:31/km @ Ø HF 183 (66min) → Schwellenpace 6:03 → **6:28**, LTHR 179 → **185** (TrainingPeaks-Erkennung, von Stefan freigegeben). Zonen in `profil.md`, `generate.py` und Coach-Skill umgestellt. In intervals.icu übernommen (20.9.). |

## Nächster FTP-Test

**Testfenster:** So 29.11.2026 (KW48) ✅ gefahren – 10min 331W unterpaced → **FTP 305W gesetzt** (Modellwert, Stefan 29.11.: kein Nachtest nächste Woche) · **nächster Test KW01/27** (4.–10.1.2027) – FTP-Test #2 + 5km-Zeitfahren, Kollision mit dem Südtirol-Urlaub offen (COACH_MEMORY 8) · **am Wochenende** (Stefan, 1.10.2026: keine Tests mehr an Arbeitstagen, mental zu zehrend).
**Methode:** Sentiero 3+10min · Tarmac mit XCadey auf der Rolle, kein ERG · XCadey → DURA, **nur diese eine Datei** (Offset Rolle ÷ XCadey = 1,00, am 29.11.2026 über sechs Dauern bestätigt) · **Pacing-Vorgabe mit absoluten Watt in Zeile 1 der Description** – ohne Zahl im Kopf wurde beide Male falsch gepaced.
**Baseline:** 300W (1.10.2026) · Winterziel +8–12 % → **~325–335W** bis KW09/27 · **Stand KW48: 305W = +1,7 %** nach 8 Wochen. Die verbleibenden +6–10 % müssen aus Block 2 (VO2max), Block 3 (Volumen) und Block 4 (Spezifik) kommen – das Ziel ist ambitioniert, aber die FTP-wirksame Arbeit liegt noch vor uns.
**Zu bestätigen in KW01/27:** 10min ≥ **339W** (= 305 ÷ 0,90). Pacing-Vorgabe: min 1–2 bei 335W, min 3–7 bei 340–345W, ab min 8 alles · HF ab min 4 bei 180+ · **flache MyWhoosh-Strecke**, kein Gelände.

**KW40-Baseline (1.10.2026) – Details:** Warmfahr-Stufen XCadey 147/174/205/237W · 3min All-Out **441W** (30s-Abschnitte 448·445·431·437·435·451 – sehr gleichmäßig) · 10min abgebrochen nach 2:01 @ 328W (HF 180), max HF 199 · Offset Tacx ÷ XCadey: Stufen 1,03–1,05, 3min 1,01, 10-min-Versuch 0,99, Ausfahren 0,99 → **Faktor 1,0** · Tacx-Aufzeichnung in intervals.icu gelöscht (DURA bleibt).

**KW48-Test (29.11.2026) – Details:** Readiness 82 🟢, TSB −3 am Testmorgen (geplant war +5 bis +10), Gewicht 93,5 kg.
Warmfahr-Stufen XCadey 137/177/207/236W (HF 123/137/146/156).
- **3min: nach 2:14 abgebrochen.** 15s-Abschnitte 468·453·481·474·484·433·444·429·459 → Start ~160 % FTP, also
  ~30–40W über dem KW40-Wert, der über die vollen 3min gleichmäßig lief (441W). Klassisches Überpacing, W' nach
  2:14 leer. Kein verwertbarer P3 – die 441W vom 1.10. bleiben die Referenz (bester 3min-Fensterwert heute: 396W).
- **10min: komplett gefahren, 331W** (XCadey) → rechnerisch FTP 331 × 0,90 = 298W, **aber als Messwert nicht
  gültig** (Pacing + Gelände, s.u.). Minutenverlauf 308·310·312·311·311·328·328·325·376·404W – 1. Hälfte 310W, 2. Hälfte 352W,
  **letzte 2min 390W**. HF 160→192, LTHR 185 erst in min 7 erreicht. Also kein Ausbelastungs-, sondern ein
  Pacing-Ergebnis: der Wert ist eine **untere Schranke**.
- **Wo der Wert wirklich liegt – drei Rechenwege:** (1) Endspurt: die besten 5min des Tages (352W) lagen in der
  2. Hälfte des Intervalls, frisch und gleichmäßig sind daraus ≥345W drin. (2) CP/W' aus dem sauberen KW40-3min:
  P10 = 441 − W' × 0,00389; mit W' 25–27 kJ (April-Messung 28,1 kJ, auf XCadey skaliert) → **336–344W**.
  (3) Quercheck 4iiii: 10min 352W (4.4.2026) × 0,957 (Verhältnis der 3min-Werte XCadey/4iiii, 441/461) → **337W**.
  → Erwartungsbereich **337–345W ⇒ FTP 303–310W** (3,26–3,33 W/kg). **Gesetzt: 305W** (Mitte) – Stefans
  Entscheidung vom 29.11., in KW01/27 zu bestätigen statt in KW49 nachzutesten. Die Mitte und nicht das obere
  Ende, weil (a) die SwSp 3×20 @ 275W in KW47 bei RPE 7-8-8 und +11 bpm Drift zu ~90 % FTP passen, also eher
  für 300–310 als für 315 sprechen, und (b) eine zu hohe FTP im VO2max-Block der teurere Fehler ist: 4×4 bei
  112 % wären mit 310W schon 347W statt 342W, und abgebrochene Intervalle kosten mehr als ein 2 % zu leichter Reiz.
- **🎮 MyWhoosh-Gelände als zusätzlicher Störfaktor (Stefans Beobachtung, in den Daten bestätigt):** Die freie
  Fahrt ist bei MyWhoosh **nicht flach** – die Strecke hat ein Profil, die Rolle simuliert es, und die Watt
  folgen dem Gang. Gesamtstrecke nur 53 Hm (max. ±1,1 % Steigung), aber im 10min-Versuch lief die erste Hälfte
  **leicht abwärts** (−5,2 m) und die zweite **leicht aufwärts** (+5,4 m). Bei 101,5 kg Systemgewicht und 38–40 km/h
  sind das rund **−20W Widerstand in der ersten und +20W in der zweiten Hälfte** – genau die Richtung, in die
  seine Leistung lief (min 1–4 312W / min 6–10 350W). Bergab sinkt der Widerstand, und wer nicht hochschaltet,
  tritt unbemerkt zu wenig. Geschwindigkeit schwankte 36,7–45,7 km/h, Kadenz im 3min-Versuch 93 → 107.
  **→ Für den nächsten Test eine flache Strecke wählen** (offene Frage an Stefan: bietet MyWhoosh das?).
- **Offset Rolle ÷ XCadey = 1,00, Frage geschlossen:** 1min 1,005 · 2min 1,004 · 3min 0,994 · 5min 0,998 ·
  10min 0,998 · 20min 0,996 · Gesamt-Ø 214,0 vs. 213,3W. Nur unter 150W liest die Rolle ~5 % höher (145 vs. 137W),
  ab 180W ≤1,5 %. → Ab jetzt nur noch eine Datei (DURA/XCadey) aufzeichnen; die MyWhoosh-Datei vom 29.11. muss
  aus der Belastungsrechnung raus (ATL 42,3 → 54,2 statt 45,7).

---

## Power-PR-Referenz (3/10/20min)

*Referenzwerte für PR-Erkennung im Coach-Skill. Wird automatisch aktualisiert wenn ein neuer PR erkannt und bestätigt wird.*

| Dauer | Bestwert (W) | Datum | FTP-Proxy | Notiz |
|---|---|---|---|---|
| 3min | **441W** | 01.10.2026 | – (anaerob, kein FTP-Proxy) | Baseline KW40 · XCadey/Rolle |
| 10min | **331W** | 29.11.2026 | 298W (nicht gesetzt) | Erster XCadey-10min-Wert · KW48-Test · **unterpaced** (letzte 2min 390W) + MyWhoosh-Gelände → untere Schranke · FTP stattdessen auf 305W gesetzt (Modellwert), Zielwert KW01/27 ≥ 339W |
| 20min | – | – | – | noch kein echter 20min-Versuch (29.11. bestes 20min-Fenster 240W, enthält Pausen) |

*Historisch (4iiii, nicht mit XCadey vergleichbar): 3min 461W / 10min 352W (04.04.2026) · 20min 341W (21.04.2025).*

**Schwellenwert für Ankündigung:** >2% über Referenzwert → Coach meldet PR und fragt ob FTP angepasst werden soll.

**Update-Logik:**
- Bei "ja" (FTP übernehmen): Bestwert + FTP in `athlete/profil.md` aktualisiert
- Bei "nein": Bestwert wird trotzdem hier aktualisiert, FTP bleibt
- Bei "warten": Bestwert wird hier aktualisiert → kein erneuter Hinweis beim nächsten /coach

---

## Lauf-PR-Referenz (1,5km / 5km / 10km)

*Referenzwerte für Distanz-PR-Erkennung im Coach-Skill (Check C). Quelle: intervals.icu Pace-Kurve (All-Time).*
*Schwellenwert: >2% schneller → Coach meldet PR.*

| Distanz | Bestzeit | Pace | Datum | Notiz |
|---|---|---|---|---|
| 1,5 km | 8:10 | 5:27/km | 22.02.2026 | All-Time aus intervals.icu |
| 5 km | 30:46 | 6:09/km | 22.02.2026 | All-Time aus intervals.icu |
| 10 km | **1:05:08** | **6:31/km** | **20.09.2026** | 🏁 Karlsfelder Seelauf – erster echter 10km-Wettkampf · Uhr-Split (offizielle Zeit nachtragen) · vorher 1:11:28 (18.03., Trainingslauf) |

**Kontext:** 5km-Pace 6:09/km stammt aus einem Trainingslauf (22.02.) und blieb im Seelauf unerreicht — die ersten 5 km liefen planmäßig bei ~6:40. Der 10km-Wert ist jetzt der einzige Wettkampf-Datenpunkt und damit die belastbarste Referenz der Lauf-Leistungsfähigkeit.

---

## CP/W'-Verlauf

*Wird automatisch nach jedem FTP-Test (Sentiero 3+10min) vom /coach-Skill aktualisiert.*
*Berechnung: CP = (P₂×t₂ − P₁×t₁)/(t₂−t₁), W' = (P₁−P₂)×t₁×t₂/(t₂−t₁)*

| Datum | CP [W] | W' [kJ] | 3min-Avg [W] | 10min-Avg [W] | FTP [W] |
|---|---|---|---|---|---|
| 04.04.2026 | 305W | 28,1 kJ | 461W | 352W | 305W (Sentiero · 4iiii) |
| 29.11.2026 | **284W** (untere Schranke) | 28,3 kJ | 441W (1.10., heute Abbruch nach 2:14) | 331W | **305W** (Modellwert) |

*29.11.2026: Aus diesem Test allein ist CP/W' nicht bestimmbar – der 3min-Versuch brach nach 2:14 ab. Gerechnet
aus dem sauberen KW40-3min (441W) und dem heutigen 10min (331W). Weil die 10min unterpaced waren, ist CP eine
untere Schranke; mit einem gleichmäßigen 10min von 340W ergäbe dieselbe Rechnung CP ≈ 297W bei W' ≈ 26 kJ.*
| 01.10.2026 | **~287W** | **~27,8 kJ** | 441W | (333W geschätzt) | **300W** (XCadey · 10min geschätzt) |

*CP = (352×600 − 461×180) / 420 = 305W · W' = (461−305) × 180 = 28.080 J*
*1.10.2026: CP = (333×600 − 441×180) / 420 = 287W · W' = (441−333) × 180 × 600 / 420 = 27,8 kJ – rechnerisch, weil der 10min-Wert geschätzt ist. Nächster Eintrag nach KW01/27.*
