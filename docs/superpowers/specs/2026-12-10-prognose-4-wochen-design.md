# Fitness & Form: Prognose 4 Wochen aus dem Plan – Design (kurz)

*10.12.2026 · kleine Änderung · Dashboard (Superpowers: Brainstorming → Plan → TDD → Verifikation)*

## Warum
Die gestrichelte Prognose zeigt jede Woche nach unten. Der Grund: Die nächste Woche wird erst am Sonntag auf
Tage verteilt. Bis dahin steht im Wochenentwurf (`planung/kw[N].md`) nur der Wochenwert (z.B. KW51 „~460“), und
die Tage tragen „–“. Die Prognose rechnet diese Tage mit 0 – Fitness und Form fallen scheinbar.
Stefan: *„Stand heute, wenn es klappt wie geplant, was wäre die Prognose – das ist die Frage und der Mehrwert der
Grafik.“* Perfekt muss sie nicht sein, aber realistisch mit dem Wissen von heute.

## Ziele
- Die Prognose reicht bis **Sonntag von KW+3** – so weit wie der „Ausblick 4 Wochen“ daneben.
- Kein Tag eines geplanten Trainingstags zählt mehr als 0, nur weil er noch nicht fein geplant ist.
- Man sieht, welcher Teil fest geplant und welcher grob geschätzt ist.

## Nicht-Ziele / Anti-Ziele
- Keine Genauigkeit vortäuschen: grobe Werte bleiben erkennbar grob.
- Keine neue Datenquelle: `periodisierung.md` wird nicht gelesen. Fehlt eine kw-Datei, zählt die Woche 0,
  so wie heute.
- Wochenplan-Karte, Ausblick, Readiness usw. bleiben unverändert.

## Ansätze (Stefan hat A gewählt)
- **A – Grobe Werte, 4 Wochen weit (gewählt):** pro Tag der beste vorhandene Wert, Wochenwert als Ersatz,
  der grobe Teil wird heller gezeichnet.
- B – nur bis Ende nächster Woche, aber mit Wochenwert-Ersatz: behebt den Knick, schaut aber nicht bis
  Urlaub oder Test.
- C – Prognose entfernen: verliert auch den heute schon richtigen Teil (laufende Woche mit ICU-Workouts).

## Das Design
**Last pro Tag** (für jeden Tag nach heute bis zum Horizont), in dieser Reihenfolge:
1. **fest:** ein geplantes Workout in intervals.icu (`icu_training_load`, wie heute);
2. **fest:** sonst die Tages-TSS aus `planung/kw[N].md` (wie heute);
3. **grob:** sonst ein Anteil am Wochenwert (`**Total**` der kw-Datei). Dieser Rest ist der Wochenwert minus
   die Summe aller Tage dieser Woche, die schon einen Tageswert (ICU oder kw-Datei) haben, mindestens 0. Er
   wird gleichmäßig auf die offenen **Trainingstage** der Woche verteilt.
   - Kein Trainingstag ist ein Tag, dessen Einheit „Ruhetag“ ist oder nur aus 🏖️ Urlaub oder
     „optional“-Einheiten besteht.
   - Beispiele: KW51 (Total 460, 6 Trainingstage, keine Tageswerte) → je ~77; KW53 (Total ~0) → 0;
     KW52/KW1 haben Tageswerte → Stufe 2.

**Darstellung:**
- Bis zum Tag vor dem ersten groben Tag bleibt die Prognose gestrichelt wie heute.
- Ab dem ersten groben Tag wird sie **heller und gepunktet** gezeichnet (gilt für Fitness, Ermüdung und Form) –
  auch über spätere Wochen mit Tageswerten, weil Fitness und Ermüdung die Schätzung weitertragen (Coach-Entscheidung).
- Die Legende bekommt den Eintrag „grob (Wochenwert)“.
- Der Tooltip zeigt bei groben Tagen „Prognose (grob)“.
- Die Kopfzeile bleibt: „Prognose [Enddatum] aus dem Plan: CTL x · Form y“, mit dem Ende von KW+3.

**Nebenbei – Lauf-HF in der Zonen-Kachel:** In `get_zone_data()` kommen die Lauf-HF-Bereiche auf die Werte aus
`athlete/profil.md` und intervals.icu: Z1 ≤ 165 · Z2 166–174 · Z3 175–189 · Z4 ≥ 190. Bisher standen dort
150–165 / 165–176 / 176–189 / 189–200. Die Polarisation rechnet schon mit den icu-Zonen und bleibt unverändert.

**Mitziehen:** In CLAUDE.md muss die Beschreibung der Karte „Fitness & Form“ zur neuen Reichweite und zum
groben Teil passen.

## Dem Builder überlassen
- Wie Trainingstage technisch erkannt werden (Muster in der Einheiten-Spalte). Die Testfälle oben gelten.
- Wie die Pfade in fest und grob geteilt werden (z.B. zwei Pfade mit gemeinsamem Übergangspunkt).
- Genaue Farbe und Strich des groben Teils, passend zum bestehenden Stil.

## Prüfung
- Testgetrieben in `tests/test_generate.py`:
  - Verteilung des Wochenwerts (KW51-Fall, Rest-Fall, Ruhetag/Urlaub/optional);
  - Horizont Ende KW+3;
  - Trennung fest/grob;
  - HF-Bereiche.
- Vor „fertig“: Dashboard lokal erzeugen und die Karte im Browser ansehen (Screenshot). Die Prognose darf
  ohne Planänderung nicht mehr abknicken.
