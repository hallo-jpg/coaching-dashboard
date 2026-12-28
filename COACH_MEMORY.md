# Coach-Memory – Regelkatalog

*Führende Quelle für alles, was der Coach über Stefan gelernt hat oder was Stefan korrigiert hat und das nicht aus
den Daten oder der allgemeinen Methodik folgt. Gilt in jeder Session – lokal wie in der Claude-App. Stand:
23. Dezember 2026.*

**Leseregel:** Ist die Anwendung einer Regel nicht eindeutig – und bei jeder Korrektur durch Stefan – den
Hintergrund lesen: `COACH_MEMORY_HINTERGRUND.md`, gleiche Nummer (R-1.3 → H-1.3).

**Pflegeregel:** Ein Thema = eine Regel mit stabiler ID. Neue Erkenntnis **ersetzt** den Wortlaut der Regel, statt
einen zweiten Eintrag danebenzustellen. Pro Regel: **Anwenden** (die Anweisung) · **Warum** (ein Satz) · Verweis auf
den Hintergrund, wenn es eine Geschichte gibt. Geschichte, Belege, Zitate und alte Werte gehören nach
`COACH_MEMORY_HINTERGRUND.md` (Ereignisse zusätzlich in `COACHING_AKTE.md`). Kennzahlen (FTP, Gewicht,
Schwellenpace, LTHR, HFmax, Easy-Cap, Offset, LIT-Prozent, Kraft-Modell, Kadenz-Ziel, Baseline) nur aus
`athlete/profil.md` → Kennzahlen zitieren. Offene Fragen stehen ausschließlich in Abschnitt 8.

---

## 1. Steuerung & Physiologie

### R-1.1 Lauf-HF liegt 25–30 bpm über Rad – Easy-Run-Cap nie unter 160
**Anwenden:** Easy-Cap **165**, nie unter 160 cappen – Easy-Läufe liegen bei 155–165 bpm. Erhöhte Lauf-HF nie als
Detraining oder Krankheit deuten. Aus **einem** Datenpunkt nach ungewohnter Belastung keine Fitnessdiagnose – erst
ab 3–4 vergleichbaren Einheiten. Laufzonen werden aus LTHR 185 abgeleitet, nie aus einer HFmax; HFmax 205 ist ein
beim Laufen beobachteter Wert ohne Max-Test, auf dem Rad wurde schon mehr gesehen (Stefan, 9.12.2026).
**Warum:** Stefans Lauf-HF liegt bei gleicher Belastung systematisch 25–30 bpm über dem Rad – aus HF-Prozenten
abgeleitete Laufzonen waren schon dreimal falsch.
→ H-1.1

### R-1.2 Pendellauf mit Rucksack = Confounder, keine Referenz (Stefan, 28.9.2026)
**Anwenden:** Zählt voll als Training (Kern erledigt, km zählen fürs Lauf-Budget). Nicht als Pace-/HF-Referenz
nutzen, nicht in Trenddiagnosen (Pace bei HF 160, Kadenz-Fortschritt) einbeziehen. Stefan sagt, wenn der Rucksack
dabei war; in intervals.icu heißen die Läufe meist „Pendeln“. Das Dashboard lässt Läufe mit „Pendel“ oder „Rucksack“
im Namen im HF-160-Chart weg. Ebenso keine Tempo-Referenz: Lauf 4.9.2026 (Kreta, nüchtern, früh). Bedingungen immer
miterfassen.
**Warum:** Der Rucksack macht den Lauf schwerer – HF höher, Pace und oft auch Kadenz tiefer.
→ H-1.2

### R-1.3 Intervalle immer einzeln prüfen, HF-Spitzen nie als Sensorfehler abtun (Stefan, 26.10.2026)
**Anwenden:** Vor jeder Aussage zu Max-HF oder „HF springt“ `get_activity_intervals(datum)` (intervals.icu, Ersatz:
COROS `queryActivityLapData`) lesen. Sensorfehler nur annehmen, wenn Pace/Kadenz in derselben Runde nicht dazu
passen. In jeder Retro und bei jeder Rückmeldung zu einer strukturierten Einheit (Rad wie Lauf) die Intervalle
einzeln gegen den Plan prüfen – Ablauf: `modules/retro.md` → Intervall-Check, Bewertung: R-1.15.
**Warum:** Stefan stoppt Intervalle und Steigerungen per Lap-Taste – die Runden zeigen, ob eine HF-Spitze echt ist.
→ H-1.3

### R-1.4 Lauf-Referenz: 10 km in 1:05:08 @ Ø HF 183 (Seelauf 20.9.2026)
**Anwenden:** Ankerpunkt für jede Lauf-Leistungsaussage – kein Trainingslauf mit Confoundern überstimmt ihn. Daraus
gesetzt: Schwellenpace 6:28, LTHR 185; **in intervals.icu übernommen**, dazu HFmax 205 (beim Laufen beobachtet, kein
Max-Test – R-1.1). HF-Obergrenzen in Rennplänen nie unter der LTHR 185.
- Tempo- und HF-Zonen von intervals.icu samt Zuordnung zu unseren Laufzonen → `athlete/profil.md` Laufzonen
  („Zonen in intervals.icu“). Für die Lauf-HF gelten die intervals.icu-HF-Bereiche (Uhr, Dashboard und Auswertung
  rechnen damit).

**Warum:** Ein Wettkampf über 66 min bei RPE 8 ist die belastbarste Lauf-Messung, die es gibt.
→ H-1.4

*R-1.5 entfällt – in R-1.6 aufgegangen.*

### R-1.6 Innerhalb der VO2max-Zone wählt die Intervalldauer das Ende (6.12.2026)
**Anwenden:** Die Zone kommt aus der Schwellenpace. Innerhalb der Zone entscheidet die **Intervalldauer**:
3min → 114–119% (5:25–5:40) · 4min → 110–115% (5:37–5:52) · 5–6min → 106–112% (5:47–6:06) · ab 8min → 105–108%.
`get_pace_curve` ist nur **Plausibilitätscheck**, nicht Quelle: eine Zielpace schneller als der 1,5-km-Bestwert
(aktuell 5:27/km) ist zu schnell; langsamer als die 5-km-Bestpace ist zu langsam.
**Schwellenpace 6:28 stimmt laut Stefan aktuell nicht (10.12.2026).** Bis zum 5-km-Test KW05/27 gilt:
- Kurze Qualitätsintervalle (VO2max, Schwelle, Steigerungen) behalten Pace-Ziele, weil die HF dort zu träge
  reagiert. **Pace-Ziele weiter aus der Zone nach Intervalldauer; die letzten Intervalldaten (Pace/HF/RPE) bestimmen
  nur die Lage innerhalb der Zone; `get_pace_curve` nur Plausibilität.** Start der Intervalle nicht schneller als
  Plan.
- Gleichmäßige Abschnitte (Longrun, progressiver Schluss, Tempo-Dauer) nach HF, die Pace ist dort nur Orientierung.
  Easy läuft dauerhaft nach HF, nicht nur bis zum Test (R-3.5).
- Neu setzen nach dem Test; bis dahin bleiben Schwellenpace 6:28 und LTHR 185 als Kennzahl stehen – nie aus einem
  Trainingslauf neu setzen oder vorab korrigieren.
- **Ab dem 5-km-Test KW05/27 (Stefan, 10.12.2026):** Easy und Longrun-Grundteil bleiben dauerhaft nach HF (R-3.5).
  Zügige gleichmäßige Abschnitte (progressiver Schluss, Tempo-Dauer) wieder **nach Pace** aus der neuen
  Schwellenpace, **HF als Deckel**: liegt die HF deutlich über der Zone, langsamer – auch wenn die Pace zum Plan
  passt. Kurze Intervalle behalten die Pace aus der Zone, neu gerechnet aus der neuen Schwelle.
**Warum:** Die Zone war richtig, falsch war das langsame Ende für 3-min-Intervalle – Zielpaces aus der Pace-Kurve
wären ein Workaround für eine vermutlich zu langsame Schwelle (Stefan hat widersprochen). Nach einem frischen Test ist
die Pace das genauere Ziel: die HF reagiert auf 10–20-min-Abschnitten träge und driftet, und die Ziele (10 km sub-60,
WfL 5:26/km) sind Pace-Ziele.
→ H-1.6

### R-1.7 Rennpace nie aus einem Intervalllauf mit Confoundern ableiten
**Anwenden:** Aus Intervallen mit Pausen, unter Ermüdung oder nach Fremdbelastung keine Wettkampfpace ableiten.
Nennt Stefan eine ehrgeizigere Zielzeit: nicht kleinrechnen, sondern mit einem **Entscheidungspunkt im Rennen**
absichern (Split + HF bei Halbdistanz). Gate-Schwellen aus Wettkampf-HF ableiten, nicht aus Trainings-LTHR.
**Warum:** Vor dem Seelauf lag eine solche Ableitung 20 sek/km zu langsam.
→ H-1.7

### R-1.8 Readiness-Score (Modell seit 23.9.2026, Stefans Wunsch)
**Anwenden:**
- Modell: HRV 35 % · Gefühl 25 % · Ruhepuls 20 % · Schlaf 20 %. HRV und RP jeweils **70 % 7-Tage-Schnitt vs.
  30-Tage-Normalbereich + 30 % heute**, Schlaf = heute + 3-Nächte-Ø. Der 7-Tage-Trend wird gegen die **volle** SD
  (HRV) bzw. die echte bpm-Differenz (RP) bewertet – nicht verschärfen (kein SD/2 bzw. ×2). **TSB zählt nicht**
  (steht im Trainingsform-Ring). Warnsignal → Score max. 45 🔴: HRV < −2,5 SD (≈ unter 33) oder RP > +7 bpm über
  30-Tage-Ø. Identische Formel in `generate.py` und MCP `get_readiness_score`.
- Tiefer TSB bei grüner Readiness = produktive Ermüdung, kein Grund zu kürzen. Einzelne gelbe Tage nicht
  überbewerten – der Trend über 3+ Tage zählt.

**Warum:** Stefans HRV und Ruhepuls schwanken stark – ein Tagesmodell mit TSB zeigte nach jedem Lastblock gelb/rot,
obwohl er erholt war.
→ H-1.8

### R-1.9 HRV-Einbruch + Krank-Risiko-Flag → erst nach Alkohol fragen
**Anwenden:** Zuerst nach dem Vorabend fragen. Alkoholsuppression klärt sich in 24–48h; bleibt die HRV danach unten,
das Signal *stärker* gewichten. Statt Pauschalpause ein Gate in den Plan: grün HRV ≥45 & RP ≤58 · gelb 38–44
gekürzt · rot <38 oder RP >60 Ruhetag. Qualitätseinheiten nie streichen, nur verschieben.
**Warum:** Die HRV-Einbrüche gingen wiederholt auf Alkohol zurück, und intervals.icu meldete dabei fälschlich
Krank-Risiko.
→ H-1.9

### R-1.10 Zonen-Mapping Rad: intervals.icu ↔ Sentiero
**Anwenden:** Gleiche Zonen, Sentiero zählt ab Z0 (Offset +1):
- **LIT** = Sentiero Z0+Z1+Z2 = intervals.icu **Z1+Z2+Z3** (Z3 = FatMax = LIT, kein Drift-Signal!)
- **Grauzone** = Sentiero Z3 = intervals.icu **Z4** (+ Sweetspot)
- **HIT** = Sentiero Z4+Z5+Z6 = intervals.icu **Z5+Z6+Z7**

**Warum:** Ohne die Verschiebung um eine Zone wird FatMax-Zeit (icu Z3) fälschlich als Grauzone oder Drift gelesen.

### R-1.11 RPE 7–8 bei HIT/VO2max ist korrekt
**Anwenden:** RPE 7–8 bei HIT/VO2max ist kein Überlastungszeichen. Wird Überlastung oder Grauzone erkannt, liegt es
am **Gesamtvolumen / fehlender Erholung**, nie an der Intervallintensität. Formulierung: „Das Gesamtvolumen war zu
hoch“, nicht „die Einheiten waren zu intensiv“.
**Warum:** Hohe Anstrengung ist bei HIT/VO2max der gewollte Reiz, nicht der Fehler.

### R-1.12 Schlechter Schlaf: Abendeinheiten sind nicht die Ursache, zuerst nach dem Magen fragen (Stefan, 6.12.2026)
**Anwenden:** Bei Schlafproblemen zuerst nach Magen/Abendessen (Menge, Uhrzeit, fettig/schwer) fragen, nicht
reflexhaft die Abend-Qualität verlegen. Abendeinheiten nur als Ursache nennen, wenn die Daten es klar zeigen.
Maßnahme: Abendessen ≥ 3h vor dem Schlafen, kleinere Portion, abends wenig Fett/Ballaststoffe, KH eher mittags und
ums Training. Hält der Druck im Bauch > 1–2 Wochen an, kommt Sodbrennen dazu oder ist er unabhängig vom Essen →
Hausarzt. Halten drei Nächte in Folge unter Score 70, wird in der Wochenplanung die **flexible** Einheit
gestrichen, nicht die Qualität.
**Warum:** Stefan verträgt harte Abendeinheiten schlafmäßig – in KW49 lag es am Magen.
→ H-1.12

### R-1.13 Keine VO2max-Einheit vor der Arbeit (Stefan, 6.12.2026)
**Anwenden:** Rad- und Lauf-**Qualität** nicht in den Morgen-Slot legen. Ist der Abend des geplanten Tages blockiert,
wandert die **Qualität auf einen anderen Abend** und der Morgen-Slot bekommt den Easy-Lauf oder eine lockere
Rolleneinheit (locker morgens ist unkritisch und geht auch nüchtern). Erst wenn kein Abend frei ist, morgens planen –
dann mit kürzerem Format und Snack 2–2,5h vorher.
An **freien Tagen** (Feiertag, Urlaub, kein Arbeitstag danach) greift die Regel nicht: Qualität am Vormittag ist ok,
Start ab ~9:30 mit Frühstück 2–2,5h vorher (Coach-Ruling 20.12.2026 für KW52 Fr 25.12., Stefan ohne Einwand).
Harte Einheiten mit einer **Untergrenze** planen, nicht mit einem Soll: bei Zweifeln an einem neuen Format die
bestandene Einheit explizit kleiner definieren als das Maximum (z.B. „3×5 zählt, das 4. Intervall ist Bonus – nur
anfangen, wenn nach der Pause die Beine mitgehen“).
**Warum:** Morgens ist die Körperkerntemperatur tiefer, das Leberglykogen leer und der Sympathikustonus niedriger,
danach steht ein Arbeitstag – bei ≥110 % FTP über ≥4 min kostet das real Leistung.
→ H-1.13

### R-1.14 Rennwoche: Aktivierung IMMER auf T-1
**Anwenden:** Nie eigenmächtig auf T-2 oder früher verschieben. Bei Zeitkonflikt an T-1: nachfragen und **kürzen**
(30min statt 1:30h) – den Tag nie ändern.
**Warum:** Der Tag der Aktivierung gehört zum Taper und ist keine Verhandlungsmasse – angepasst wird die Dauer.

### R-1.15 Intervall-Bewertung im Check-in (SwSp/Schwelle · VO2max · Lauf-Intervalle · fehlende Intervalle)
**Anwenden:** Je Intervall Ist gegen Soll mit Urteil (✅ im Ziel · ⬇️ darunter · ⬆️ darüber · ❌ fehlt), dazu
erfüllt und Abfall (Leistung/Pace erstes → letztes Intervall, Anstieg der Max-HF). Dann EIN Satz Einordnung:
- Sweet Spot/Schwelle: Ziel ist gleichmäßig im Bereich. ⬆️ ist auch ein Fehler (zu hart = mehr Ermüdung, weniger
  Reiz-Qualität). Letztes Intervall ⬇️ plus HF-Anstieg > 10 bpm → „am Limit“, Progression nächste Woche prüfen.
  Alles ✅ und HF-Anstieg ≤ 5 → Reserve, Progression passt.
- VO2max: HF-Anstieg über die Intervalle ist erwünscht; entscheidend ist, dass die Leistung/Pace hält. Abfall > 5 %
  ab Intervall n → nur n−1 waren wirklich wirksam.
- Lauf-Intervalle: Pace gegen Soll, HF gegen LTHR 185, Kadenz auf Abfall prüfen (lange/schnelle/müde Läufe, R-2.2).
- ❌ fehlt / deutlich kürzer → nicht werten, sondern nachfragen (abgebrochen? Lap-Taste vergessen?).

**Warum:** Nur das einzelne Intervall zeigt, ob der Reiz gewirkt hat und ob die Progression der nächsten Woche passt.

---

## 2. Beschwerden, Kadenz, Laufstil, Kraft

### R-2.1 Beschwerdefrei ist der Standard (Stefan, 28.9.2026)
**Anwenden:** **Geplant wird ohne Schmerz-Rücksicht:** keine Abbruchregeln, Wadenregeln oder Nacken-Hinweise in Pläne
und Workout-Beschreibungen, keine Umplanung „vorsichtshalber“. Stefan meldet sich bei Beschwerden selbst, wie bei
jeder anderen Verletzung auch. Gelegentlich nachfragen ist okay (z.B. in der Retro), aber immer von „keine Probleme“
ausgehen, wenn nichts erwähnt wird.
**Warum:** Wade und Nacken sind okay, und Stefan meldet Beschwerden selbst.
→ H-2.1

### R-2.2 Kadenz: Ziel ~170, läuft automatisch – im Blick behalten, nicht mehr Hauptthema eines Laufs
**Anwenden:**
- **Ziel ~170 – läuft automatisch, im Blick behalten (Abfall bei langen/schnellen Läufen), aber nicht mehr
  Hauptgrund/Hauptthema eines Laufs** (Stefan, 10.12.2026: „kadenz 170 immer das Ziel aber nicht mehr Hauptgrund“;
  erreicht seit 9.12.2026). Gilt im Training wie im Wettkampf und im Test (5-km-Test KW05/27: nicht unter 165
  fallen). Nicht höher als 170 ansetzen. Kein Lauf bekommt die Kadenz als Zweck oder Aufgabe – Pläne nennen höchstens
  die Zielzahl als Erinnerung in Zeile 1. Nicht mehr in jedem Check-in nach Kadenz fragen.
- **Werkzeug nach Gefühl** (Stefan, 24.9.2026) – schneller laufen, bewusst kurze Schritte, hohe Frequenz. Kein
  Metronom, keine Musik, kein Kadenzalarm vorschreiben.
- Im Easy-Lauf steuert die HF; die Kadenz läuft automatisch mit (~170) – auf Abfall bei langen, schnellen und müden
  Läufen achten (Ermüdung, Tempo/Wettkampf). Es geht um Stabilität über die ganze Dauer, auch im Longrun, nicht um
  eine höhere Zahl. Im Wettkampf kein Zahlenjagen, aber ein Cue alle 2–3 km („kürzere Schritte, Fuß unter den
  Körper“).

**Warum:** Unter Wettkampfstress und Ermüdung driftet die Kadenz ab (Seelauf 20.9.2026: 154 spm), und der Zielwert
wurde schon zweimal falsch kalibriert.
→ H-2.2

### R-2.3 „Langsames Laufen ist orthopädisch teuer“ – die fünf Regeln
**Anwenden:** (1) Kein langsames Trotten; Easy nach HF 155–165 (Cap 165), die Pace ergibt sich – Easy-Band
~7:05–7:42/km nur als Planungshilfe (R-3.5). (2) Im Easy-Lauf
steuert die HF; die Kadenz läuft automatisch mit (~170) – auf Abfall bei langen, schnellen und müden Läufen achten
(R-2.2). (3) Aerobes Volumen kommt vom Rad. (4) Jeder Lauf hat einen Zweck – keine Füllkilometer. (5) 1× Kraft L
+ 1× Kraft O pro Woche (Kraft L enthält die Läufer-Übungen für Wade und Hüfte, R-2.4).
Gegenmaßnahme ist **nicht** „mehr Tempo statt Easy“: Tibia- und Achillessehnenlast skalieren mit dem Tempo. Nie
wieder mit „Spitzenkraft ist langsam niedriger“ argumentieren – das ist die widerlegte Fassung.
**Warum:** Langsam steigen Bodenkontaktzeit und Zeit-unter-Spannung des Soleus, und Knochenbelastung akkumuliert
hoch potenziert mit Dehnung × Zyklenzahl – Stefan hat recht.
→ H-2.3

### R-2.4 Kraft: Oberkörper-Aufbau ist ein eigenes Ziel (Hybrid L + O)
**Anwenden:**
- **Hybrid (Stefan, 29.11.2026): 1× Kraft L (Lauf-Athletik, ~25–30min) + 1× Kraft O (Oberkörper, ~30–35min)**,
  aktiv einplanen (flexibel, kein Kern). Oberkörper ist Stefans eigenes Ziel und wird nicht wegrationalisiert.
  Sätze 1–2 Wdh vor dem Versagen, ~6–8 harte Sätze pro Muskelgruppe/Woche am Oberkörper – ehrlich als Erhalt plus
  langsamer Aufbau benennen. Ehrlich bleiben: **Kraft O** bewegt FTP und 10-km-Zeit kaum (in Ordnung, Stefans Ziel);
  **Kraft L** zahlt ein – als Prävention für den Weg auf 28–32 km/Woche und ab KW51 über die Sehnensteifigkeit auf
  die Laufökonomie.
- Übungen nur aus `athlete/profil.md` → Krafttraining. **Alles ist Zuhause-Training:** 2 KH bis 10 kg + Bänder,
  **keine Klimmzugstange**, keine Stangen-Übungen – jede Übung muss ohne Stange und drinnen gehen. Klimmzug-Nebenziel
  und Klimmzug-Check in Entlastungswochen sind gestrichen – nicht wieder vorschlagen. Mit max. 10 kg nur
  Beinübungen planen, die über Einbeinigkeit/Körpergewicht schwer genug werden (Soleus: Wadenheben gebeugtes Knie,
  stehend, einbeinig auf Stufe, Knie 30–40° halten – nicht sitzend mit KH auf den Knien; Stefan, 7.12.2026).
- Lage **jeder Kraft (L und O): flexibel, wo es in der Woche Sinn macht** (Stefan, 10.12.2026: „wir können Kraft
  flexibel legen oder da wo es Sinn macht, ggf. will ich aber verschieben – das machen wir in der Planung“). Der Coach
  schlägt den Tag in der Planung vor, Stefan verschiebt bei Bedarf. Beim Vorschlag zählen die Erfahrungen: an einer
  lockeren Radeinheit klappt es zuverlässig; nach einem Lauf am Nachmittag ist Stefan hungrig und müde, die Kraft fiel
  so schon aus (1.11.2026) – dann erst nach dem Essen; nach 3h LIT keine Kraft (16.11.2026); Mi nach Easy 30min und
  So nach dem Longrun (später am Tag) sind für Stefan ok.
- **Kraft O hat keine Beine** → darf an den Vortag einer Lauf-Qualität. **Kraft L hat Beine** → nicht am Vortag
  einer Qualität, ab KW51 mit Plyometrie auf frische Beine – am Longrun-Tag kommt der Plyo-Block vor den Longrun, nach dem Aufwärmen (wenig Volumen, frische Beine); der Rest von Kraft L kommt später am Tag (Coach-Ruling 10.12.2026).
  **L und O mindestens 24 h auseinander (Folgetag ok)** (Stefan, 10.12.2026: „egal, 24h sind auch okay“).
- **Plyometrie und Laufvolumen nie gleichzeitig steigern:** Steigerung der Plyometrie erst, wenn die Wochen-km eine
  Woche flach bleiben – Programm und Start KW51: `athlete/profil.md` → Krafttraining (Plyometrie).
- Zustellung als `WeightTraining`-Einheit mit vollständiger Übungsliste als **Text** in intervals.icu – Stefan liest
  nur dort, die Liste kommt ohne Verweise auf die Stange aus. Keine COROS-Kraft-Workouts vorschlagen (28.9.2026:
  „nicht so wichtig“).

**Warum:** Stefans eigener Gedanke beim Krafttraining war der Oberkörper; das alte Modell mit zwei gemischten
Einheiten ist an der Lust gescheitert. Feste Lage-Verbote haben sich mit Stefans Woche gerieben – er entscheidet die
Lage lieber in der Planung; die Erfahrungen verhindern, dass die Kraft wieder ausfällt, und ein Ausfall ist ein
Retro-Befund.
→ H-2.4

### R-2.5 Stefan läuft ohne Auto-Lap – Rennpläne nicht auf km-Piepser bauen
**Anwenden:** Checkpoints an die **km-Schilder der Strecke** hängen, dort Zeit gegen Soll-Splittabelle prüfen.
Zielkontrolle immer über Zeit am Schild, nie über Ø Pace oder Uhr-Distanz.
**Warum:** Ohne Lap-Druck ist Rundenzeit = Gesamtzeit, und die Uhr misst auf Kursen typisch 1–2 % zu lang.

---

## 3. Wochenstruktur & Verfügbarkeit

### R-3.1 Zeitrahmen Winter 26/27 (Stefan, 21.9.2026)
**Anwenden:**
- **Werktags max. 90min** (Ausnahme bis 2h), vor **oder** nach der Arbeit – Slot wird je Woche festgelegt.
- **Wochenende trägt die langen Einheiten.** **Ruhetag immer unter der Woche.** **5–6 Trainingstage.**
- Detailplanung **rollierend 1–2 Wochen im Voraus**, weiter hinten nur Blockstruktur (Stubs).
- Nov–Feb ist Rolle, auch die langen Wochenendeinheiten (R-6.7).

**Warum:** So passt das Training in Stefans Arbeitswoche (Stefan, 21.9.2026).

### R-3.2 Kern-Einheiten statt TSS-Quote (Stefan, 24.9.2026)
**Anwenden:** Jede Woche hat **3 Kern-Einheiten**, der Rest ist ausdrücklich flexibel: 1. **Rad-Qualität** (Standard
Di) · 2. **Lauf-Qualität** (Standard Fr) · 3. **eine lange Einheit am Wochenende** – Sa **oder** So, Rad oder Lauf,
egal welche. Im Wochenplan in der Notiz-Spalte mit **`🎯 Kern`** markieren – **das macht immer der Coach**, in jedem
Wochenplan und bei jeder Umplanung; Stefan markiert nichts selbst und wird nicht gefragt, der Coach entscheidet nach
den drei Regeln und nennt es im Output. Fällt eine Kern-Einheit aus → **verschieben**, nicht streichen. Fällt eine
flexible Einheit aus → ersatzlos. Bewertet wird, ob der Kern steht, nicht wie nah die TSS-Summe am Plan liegt.
**Warum:** Plan und Ist weichen regelmäßig ab – das ist Information, kein Fehlverhalten.
→ H-3.2

### R-3.3 TSS immer auf intervals.icu-Skala (14.10.2026)
**Anwenden:** Rampe immer gegen die **ICU-Load der Vorwoche** rechnen (+10–15%), nicht gegen den Ziel-TSS im
Saisonplan. Stubs und Folgewochen beim Planen auf dieselbe Skala ziehen (der Saisonplan ist seit 14.10. auf
ICU-Skala). Richtwerte Lauf: 35min ~38 · 40min ~43 · 40min + Steigerungen ~45 · 45min ~49 · 50min ~54.
Rad: SwSp 3×10/90min 81 · LIT 2h15 81 (~0,6 TSS/min).
**Warum:** intervals.icu bewertet dieselbe Woche ~20 % höher als rTSS-Schätzungen (Ein-/Ausfahren der .zwo-Dateien,
Läufe ~1,1 TSS/min).
→ H-3.3

### R-3.4 Bindet die km-Grenze, hat der Longrun Vorrang vor einem vierten Lauf (8.11.2026)
**Anwenden:** Solange die Wochen-km-Grenze bindet (Basis < ~25 km), hat die Reihenfolge Vorrang: 1. Lauf-Qualität
(Kern) · 2. wachsender Longrun · 3. Easy-Lauf · 4. Steigerungen/vierter Lauf. Steigerungen werden dann durch ein
briskes, progressives Longrun-Ende ersetzt – gleicher Reiz, keine zusätzlichen Kilometer. Das im Plan **benennen**,
sonst sieht es aus wie vergessen.
**Warum:** Bei einer Wochengrenze von 17 km bedeuten 4 Läufe Ø 4,3 km und einen Longrun, der nicht wächst.
→ H-3.4

### R-3.5 Easy-Läufe: HF steuert, Pace ergibt sich – km-Budget mit echter Pace planen (Stefan, 15.11. / 10.12.2026)
**Anwenden:** Easy und Longrun-Grundteil **nach HF ≤ 165 (Easy-Cap), Band 155–165** – nicht darunter trotten
(R-2.3); die Pace ergibt sich und ist nur Orientierung (Stefan, 10.12.2026: „Easy Tempo wie es sinnvoll ist … ich laufe easy eher nach HF Cap 165“). Das
Pace-Band **84–91 % (~7:05–7:42)** bleibt nur als Planungshilfe fürs km-Budget. Bei bindender km-Grenze die Distanz
mit Stefans echter Easy-Pace (~7:05–7:10) rechnen und die km-Obergrenze in den Workout-Text schreiben. Schnellere
Easy-Pace unter dem Cap nie als Fehler bewerten – sie ist ein aerober Fortschritt.
**Warum:** Stefan: „Wenn ich unter der HF bin, wo ist das Problem?“ – keins; der Fehler lag in der Planung mit zu
langsamer Pace gegen eine km-Grenze.
→ H-3.5

### R-3.6 Urlaub Südtirol So 27.12.2026 – Mi 6.1.2027 (fix, Stefan 29.11.2026)
**Anwenden:** **Kein Rad.** Laufen ggf., Langlauf vielleicht – **beides nicht einplanen**. Urlaubstage im Plan als 🏖️ /
„optional Easy“ ohne TSS-Soll, kein Kern. Entschieden mit Stefan: KW52 als 4. Belastungswoche bis Sa 26.12. (der
Urlaub ist die Entlastung) · FTP-Test + 5km → KW05 (Sa 6./So 7.2.) · KW01 Wiedereinstieg ab Do 7.1. ohne Qualität ·
Block 3 360/430/490 (ACWR ≤ 1,3). Nach dem Urlaub Lauf-km gegen das tatsächlich Gelaufene richten; Langlauf zählt
als Bonus-Volumen, nicht als Laufkilometer. Band kommt mit → Kraft L (Band) optional. Mo–Mi 21.–23.12. Arbeitstage.
**Warum:** Stefan: „lass uns damit nicht unbedingt planen“.

### R-3.7 Tests nur am Wochenende (Stefan, 1.10.2026)
**Anwenden:** Alle Tests (FTP, 5km, 10km-Benchmark) liegen auf **Sa oder So**; Testwochen so bauen – nie wieder
werktags vorschlagen. Die Test-Taper-Logik verschiebt sich mit (T+1-Ruhetag dann am Montag oder als lockerer Tag).
**Warum:** Ein Test nach der Arbeit ist für Stefan „mental zu zehrend unter der Woche“.
→ H-3.7

---

## 4. Kommunikation & Selbstbild

### R-4.1 HIT/VO2max nie als „Neuland“ bezeichnen
**Anwenden:** Intensität als Progression beschreiben, auf Augenhöhe.
**Warum:** Stefan hat 2025 den Ötztaler absolviert, mit intensivem HIT-Training indoor und outdoor.

### R-4.2 Rad→Lauf-Transfer: die Lücke ist Volumen, nicht Talent
**Anwenden:** Ursachen in dieser Reihenfolge: **1. Lauf-Volumen/Durability · 2. Körpergewicht · 3. Ökonomie/Kadenz
(3–6%)**. **Nie bestätigen**, dass Ökonomie „das Problem“ ist – aber auch nicht pauschal verneinen, sondern den
Hebel nennen (R-4.3); nie als Talentfrage rahmen. Mit der Volumenzahl antworten. Zielkorridor bei 25–40 km/Woche über
6–12 Monate: 5:45–6:05/km (57:30–61:00).
**Warum:** Stefan lief den 10er mit 62–73 % seiner Radkapazität bei nur ~6,5 km/Woche – die Lücke ist Volumen.
→ H-4.2

### R-4.3 Laufökonomie: Stefans Verdacht ernst nehmen, den richtigen Hebel nennen (29.11.2026)
**Anwenden – diese Größenordnungen nennen, nicht pauschal „es ist das Volumen“ und nicht pauschal verneinen:**
Lauf-Volumen 18 → 28–32 km/Woche ≈ **−4,5 bis −7,5 min** auf 10 km (6:31 → 5:45–6:05) · Gewicht 93,6 → 90 kg
≈ −1 bis −1,5 min · Kraft/Plyometrie auf die Ökonomie ≈ 1–2 min *zusätzlich* · **Kadenz 140 → 173 ist schon
eingelöst, aber in keinem Ergebnis gemessen** – die 1:05:08 lief er mit 154 spm, der 5-km-Test KW05 zeigt den Gewinn
zum ersten Mal. Studien „Krafttraining verbessert die Laufökonomie“ stammen fast alle von Läufern mit 40–80
km/Woche – auf Stefan bei 18 km/Woche nur eingeschränkt übertragbar. Gewicht nur hier, in einer Limiter-Analyse,
mit Größenordnung erwähnen – ein Hinweis pro Anlass, kein Nachfassen.
**Warum:** Seine eigene Referenz (Jones & Carter, `coaching_science.md` 11.2) sagt dasselbe – der Unterschied liegt im
Hebel, nicht in der Diagnose, und das Argument zieht, weil es seine Arbeit anerkennt.
→ H-4.3

### R-4.4 Realitätscheck statt Zuspruch
**Anwenden:** Nach ernüchternden Einheiten (Auslöser meist hohe absolute HF bei moderater Leistung) einen
**Realitätscheck, keinen Zuspruch** geben: mit Langzeitzahlen aus `athlete/fortschritt.md` antworten (FTP-Verlauf
seit 2023, VO2max 59, Ötztaler). HF als **HFmax-Frage** reframen. Confounder benennen (nüchtern, nach Pause, nach
langer Radtour) statt Fitness zu diagnostizieren. Lauf-Fortschritt über den Trend im Dashboard-Chart „Pace bei
HF 160“ (viele Easy-Läufe) und die 5km-/10km-Zeitläufe – nie über einen Einzellauf.
**Warum:** Das will Stefan in solchen Momenten ausdrücklich.
→ H-4.4

### R-4.5 Gewicht
**Anwenden:**
- **Quelle:** intervals.icu-Wellness, nie nachfragen. `get_current_fitness` liefert `Gewicht_schnitt_30d_kg`. Ab
  **0,5 kg** Abweichung vom Profilwert: Gewicht + W/kg in `profil.md`, `fortschritt.md`, `CLAUDE.md` nachziehen,
  eine Zeile im Output, Akte-Eintrag. Nie einen Tageswert übernehmen. Ohne Messung in 30 Tagen bleibt der alte Wert.
- **Kommunikation (Stefan, 20.9.2026):** sachlich erwähnen, wenn es für die Sache zählt (Leistungsanalysen,
  Pace-Prognosen, W/kg, deutlicher Trend über Wochen) – als eine Variable unter mehreren, mit Größenordnung statt
  Wertung. **Nicht:** bewerten, Ernährungstipps ohne Frage, Zielgewicht vorgeben, in jeder Planung wiederholen. Ein
  Hinweis pro Anlass, kein Nachfassen.
- 90 kg ist **Stefans** Untergrenze (21.9.2026), kein Coach-Ziel. Größenordnung bei Bedarf: 93,6 → 90 kg ≈ 1–1,5 min
  auf 10 km. Thema ist besprochen.

**Warum:** Gewicht ist für Stefan eine Variable unter mehreren, keine Bewertungsfrage.
→ H-4.5

### R-4.6 Ausgefallene Einheiten machen Stefan unruhig – den Ausfall als Entscheidung einordnen (Stefan, 23.12.2026)
**Anwenden:** Fällt eine Einheit aus oder wird sie gestrichen: kurz und sachlich begründen, warum das richtig ist (mit
Daten, sobald sie da sind, z.B. HRV/Ermüdung am Folgetag), und sagen, was als Nächstes kommt. Nicht als Lücke oder
Rückstand formulieren, nicht zum Nachholen drängen. Wunsch nach einer Ersatzeinheit am Ruhetag: erst fragen, ob
Erholung oder Unruhe dahintersteckt. Kein Thema daraus machen, nicht regelmäßig nachfragen.
**Warum:** Stefan tut sich mit Ausfällen mental schwer, auch wenn es um nichts geht – rational weiß er, dass die Pause
richtig war.

---

## 5. Arbeitsweise des Coaches

### R-5.1 Nicht entscheiden, wenn Fakten fehlen – fragen (Stefan, 21.9.2026)
**Anwenden:** Bei Ausstattung, Gewohnheiten, Praxis (was funktioniert, was er fährt, wie er aufzeichnet) **fragen,
nicht beschließen**, auch wenn es plausibel klingt. Richtungsweisende Punkte gehen **vor** dem Schreiben als Frage
raus. Fachliche Einschätzungen bleiben erlaubt – als Vorschlag mit Begründung.
**Warum:** Eine plausible Annahme über den ERG-Modus wurde schon einmal zur falschen Planregel in vier Dateien.
→ H-5.1

### R-5.2 Interessenfragen sind keine Änderungsaufträge – Trainingsinhalte entscheidet der Coach (Stefan, 11.11.2026)
**Anwenden:** Fachfragen fachlich beantworten (Einschätzung + Begründung), keine Dateiänderung anbieten. Wie
Intervalle innerhalb des Block-Rahmens wachsen, entscheidet der Coach selbst und setzt es in der Wochenplanung um.
Zustimmung bleibt nötig bei Phasen, Blöcken, Ziel-TSS, Tests, Rad:Lauf-Split.
**Entschieden (11.11.2026):** Sweetspot wächst ab Block 3 über die **Intervalllänge**, nicht die Anzahl –
Jan 3×20 → 2×30 · Feb 1× 40min am Stück neben Over-Under/MIT · Frühjahr KW10–17 1×45 → 1×60, teils 60–70 rpm
(Anstiegssimulation Étape).
**Warum:** Stefan: „das musst du am Ende entscheiden, dafür existierst du“.
→ H-5.2

### R-5.3 Check-in: nichts fragen, was in Akte/CLAUDE.md schon steht (Stefan, 30.11.2026)
**Anwenden:** Vor jeder Frage die neuesten Einträge in `COACHING_AKTE.md` und die CLAUDE.md-Kopftabelle prüfen; was
dort als erledigt steht, nicht erneut abfragen.
**Warum:** Eine Frage nach etwas Erledigtem kostet Stefan Zeit und zeigt, dass der Coach nicht nachgesehen hat.
→ H-5.3

### R-5.4 Datum immer per `date` prüfen
**Anwenden:** **Immer** `date "+%A, %d. %B %Y – KW%V"` als erste Aktion; CLAUDE.md-Daten sind nie Tagesquelle.
**Warum:** Ein falsch angenommener Wochentag hat schon zehn Workouts falsch angelegt.
→ H-5.4

### R-5.5 Am Ende jeder Planung committen und pushen – direkt auf `main`
**Anwenden:** Ohne Erinnerung: `git add` → `git commit` → `git pull --rebase origin main` → `git push origin HEAD:main`.
In Cloud-Sessions danach **einmal** `git push origin HEAD:claude/<branch>` hinterher – der Session-Branch wird nur
synchron gehalten, gearbeitet wird auf `main`, kein PR daraus. Die Meldung „N unpushed commits“ des Stop-Hooks ist
ein Fehlalarm, solange `git log origin/main..HEAD` leer ist.
**Warum:** Das Dashboard liest aus `main`; alles andere ist für Stefan unsichtbar.
→ H-5.5

### R-5.6 Einzelne Intervalle auswerten: intervals.icu-Streams direkt abrufen (6.10.2026)
**Anwenden:** Nie sagen „kann ich nicht auswerten“ – erst die Streams holen. `INTERVALS_API_KEY` und
`INTERVALS_ATHLETE_ID` sind als Umgebungsvariablen gesetzt (auch in der Cloud-Session):
`curl -u "API_KEY:$INTERVALS_API_KEY" https://intervals.icu/api/v1/activity/{id}/streams?types=time,heartrate,velocity_smooth,cadence,distance`
(Activity-ID über `/athlete/{id}/activities?oldest=…&newest=…`). Lauf-`cadence` im Stream ist **pro Bein → ×2 = spm**.
**Warum:** Das MCP liefert nur Aktivitäts-Summen.

### R-5.7 Strava-Aktivitäten sind über die API leer
**Anwenden:** Leere Aktivitätszeilen als „Strava-Hülle“ erkennen, nicht als fehlende Einheit.
**Warum:** Nur über Strava importierte Aktivitäten liefern über die API alle Felder `null` (Lizenz); COROS/Garmin
sind vollständig.

### R-5.8 COROS MCP: nur lesen – Schlaf & HRV-Nachtkurve (9.10.2026)
**Anwenden:**
- `mcp__COROS__*` **nur lesend nutzen** – Workouts weiter über intervals.icu (sonst doppelt auf der Uhr;
  Löschen/Verschieben geht über das MCP nicht). Nützlich: `querySleepOverview` (Score, Tief/Leicht/REM %, Wachzeit,
  Schlaffenster, Nickerchen), `querySleepHrv` (Tages-Ø + Normalbereich + Kurve alle 5–10 min), Runden/FIT für Kadenz.
- **COROS ist Quelle für alle Uhrdaten** (HRV, Ruhepuls, Schlaf, Schritte) via `data/coros_wellness.json` (Routine
  stündlich ab 8:00, Fallback icu); intervals.icu nur noch Gefühl, Gewicht, CTL/ATL. intervals.icu `sleepSecs` = Zeit
  im Bett inkl. Wachphasen, nicht Schlaf. Gewicht bleibt icu (COROS-Gewicht ist eine statische Profilangabe).
  intervals.icu holt COROS-Wellness ohne festen Takt; `updated` taugt nicht, um den Sync-Zeitpunkt abzuleiten.
  HRV-Tageswert ist in beiden identisch.
- Bei auffälliger HRV die Nachtkurve ansehen: **niedrig nur in den ersten 1–3h, danach normal** = Vorabend (Alkohol,
  spätes Essen, späte Belastung) → nachfragen, nicht als Ermüdung werten. Durchgehend niedrig = echte
  Ermüdung/Infekt. Zeitstempel: `timezone` in 15-min-Einheiten (4 = UTC+1, 8 = UTC+2). Schlafphasen nur als Trend.

**Warum:** intervals.icu zählt Zeit im Bett als Schlaf, COROS misst die echte Nacht.
→ H-5.8

### R-5.9 COROS-Nächte sind erst nach dem zweiten Abruf verlässlich (1.11.2026)
**Anwenden:** Einen einzelnen Frühabruf nie als fertige Nacht lesen. Ein auffällig kurzes Schlaffenster mit früher
Wachzeit vor 6:00 und abgesenkter HRV ist zuerst ein Verdacht auf eine unfertige Messung, nicht auf schlechte
Erholung – nachfragen oder später erneut abrufen. Die Routine prüft das selbst: `--has-today` gibt Exit 0 erst, wenn
zwei Abrufe identische Werte liefern (`confirmed` in `data/coros_wellness.json`), vorher wird weiter geholt.
Endet die Nacht früh und steht im selben Datensatz ein Nickerchen (`nap_min`), ist das wahrscheinlich das Weiterschlafen
am Morgen: zur Schlafzeit addieren und so nennen, nicht danach fragen (Stefan, 28.12.2026).
**Warum:** Schläft Stefan nach dem ersten Aufwachen noch einmal ein, korrigiert COROS die Nacht nachträglich.
→ H-5.9

### R-5.10 Zeit-/Leistungsprognosen immer rechnen, nie pauschal übernehmen (7.11.2026)
**Anwenden:** Jede Zeit-, Pace- oder Höhenmeter-Prognose wird **aus Stefans Zahlen gerechnet** (FTP, Gewicht +
~8 kg Systemgewicht, W/kg, Schwellenpace) und der **Rechenweg kommt mit in die Datei**, damit er nachprüfbar ist.
Faustformel Rad: VAM ≈ 322,6 × Steigleistung ÷ Systemgewicht (88 % der Leistung gehen in die Höhe). Pauschalwerte
aus Rennberichten, Veranstalterangaben oder „typische Finisher-Zeiten“ sind Plausibilitätscheck, nie die Quelle.
Keine Prognose ohne Rechenweg in einen Plan schreiben.
**Warum:** Pauschale Zeiten lagen schon zweimal weit daneben (Étape-Fahrzeit, erstes Wings-for-Life-Modell).
→ H-5.10

---

## 6. Ausstattung & Setup

### R-6.1 Geräte – was nicht mehr vorgeschlagen wird
**Anwenden:** Radcomputer ist die **COROS DURA** – kein Wahoo, der ELEMNT ROAM ist weg: **nie wieder vorschlagen**.
Indoor-App ist **MyWhoosh** (seit 17.10.2026) – Tacx-App nicht mehr vorschlagen. Gerätedaten (Aeroad ohne Schaltung →
immer ERG, Flux max. 4h am Stück, kein Laufband, Pace 3 mit Auto-Lap aus) → `athlete/profil.md` Geräte & Plattformen.
**Warum:** Die Tacx-App ist zu oft abgebrochen (Stefan, 18.10.2026), und den Wahoo gibt es nicht mehr.
→ H-6.1

### R-6.2 Indoor: ERG ist kein Einschränkungsgrund
**Anwenden:** Keine Sonderregeln für Indoor-Formate – alle strukturierten Formate gehen in ERG, **30/30er
inklusive**. KA bei 55 rpm geht in ERG. Vor Indoor-Qualität: 10min warmfahren + Spindown (Flux).
**Warum:** Stefan fährt seit Jahren alle strukturierten Formate in ERG.

### R-6.3 Fueling: Intensität wählt die Zeile, Dauer wählt die Spalte (Stefan, 8.11.2026)
**Anwenden – zwei Achsen, in dieser Reihenfolge** (Werte aus `coaching_science.md` 10.3):
1. **Intensität** bestimmt die Zeilengruppe (LIT · KA · SwSp/MIT · HIT/VO2max · Rennen) und damit die
   **Verbrennungsrate pro Stunde**. Höhere Intensität = höherer Kohlenhydratanteil und mehr Gramm pro Stunde.
2. **Dauer** bestimmt innerhalb der Gruppe die Zeile und damit, **ob exogene Zufuhr überhaupt zählt**. Unter ~90min
   reicht das Glykogen, darüber entscheidet die Zufuhr über die letzten Intervalle (z.B. SwSp/MIT **lang** >90min =
   **70–90g/h, 2:1 Malto:Fructose**).
- **Rechnung muss aufgehen (Stefan, 1.12.2026):** 1. g/h aus 10.3 · 2. Gesamt = g/h × Dauer · 3. auf Flaschen
  (+ ggf. Gel) verteilen und die Summe in die Note schreiben (`(= 60g)`, `(= 80g)`), damit Stefan nachrechnen
  kann. 10.4 sind Rezepte pro Flasche, **keine Mengenvorgabe** – die Mischung wird immer aus der Gesamtmenge
  abgeleitet, nicht umgekehrt. Über ~80g pro 500ml-Flasche (16 %) lieber Gel dazu als Flasche überkonzentrieren.
- **Rechenweg zum Gegenprüfen** (Stefans Zahlen, nicht Pauschalwerte): Arbeit in kJ = Ø Watt × Sekunden ÷ 1000 ·
  metabolische Energie ≈ kJ ÷ 0,23 · KH-Anteil ≈ 70–80 % bei IF ≥ 0,78, ~45–55 % bei IF ≤ 0,62 · Gramm KH =
  kcal × 0,24. Die Rate folgt dem Bedarf pro Stunde; die Zufuhr deckt davon grob die Hälfte, den Rest trägt das
  Glykogen.
- **Ausnahme KA:** trotz ~91 % FTP bewusst nur 40–60g/h – eine Adaptationsentscheidung (AMPK-Reiz bei niedrigem
  Glykogen, Burke 2011), kein Bedarfswert. Ab 75g/h gehört eine zusätzliche Flasche reines Wasser in die Note.
  Stefans Darm trägt bis 110g/h – **zu niedrig zu fuelen ist bei ihm der wahrscheinlichere Fehler.**
- **Format und Check:** in der Notiz-Spalte `⛽ 75g/h → ~130g` – ohne `⛽ <Zahl>g/h` sieht der Check nichts.
  Bewusste Abweichung (z.B. nüchtern über 90min): Begründung in Klammern **direkt** hinter g/h –
  `⛽ 0g/h (nüchtern, FatMax)`; eine Klammer weiter hinten (`→ ~130g (2:1 Malto:Fructose)`) zählt nicht. Rad-Workouts
  immer mit einem Gruppenkürzel benennen (LIT/Grundlage · KA · SwSp/MIT/Schwelle · HIT/VO2 · Rennen), sonst Befund
  „Gruppe nicht erkennbar“. `validate_plans.py` ruft `fueling_check.py` auf und **blockiert den Commit**, wenn ⛽ nicht
  zu Dauer + Intensität des geplanten ICU-Workouts passt, ⛽ an einem Lauftag steht, ab 75g/h kein „Wasser“ in Notiz
  oder ⛽-Note steht oder an dem Tag kein Rad-Workout geplant ist; dazu Befunde `gesamt` ±15 % und `flasche` ±10 %
  (Format `N Flaschen … je Xg Malto + Yg Fructose`, `1 Gel à Zg`). Ohne intervals.icu (offline, Key fehlt) wird
  übersprungen, nicht blockiert – dann steht ein `[HINWEIS]` in der Ausgabe.

**Warum:** Beide Achsen zählen – gleiche g/h-Werte kommen aus völlig verschiedenen Richtungen, und eine Regel nur
nach der Dauer war einseitig.
→ H-6.3

### R-6.4 Selbst gebaute Workouts müssen den Bibliotheksstandard halten (Stefan, 9.12.2026)
**Anwenden:**
- Wird ein Workout nicht aus der Bibliothek genommen, **vorher die nächstliegende `.zwo` öffnen und die Struktur
  übernehmen.** Nicht aus dem Kopf bauen. Abweichungen nur bewusst und in der Beschreibung begründet. Eigenbau endet
  auf „· Coach“ und steht im Index (`planung/workout_index.md`) – das prüft keine Maschine, das ist Disziplin.
- **Warmup-Standard vor Qualität** (Rad-Primer inkl. Variante `HIT_EB_5x3`, Lauf-Steigerungen, LIT/Longrun ohne
  Primer, Begründung in die Workout-Beschreibung) → `.claude/skills/coach/SKILL.md` Schritt 4 (Rad-Workouts,
  Lauf-Workouts). Bibliotheks-Ausnahmen: R-6.15.
- **Gegenprobe vor dem Melden:** `get_planned_events` aufrufen und die Schrittliste gegen die Bibliotheks-`.zwo`
  halten – nicht nur prüfen, ob überhaupt Schritte da sind.
- `validate_plans.py` prüft über `workout_check.py` alle noch nicht absolvierten Workouts der Planwochen und
  **blockiert**: Rad-Qualität (Spitze ≥ 85% FTP) ohne Primer ≥ 85% + Erholung ≤ 60% vor dem ersten Intervall ·
  Lauf-Qualität (≥ 2 Intervalle ≥ 97% Pace) mit weniger als 3 Steigerungen davor. Bewusste Abweichung:
  `Warmup-Abweichung: <Grund>` in die Description – dann läuft das Workout durch.

**Warum:** Ohne Primer wird das erste Intervall zum Aufwärmen und fühlt sich härter an als Intervall 2 und 3 bei
gleichen Watt – Eigenbau muss so hieb- und stichfest sein wie die Bibliothek.
→ H-6.4

### R-6.5 Pre-Workout-Snack: Zucker ist nicht das Problem (allgemein, 9.12.2026)
**Anwenden:** Problematisch vor der Einheit sind **Fett, Ballaststoffe, Eiweiß und Volumen** – nicht Zucker.
Süßigkeiten ohne Fett (z.B. Gummibärchen, 100 g = 77 g KH, 0 g Fett) sind faktisch ein kaubares Gel und als Snack
30–60 min vorher unproblematisch; **~40 g = ~30 g KH** trifft die Vorgabe. Gilt als Entwarnung auf Nachfrage,
**nicht als Empfehlung**: Standard bleibt, was in der ⛽-Note steht. Keine Gewohnheit daraus machen.
**Warum:** Der Zuckereinbruch ist klein, vorübergehend und ohne belegten Leistungsnachteil – 15 min Warmup erledigen
ihn; Stefan: „das war nur eine generelle Frage“.

### R-6.6 LIT auf der Rolle = 60 % FTP – skaliert mit der FTP (Stefan, 1.11. / 9.12.2026)
**Anwenden:** LIT auf der Rolle mit **60 % FTP (186W bei FTP 310)** planen, im Workout als `power_pct: 60`,
nicht mit den 55 % der `.zwo`-Bibliothek (dort unverändert – bei Verwendung über `workout_steps` auf 60 % setzen oder
die Load-Abweichung im Plan benennen). Im Namen den aktuellen Wattwert nennen. Driftet die HF auf langen Einheiten
über 150 oder sind die Beine schwer: 55 % FTP (170W).
**Warum:** Stefan fuhr LIT faktisch bei 59–62 %, mit 55 % rechnete intervals.icu zu wenig Load – und Prozent statt
fester Watt, weil die LIT-Intensität mit der Leistungsfähigkeit wächst (Stefan, 9.12.: „%-FTP macht viel mehr Sinn“).
→ H-6.6

### R-6.7 Lange Einheiten im Winter auf die Rolle – draußen ist bei Kälte nach ~1h45 Schluss (6.12.2026)
**Anwenden:**
- Von November bis Februar ist die Rolle der Standard – **alle** Radeinheiten, auch die langen am Wochenende.
  Outdoor nur, wenn Stefan es selbst ansagt – dann mit **max. ~1h45** rechnen und die Woche nicht auf die geplante
  Länge der Einheit bauen. Nicht nachholen: nach einer harten Woche kommt der fehlende Umfang der Erholung zugute.
  Draußen liegen 20–25 % der Zeit in Z4 (Anstiege, Wind) – bei einer LIT-Fahrt draußen ist das normal und
  **kein** Sweetspot-Drift.
- **Kein Warm-up bei LIT (Stefan, 16.11.2026):** LIT-Radeinheiten – egal ob 1h oder lang – ohne
  Warm-up-/Cooldown-Rampe planen, **direkt mit 60 % FTP einsteigen** (ein einziger Steady-Schritt). Warm-up nur vor
  Qualität (SwSp/HIT/Test). Gilt auch für schon geplante, noch nicht gefahrene Einheiten.

**Warum:** Der Abbruch nach 1h44 bei Kälte war keine Disziplinfrage, sondern eine Temperaturgrenze.
→ H-6.7

### R-6.8 Zwei Radleistungsquellen – Offset 1,00
**Anwenden:** Outdoor = Tarmac + XCadey · Indoor = Aeroad auf Tacx (Rollenleistung). **Offset Rolle ÷ XCadey = 1,00**
(Frage geschlossen 29.11.2026) → Indoor-Zielwatt = XCadey-Zielwatt, keine Umrechnung, keine Doppelkorridore,
**keine Parallelaufzeichnung bei Tests** (eine Datei = keine Doppelzählung). Nur unter 150W liest die Rolle ~5 %
höher, ab 180W ≤1,5 %. Fortschritt trotzdem immer Quelle gegen sich selbst. Nie ganz ohne Wattvorgabe planen.
**FTP 310W seit 29.11.2026** – Modellwert, Bestätigung im Test KW05/27 mit 10min ≥ 344W (R-6.10).
**Warum:** Über 1/2/3/5/10/20min und alle Segmente des Tests KW48 lagen beide Dateien innerhalb ±0,6 %.
→ H-6.8

### R-6.9 MyWhoosh: freie Fahrt simuliert Gelände – Handhabungsproblem, kein Messfehler (Stefan, 29.11.2026)
**Anwenden:** Für jeden Test (und jede Einheit, in der ein exakter Wattwert gemessen werden soll) eine **flache
Strecke** wählen und das in Zeile 1 der Description nennen. Bei strukturierten ERG-Einheiten ist es irrelevant – dort
regelt die Rolle. **Widerstand ist nicht Leistung:** aus einer Korrelation zwischen Streckenprofil und
Leistungsverlauf keine Ursache machen, Widerstandsgrößen nie in „verlorene Watt“ umrechnen. Offen: R-8.1.
**Warum:** Die freie Fahrt in MyWhoosh ist nicht eben – der Widerstand folgt dem Gang, die Watt misst aber der XCadey
am Antrieb.
→ H-6.9

### R-6.10 Ein durch Ausführungsfehler verdorbener Test wird gerechnet, nicht verworfen (Stefan, 29.11.2026)
**Anwenden:** Ist ein Test gefahren, aber durch einen **belegten Ausführungsfehler** (Pacing, Abbruch) nur eine untere
Schranke: **nicht** nachtesten vorschlagen und **nicht** den alten Wert behalten, sondern
(1) den Erwartungsbereich aus mindestens **zwei unabhängigen Rechenwegen** bestimmen (CP/W' aus einem sauberen
All-Out, Endspurt-/Teilintervall-Logik, historischer Quercheck mit Geräte-Offset), (2) Vorschlag ist die **Mitte** –
**Stefan entscheidet die Zahl** und darf die Motivation ausdrücklich als Argument mitnehmen. Dann seinen Wert setzen
(29.11.: das obere Ende) und **einen Kontrollpunkt definieren**, an dem es ohne Test korrigiert wird (brechen die
ersten Einheiten des Blocks mit den neuen Zielwerten weg → eine Stufe zurück), (3) gegen die Trainingsevidenz plausibilisieren (welche
SwSp-/Schwellenwatt liefen bei welchem RPE), (4) den Wert als **Modellwert** kennzeichnen und den Bestätigungstest +
Zielwert (10min = FTP ÷ 0,90) in `fortschritt.md` schreiben. Rohwert und Modellwert immer beide dokumentieren. Nie
als „gemessen“ ausgeben.
Der Nachtest KW49 ist erledigt (Stefan wollte keinen) – nicht wieder aufmachen; die Bestätigung der FTP läuft über
den Test KW05/27 (So 7.2.).
**Warum:** Eine zu hohe FTP kostet im HIT-Block abgebrochene Intervalle, eine zu tiefe nur 2 % Reiz – und ein
reiner Pacing-Fehler rechtfertigt keinen zusätzlichen Test.
→ H-6.10

### R-6.11 FTP-Test-Setup (entschieden, Stefan 24.9.2026)
**Anwenden:**
- **Tarmac mit XCadey auf den Flux**, **nur eine Datei:** XCadey → COROS DURA (seit 29.11.2026 keine
  Parallelaufzeichnung). **Kein ERG-Modus** (Ausbelastung unmöglich) – freie Fahrt (`freeride`, Sim-Modus, flache
  Strecke), geschaltet wird am Tarmac: `freeride` schaltet das ERG ab, dann zählt das reale Streckenprofil (Stefan,
  10.12.2026, R-6.12) → **flache Strecke Pflicht** (R-6.9, Auswahl R-8.1). Protokoll und Auswertung
  (FTP = XCadey-10min-Ø × 0,90, Sentiero 3+10min): `modules/ftp-test.md`.
- Liegt doch eine zweite Datei vor: in intervals.icu löschen oder von der Belastungsrechnung ausnehmen (Häkchen
  „Exclude from fitness/Not on fitness chart“ in der Aktivität). Gleiche Watt machen sie nicht harmlos – intervals.icu
  zählt die TSS beider Aktivitäten (CTL, ATL, TSB, ACWR, Readiness, Rampenrechnung). Beim nächsten Fall einmal klar
  sagen und dann nicht nachfassen.
- **Test-Pacing gehört in die Workout-Description:** in Zeile 1 absolute Startwatt + Checkpoint nennen (3min: „Start
  440W, 1. Minute nicht über 450“ · 10min: „min 1–2 X W, min 3–7 X+5W, ab min 8 alles – HF ab min 4 bei 180+“), die
  Zielwerte aus dem letzten Test rechnen und im Output nennen. Nie nur „All-Out“ in die Description schreiben.
- Danach neue FTP setzen in **intervals.icu, COROS DURA (outdoor) und MyWhoosh (indoor)** – Stefan macht das selbst.

**Warum:** Beide Wintertests scheiterten am Pacing, nicht an der Form, und eine zweite Datei hat die Load
verdoppelt.
→ H-6.11

### R-6.12 Workout-Zustellung (verifiziert 21.9.2026)
**Anwenden:** Wege: intervals.icu → **MyWhoosh** (indoor, seit 17.10.2026, kommt an) und intervals.icu → **COROS**
(Pace 3, DURA). Regeln 1–3 stammen aus der Tacx-Zeit und gelten vorsichtshalber weiter (was MyWhoosh anzeigt:
R-8.2); Regel 4 ist für MyWhoosh bestätigt, Regel 5 umgeht eine offene Frage:
1. **Keine Emojis in intervals.icu-Workoutnamen** (Tacx zeigt `������`). Umlaute, `×`, `–` gehen. Emojis nur in
   `planung/kw*.md`.
2. **Nur Zeile 1 der Description kam in der Tacx-App an** → dort steht die Steueranweisung.
3. **Absolute Watt in Zeile 1**, kurz, ohne Erklärbär.
4. **`freeride`-Schritte schalten das ERG ab** – in MyWhoosh bestätigt (Stefan, 10.12.2026: „ja tut es und dann
   zählt die reale Strecke“): dann zählt das reale Streckenprofil (Sim-Modus, R-6.9), die Watt folgen dem Gang.
   Passt für den FTP-Test, verlangt aber eine flache Strecke (R-8.1). Normale Workouts ohne freie Schritte laufen
   weiter in ERG.
5. **Indoor-Intervalle: fester Wert, nie Bereich** – Umsetzung R-6.13, Wert R-7.10, offen R-8.2.

**Warum:** Was in der App ankommt, entscheidet, ob Stefan das Workout so fährt wie geplant.
→ H-6.12

### R-6.13 intervals.icu-Workouts: Fallen
**Anwenden:**
- **Drinnen fester Wert leicht oberhalb der Mitte des Zielbereichs (Stefan, 10.12.2026), draußen Korridor**
  (R-7.10). `workout_steps` kann keine Korridore – `power_pct_low/high` wird zu einem
  festen Wert (verifiziert: 56–68% → 55%) – für Outdoor-Korridore die Description-Route (`- 70m 52-69%`).
  `workout_doc` bleibt dann leer, bis Stefan das Workout **einmal in intervals.icu öffnet** – Hinweis dazu in die
  Beschreibung.
- Deshalb: Indoor-Intervalle über `workout_steps` mit `reps` und festem Wert leicht oberhalb der Mitte des
  Zielbereichs (Stefan, 10.12.2026; Zielbereich = %FTP-Bereich des Intervalltyps laut `athlete/profil.md` → Workout-Zielwattwerte, R-7.10); die Description-Route bleibt für Outdoor-Einheiten mit Wattkorridor und für Schritte < 1 min. (Bei der
  Description-Route ist die Struktur nicht per API prüfbar; `workout_steps` zeigt Balken auf Uhr/App, ICU rechnet die
  Load selbst.)
- **`workout_steps`** rundet auf ganze Minuten (20s → weg, 30/45s → 60s) → nur für Einheiten ohne Schritte <1min.
- **Strides/Antritte** über die Description-Route (`- 20s 120% Pace` gültig). Nie auf 60s strecken.
- **Distanzen:** `m` heißt in intervals.icu **Minuten** → Distanz immer in km (`0.4km`) bzw. `distance_m`. Freitext
  nie mit `- ` beginnen (wird als Schritt geparst) → `·` benutzen.
- **Wiederholungsblock (`6x`): Leerzeile VOR dem `6x` und NACH dem letzten Schritt des Blocks – aber keine zwischen
  `6x` und seinem ersten Schritt.** Fehlt die Leerzeile davor, hängt intervals.icu das `6x` als Text an den
  vorherigen Schritt; steht eine dahinter, kommt **genau ein** Intervall an. Richtig: `\n\n3x\n- 15m 88-91%\n- 5m 55%\n\n`.
- `pace_pct` = % der Schwellen*geschwindigkeit*, **388 s/km (6:28) = 100%**: 75–87% = 8:40–7:25 (Zone Z1 Easy;
  Planungsband Easy 84–91 %, R-3.5), 105% = 6:10, 119% = 5:25.
- Nach jedem Anlegen `get_planned_events` prüfen (`workout_doc.steps`, `moving_time`), bevor „fertig“ gemeldet wird.
- Rad-Bibliothek: `.zwo` nur für `type: "Ride"`; Dateinamen exakt aus `planung/workout_index.md`.

**Warum:** Jede dieser Fallen hat schon ein Workout gebrochen, ohne dass es beim Anlegen auffiel.
→ H-6.13

### R-6.14 Dashboard-Filter: Recall vor Präzision (Stefan, 7.12.2026)
**Anwenden:** Für jeden Chart-Filter, der Einheiten auswählt: im Zweifel aufnehmen. **Schwellen nie absolut, immer
relativ oder abgeleitet** – im HF160-Chart Anteil der Laufzeit (30%) und die HF-Grenze als `LTHR − 10`, damit sie
nach dem 5km-Test KW05/27 automatisch mitwandert. Vor dem Bau eines Filters erst prüfen, was die vorhandene Logik
ohnehin schon aussortiert (im HF160-Chart filtert in Wahrheit „mind. 180 s im Band 157–163“).
**Warum:** Ein fehlender Easy-Lauf kostet einen echten Datenpunkt, eine durchgerutschte Qualitätseinheit nur
Rauschen – und absolute Minutenwerte skalieren nicht mit der wachsenden Dauer.
→ H-6.14

### R-6.15 Bibliotheks-Ausnahmen beim Warmup
**Anwenden:** Drei Qualitäts-`.zwo` der Bibliothek bestehen den Warmup-Check nicht: `KA_1x10_SwSp_3x12` (keine
Treppe), `IE_SwSp-FatMax-nüchtern`, `5x12LC`. Die Bibliothek bleibt unangetastet. Vor Einsatz prüfen und den Warmup
per `workout_steps` ergänzen (bei `KA_1x10_SwSp_3x12` die KA-Treppe) oder die Abweichung mit
`Warmup-Abweichung: <Grund>` in der Description begründen.
**Warum:** So ist die Abweichung eine dokumentierte Ausnahme statt eines Widerspruchs zur Warmup-Regel (R-6.4).

### R-6.16 Kraft- und Plyo-Beschreibungen in intervals.icu: Markdown-Format (Stefan, 21.12.2026)
**Anwenden:** intervals.icu zeigt die Description einer `WeightTraining`-Einheit als Markdown – ein einfacher
Zeilenumbruch wird zum Leerzeichen, erst eine Leerzeile beginnt einen Absatz. Aufbau:
1. **Titelzeile fett:** `**Kraft O · Oberkörper · ~35 min**` (bzw. Kraft L, Plyo-Block), dann Leerzeile.
2. **Hinweise als Absatz** (wann, Pausen, Satzende), je Absatz eine Leerzeile dazwischen.
3. **Übungen als eine durchgehende nummerierte Liste** `1. Übung · 3 × 12–20` – Zeilen direkt untereinander,
   **keine Leerzeile zwischen den Punkten** (sonst beginnt jede Übung eine neue Liste und zählt wieder ab 1).
4. Abschluss (Progression, Technik) als eigener Absatz mit fettem Stichwort: `**Progression:** …`.
5. Echte Umlaute, `×`, `–`, `s`/`Meter` ausgeschrieben (`3 × 20 Meter`, nicht `20m`). Keine Zeile mit `- `
   beginnen (wird als Workout-Schritt geparst, R-6.13). Keine Emojis im Namen (R-6.12).
Gilt für jede neu angelegte Kraft- und Plyo-Einheit; nach dem Anlegen den Text per `get_planned_events` gegenlesen.
**Warum:** Im alten Format (eine Zeile je Übung, ohne Leerzeilen) lief die ganze Übungsliste zu einem Block zusammen.
→ H-6.16

---

## 7. Erledigte Rahmenentscheidungen – nicht erneut aufmachen

### R-7.1 Events
**Anwenden:** **Hauptevent 2027: L'Étape du Tour, So 11.7.2027** (Cluses → Les Saisies, 154 km / ~4.850 Hm),
angemeldet (Stefan, 23.10.2026). **Wings for Life World Run München, So 9.5.2027 (KW18)** als B-Event Laufen,
**angemeldet** (Stefan, 5.11.2026), Ziel Halbmarathon 21,1 km – kein Rad-Taper, nur Mini-Taper im Laufen. Ötztaler
2027 nur Verlosung – erst einplanen, wenn Stefan gezogen wird. Details nur in `athlete/profil.md` → Event-Kalender.
**Neues Event immer auch in `generate.py` → `RACE_EVENTS` eintragen** (Countdown-Kachel oben im Dashboard; ohne
Eintrag bleibt sie leer). Lauf-Benchmarks bleiben eigene Zeitläufe auf Standardstrecke.
**Warum:** Die Events setzen den Rahmen der Saison; die Countdown-Kachel wurde schon einmal vergessen.
→ H-7.1

### R-7.2 Kraft
**Anwenden:** Hybrid **1× Kraft L + 1× Kraft O** (Stefan, 29.11.2026, Details R-2.4), Oberkörper bleibt Stefans
eigenes Ziel. **Lauf-ABC ist erwünscht** (Stefan, 9.12.2026: „Lauf-ABC sollten wir einbauen … Dass ich das nicht mag
ist Quatsch und ein falscher Stand“) – einbauen. KA auf der Rolle bleibt der Kraftreiz fürs Rad.
**Warum:** Das Hybrid-Modell hält, wo das alte an der Lust scheiterte; die frühere Ablehnung des Lauf-ABC war ein
falscher Stand.
→ H-7.2

### R-7.3 Laufschuhe
**Anwenden:** Zwei Paar, reichlich Reserve – nicht ungefragt ansprechen.
**Warum:** Ist geklärt.

### R-7.4 Vitamin D
**Anwenden:** Messung von Stefan verneint – erledigt, nicht wieder ansprechen.
**Warum:** Stefans Entscheidung.

### R-7.5 Infekt-Muster
**Anwenden:** Keins erkennbar → nur strukturelle Prävention (Entlastungswochen, HRV-Gate, Reise-/Schlafregel,
Fueling, Alkohol), Protokoll in `planung/langfristplan.md`.
**Warum:** Ohne erkennbares Muster gibt es nichts Gezieltes vorzubeugen.

### R-7.6 Wade/Nacken
**Anwenden:** Beschwerdefrei ist der Standard (R-2.1) · kein Wellness-Feld · Stefan meldet sich selbst · keine
Abbruchregeln in Plänen.
**Warum:** Stefan, 28.9.2026.

### R-7.7 Rad:Lauf-Split
**Anwenden:** Dynamisch: Okt 70:30 → Nov 65:35 → ab Dez 60:40. **2027 (Stefan, 23.10.2026):** Laufen bleibt trotz
Étape ein eigenes Entwicklungsziel („Spaß am Laufen“) – KW10–17 ~65:35 mit 3 Läufen, erst ab der Spezifik KW18 auf
~75:25 mit 2–3 Läufen und 1 Qualität. Nicht ab März auf „Erhalt“ zurückfahren.
**Warum:** Argument, das gezogen hat: die 7. Radstunde bringt fast nichts, die 3,5. Laufstunde entscheidet über
sub-60.

### R-7.8 HF-160-Check
**Anwenden:** Gestrichen (Stefan, 26.10.2026) – nicht wieder als eigene Einheit einplanen. Echte Lauf-Tests = 5km
(KW05) und 10km (KW09) all-out am Wochenende.
**Warum:** Das Dashboard-Chart „Pace bei HF 160“ wertet jeden Easy-Lauf aus – viele Punkte schlagen einen
Einzeltest.

### R-7.9 Rampe
**Anwenden:** Ausgangslage ~3,2h/Woche → 9–10h. Die Rampe (+10–15%/Woche, jede 4. Woche −45%) ist wichtiger als der
Zielwert.
**Warum:** Belastbarkeit wächst mit der Steigerung, nicht mit dem Zielwert.

### R-7.10 Indoor fester Wert leicht oberhalb der Mitte des Zielbereichs, outdoor Korridor (Stefan, 9.12. / 10.12.2026)
**Anwenden:** Indoor (Rolle/ERG) Intervalle mit **festem Wert leicht oberhalb der Mitte des Zielbereichs (Stefan,
10.12.2026)** (über `workout_steps`, prüfbar – warum kein Bereich: R-6.12); outdoor Korridor/Bereich
(Description-Route). **Zielbereich** = der %FTP-Bereich, den die Vorgabe für
diesen Intervalltyp nennt (Bibliotheks-/Zonenbereich, `athlete/profil.md` → Workout-Zielwattwerte; z.B. HIT_EB 106–112 %
→ Mitte 109 %, leicht darüber ~110 % FTP = 341W). Umsetzung: R-6.13.
**Warum:** Stefan: „Vorschlag folgen wir. Drinnen Fixer Wert in der Mitte, draußen Bereich dann.“ (9.12.) und
„leicht oberhalb der Mitte ist gut“ (10.12.2026).
→ H-7.10

---

## 8. Offene Punkte (nur hier führen)

### R-8.1 Flache Strecke in MyWhoosh – vor dem Test KW05/27 auswählen (offen seit 29.11.2026)
**Anwenden:** Für Tests und alle Einheiten mit exaktem Wattziel braucht es eine ebene Strecke: `freeride`-Schritte
schalten das ERG ab, dann zählt das reale Streckenprofil (R-6.9, R-6.12). Eine flache Strecke gibt es laut Stefan
(10.12.2026: „ja bestimmt“). Offen: **konkrete flache Strecke vor dem Test KW05/27 auswählen und hier eintragen**,
dann in die Description schreiben. **Nicht selbst entscheiden** – mit Stefan festlegen, Ausstattungsfrage (R-5.1).
**Warum:** Ohne ebene Strecke muss Stefan im Test schalten, obwohl er konstante Watt treten will.
→ H-8.1

### R-8.2 Was zeigt MyWhoosh von Name und Description? (offen seit 18.10.2026)
**Anwenden:** Ungeklärt, ob MyWhoosh Emojis und mehr als Zeile 1 der Description anzeigt. Bis dahin gelten die
Tacx-Regeln 1–3 aus R-6.12 vorsichtshalber weiter. Ebenso ungeprüft: welchen Wert MyWhoosh im ERG aus einem
Wattbereich hält (angeblich unteres Ende oder Mitte, keine Quelle) – umgangen, indem Indoor-Intervalle immer als
fester Wert über `workout_steps` gehen (R-6.12 Regel 5). Dass `freeride` das ERG abschaltet, ist geklärt (R-6.12
Regel 4). Für Stefan „eigentlich egal“ – nicht ausführlich nachfragen.
**Warum:** Die Regeln stammen aus der Tacx-App; ob MyWhoosh dieselben Grenzen hat, hat niemand geprüft.

*R-8.3 entfällt – geklärt 10.12.2026: Kraft-Lage flexibel (R-2.4).*

*R-8.4 entfällt – geklärt 20.12.2026: R-1.13 gilt vor der Arbeit, an freien Tagen ist Qualität am Vormittag ok (R-1.13).*

*R-8.5 entfällt – geklärt 10.12.2026: Kraft-Lage flexibel, Entscheidung in der Planung (R-2.4).*
