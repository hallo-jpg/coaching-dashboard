# Modul: Proaktive Checks (A–D)

*Geladen aus `SKILL.md` – bei jeder Wochenplanung nach dem Kontextladen.*
*Die Checks erzeugen keinen eigenen Modus. Ihr Output steht in Schritt 4 direkt nach 🎯 Standort,
in dieser Reihenfolge: D (Deload) → A (Test-Ankündigung) → B (Power-PR) → C (Lauf-PR). Kein Befund = kein Output.*

---

## Check A: Test-Ankündigung (FTP und Lauf-Benchmarks)

**Quelle:** `planung/periodisierung.md` → Tabelle „Testfenster" (FTP #1–#3, 5km, 10km-Benchmark).

1. Für jedes Testfenster: `tage_bis_test = Testtag − heute` (Testtag = der genannte Tag – Tests liegen immer auf
   Sa oder So, R-3.7; ohne Tagesangabe den Sa der KW annehmen).
2. Falls `14 < tage_bis_test ≤ 21` → Ankündigung:

```
📊 [Test] in ~3 Wochen (KW[N] · [Tag, Datum])
Voraussetzungen: ≥3 Tage ohne Qualität davor · Readiness ≥ 70 · kein Reisetag direkt davor
Soll ich die Testwoche jetzt vorplanen? → [ja] / [verschieben auf KW[N+1]]
```
- **ja** → Modul `modules/ftp-test.md` (FTP) bzw. Testwoche mit Mini-Taper (Lauf) planen.
- **verschieben** → Testfenster in `periodisierung.md` um 7 Tage verschieben (Zustimmung liegt mit der
  Antwort vor), Akte-Eintrag `→ [Test] KW[N] auf KW[N+1] verschoben`.

**Kein HF-160-Check mehr** (R-7.8): Die Lauf-Aerobie misst das Dashboard-Chart „Pace bei HF 160“
aus allen Easy-Läufen – nicht als eigene Einheit einplanen. Lauf-Leistung messen die 5km-/10km-Zeitläufe.

---

## Check B: Power-PR-Erkennung

⚠️ **Nur Werte derselben Messquelle vergleichen.** Die Referenzen in `athlete/fortschritt.md` →
„Power-PR-Referenz" sind seit der Baseline KW40 XCadey-Werte (Rolle/XCadey); Werte vom alten 4iiii-Setup sind
nicht vergleichbar. Rollenfahrten auf dem Aeroad (Tacx-Leistung): Offset 1,00, keine Umrechnung (R-6.8) – ein
Rollen-PR gilt trotzdem nur als Hinweis, nie als FTP-Update-Grundlage.

1. `pr_neu` = höchster 3/10/20min-Wert der letzten 4 Wochen (`get_power_curve` bzw. Aktivitäten).
2. `pr_neu > pr_ref × 1,02` → PR-Flag. Jede Dauer unabhängig; bei mehreren nur **ein** Hinweis
   (Priorität 10min → 20min → 3min), alle Werte trotzdem in `fortschritt.md` eintragen.
3. FTP-Proxy: 10min × 0,90 · 20min × 0,95 · 3min = kein Proxy (nur W'-Signal).

```
💪 Neuer [X]min-Power-PR: [pr_neu]W (vorher [pr_ref]W, +[delta]%) → deutet auf FTP ~[proxy]W.
Aktuell gespeichert: [FTP]W. FTP aktualisieren? → [ja] / [nein] / [warten]
```
- **ja** → FTP-Update wie in `modules/ftp-test.md`, Abschnitt „FTP übernehmen".
- **nein / warten** → nur PR-Wert in `fortschritt.md`, Akte-Eintrag. Kein erneuter Hinweis bis > 2% darüber.

Der formale Test bleibt der Standard für FTP-Updates (`modules/ftp-test.md` → Grundsatz) – ein PR-basiertes
Update nur mit ausdrücklichem „ja" von Stefan.

---

## Check C: Lauf-PR-Erkennung

**Teil 1 – Schwellenpace:** Nur aus einem **Wettkampf oder formalen Zeitlauf** (≥ 5 km, Vollgas) ableiten –
nie aus Intervallen oder Trainingsläufen mit Confoundern (R-1.7); bis zum 5-km-Test KW05/27 keine Vorab-Korrektur (R-1.6).
Zeitlauf 10 km: Schwellenpace ≈ 10km-Pace × 1,00 (bei ~60–66 min Dauer ≈ Schwellendauer) ·
5 km: ≈ 5km-Pace × 1,05. Liegt der neue Wert > 2% schneller als die gespeicherte Schwelle (Kennzahl `schwellenpace` in `athlete/profil.md`):

```
🏃 Neue Schwellenpace: [pace]/km (bisher [Kennzahl schwellenpace]) aus [Lauf, Datum].
Neue Zonen: Z1 Easy [S+57 … S+132] · Z2 Aerob [S+27 … S+57] · Z3 Schwelle [S−18 … S+12] · Z4 VO2max [S−63 … S−18]
Übernehmen? → [ja] / [nein]
```
**ja** → alle Stellen der Zeile `schwellenpace` in der Tabelle „Kennzahlen – wo sie stehen“ (`CLAUDE.md`):
`athlete/profil.md` (Kennzahl `schwellenpace`, Laufprofil mit 5-km-Prognose und Easy-Run-Tempo, Laufzonen,
Herkunft in Sekunden, intervals.icu-Tempozonen), `CLAUDE.md` Zeile Lauf-Schwellenwerte, `COACH_MEMORY.md` → R-1.4,
VO2max-Paces (R-1.6), Easy-Band (R-2.3, R-3.5), `pace_pct`-Umrechnung (R-6.13), Skill Schritt 4 (Lauf-Budget,
Lauf-Workouts: 100 %, Easy, Schwelle, VO2max), `modules/retro.md` (Bewertung Lauf Easy, Easy-Grenze Kennzahl 4),
`planung/workout_index.md` (Lauf-Abschnitt), `generate.py` → `get_zone_data()` (Lauf-Zonen), `athlete/fortschritt.md`
(Lauf-Entwicklung), Akte-Eintrag. **Stefan bitten, die Schwelle auch in intervals.icu zu setzen** – sonst zielen
alle `pace_pct` falsch. Danach `python3 consistency_check.py` – meldet übersehene ✔-Stellen; ✋-Stellen von Hand.

**Teil 2 – Distanz-PR:** `get_pace_curve` (1,5 / 5 / 10 km) vs. „Lauf-PR-Referenz" in `fortschritt.md`.
> 2% schneller → Hinweis + Frage „PR speichern?". Priorität 5 km → 10 km → 1,5 km.

Keine Läufe in 4 Wochen → Check C überspringen.

---

## Check D: Deload-Signal & Test-Readiness

**Teil 1 – Deload-Signal** (erste zutreffende Zeile gewinnt):

| # | Bedingung | Schwere |
|---|---|---|
| 1 | TSB < −30 an ≥ 3 aufeinanderfolgenden Tagen | 🔴 |
| 2 | HRV 7d-Schnitt > 10% unter 30d-Basis an ≥ 5 Tagen | 🟡 |
| 3 | ACWR (ATL ÷ CTL) > 1,5 | 🟡 |
| 4 | Lauf-km zwei Wochen in Folge > +10% **und** Stefan meldet Beschwerden | 🟡 |

```
⚠️ Deload-Signal: [Begründung]
Empfehlung: KW[N] als Entlastung (−40–50% TSS, keine Qualität, Laufvolumen −30%)
Soll ich KW[N] so planen? → [ja] / [nein]
```
Liegt ohnehin eine geplante Entlastungswoche an: nur erwähnen, keine Frage.

⚠️ Bei niedriger CTL (< 35) ist ACWR > 1,5 fast unvermeidlich, sobald die Rampe läuft – dann nur 🟡 ausgeben,
wenn zusätzlich Readiness < 60 oder HRV-Signal vorliegt.

**Teil 2 – Test-Readiness** (nur ohne Deload-Signal): TSB +5…+15 · HRV 7d ≥ 30d-Basis · ≥ 21 Tage seit
letztem Test · kein Event in 10 Tagen → Hinweis „gute Testbedingungen in den nächsten 3 Tagen – einplanen?".
Bei „nicht jetzt": Akte-Eintrag `→ Test-Readiness-Hinweis unterdrückt bis [heute + 14]`.
