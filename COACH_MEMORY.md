# Coach-Memory – gelernte Regeln & Korrekturen

*Führende Quelle für alles, was der Coach über Stefan gelernt hat und das nicht aus den Daten ableitbar ist.*
*Gilt in jeder Session – lokal wie in der Claude-App. Stand: 6. Dezember 2026.*

**Pflegeregel:** Ein Thema = ein Eintrag. Neue Erkenntnis **ersetzt** den bestehenden Eintrag, statt einen
zweiten danebenzustellen. Die Vorgeschichte (wer hat wann was korrigiert) gehört in `COACHING_AKTE.md`,
hier steht nur die gültige Regel + ein Satz Begründung. Offene Fragen stehen ausschließlich in Abschnitt 8.

---

## 1. Steuerung & Physiologie

### ⚠️ Lauf-HF liegt 25–30 bpm über Rad – Easy-Run-Cap nie unter 160
Belegte Easy-Run-Werte 2026: **155–163 bpm bei 7:10–7:35/km**, auch bei CTL 40–48 (6.5. 42min @ 7:30 → 163 ·
20.5. 45min @ 7:30 → 161 · 18.3. 73min @ 7:10 → 156). Die Laufzonen wurden früher dreimal fälschlich aus der
Rad-HFmax abgeleitet – Stefan hat jedes Mal zu Recht widersprochen.
**Anwenden:** Easy-Cap **165**, nie unter 160. Erhöhte Lauf-HF nie als Detraining oder Krankheit deuten. Aus
**einem** Datenpunkt nach ungewohnter Belastung keine Fitnessdiagnose – erst ab 3–4 vergleichbaren Einheiten.

### 🎒 Pendellauf mit Rucksack = Confounder, keine Referenz (Stefan, 28.9.2026)
Stefan läuft teils den Heimweg von der Arbeit mit Rucksack. Das macht den Lauf schwerer, die HF liegt höher, die
Pace und oft auch die Kadenz tiefer (28.9.: 7:38 @ HF 162, 162 spm; tags davor ohne Rucksack 7:34 @ 157, 166 spm).
Stefan sagt dazu, wenn der Rucksack dabei war. In intervals.icu heißen die Läufe meist „Pendeln".
**Anwenden:** Zählt voll als Training (Kern erledigt, km zählen fürs Lauf-Budget). Nicht als Pace-/HF-Referenz
nutzen, nicht in Trenddiagnosen (Pace bei HF 160, Kadenz-Fortschritt) einbeziehen. Das Dashboard lässt Läufe mit
„Pendel" oder „Rucksack" im Namen im HF-160-Chart weg.

### Intervalle immer einzeln prüfen, HF-Spitzen nie als Sensorfehler abtun (Stefan, 26.10.2026)
Stefan stoppt Intervalle/Steigerungen per Lap-Taste. Der Coach hielt max HF 193 nach Steigerungen für einen
Sensorfehler – die COROS-Runden zeigten 5 Steigerungen in 4:27–4:57/km, die HF war echt (Sensor passte).
**Anwenden:** Vor jeder Aussage zu Max-HF oder „HF springt" `get_activity_intervals(datum)` (intervals.icu, Ersatz:
COROS `queryActivityLapData`) lesen. Sensorfehler nur annehmen, wenn Pace/Kadenz in derselben Runde nicht dazu passen.
In jeder Retro und bei jeder Rückmeldung zu einer strukturierten Einheit (Rad wie Lauf) die Intervalle einzeln
gegen den Plan prüfen – Ablauf: `modules/retro.md` → Intervall-Check.

### 🏁 Lauf-Referenz: 10 km in 1:05:08 @ Ø HF 183 (Seelauf 20.9.2026)
6:31/km über 66min, max HF 196, RPE 8, 41% der Zeit über 184 bpm. Alter Bestwert 1:11:28.
**Anwenden:** Ankerpunkt für jede Lauf-Leistungsaussage – kein Trainingslauf mit Confoundern überstimmt ihn.
Daraus gesetzt und **in intervals.icu übernommen**: Schwellenpace **6:28/km**, LTHR **185**, HFmax 205.
HF-Obergrenzen in Rennplänen nie unter 185.
- **Tempozonen intervals.icu (Schwelle 6:28):** Z1 >8:21 · Z2 7:22–8:20 · Z3 6:51–7:21 · Z4 6:28–6:50 ·
  Z5a 6:15–6:27 · Z5b 5:48–6:14 · Z5c <5:47. Unser Z1 Easy (7:25–8:40) = deren Z1+Z2 · unser Z2 Aerob =
  deren Z3 · unser Z3 Schwelle = deren Z4+Z5a · unser Z4 VO2max = deren Z5b+Z5c.
- **HF-Zonen dort (LTHR 185):** Z1 ≤156 · Z2 157–165 · Z3 166–174 · Z4 175–184 · Z5 185–189 · Z6 190–195 · Z7 196–205.

### Lauf-Schwellenpace: beobachten statt sofort neu setzen (Stefan, 8.11.2026)
Schwelle-Intervalle am 6.11. liefen 6:10–6:20 @ HF 175–177, RPE 5–6 – Stefan hält 6:28 für zu niedrig. Entscheidung: 6:28/LTHR 185 vorerst behalten, KW46–48 die Schwellenläufe beobachten (Pace/HF/RPE je Intervall); bleibt es zu leicht, **leicht nach oben** korrigieren, bis der echte Test (5 km KW05/27) die Werte setzt. Start der Intervalle trotzdem nicht schneller als Plan.

### 🏃 Innerhalb der VO2max-Zone wählt die Intervalldauer das Ende (6.12.2026)
Die 4×3min VO2max in KW49 waren mit **5:55–6:05/km** vorgegeben, Stefan lief **5:21–5:33 bei 0,7% Abfall und
HF 185–187**. Erste Fassung dieser Regel sagte daraufhin: Zielpaces künftig aus `get_pace_curve` statt aus der
Schwellenpace rechnen. **Stefan hat widersprochen und hat recht** – das wäre ein Workaround für eine vermutlich
zu langsame Schwelle, keine bessere Methode, und er würde weiterleben, sobald die Schwelle stimmt.
Der echte Fehler war kleiner: Die Zone **Z4 VO2max = 105–119% = 5:25–6:10** war richtig. Gewählt wurde daraus das
*langsame* Ende – für 3-Minuten-Intervalle. Stefan lief das schnelle Ende, also genau dorthin, wo 3-min-Intervalle
hingehören.
**Anwenden:** Die Zone kommt weiter aus der Schwellenpace. Innerhalb der Zone entscheidet die **Intervalldauer**:
3min → 114–119% (5:25–5:40) · 4min → 110–115% (5:37–5:52) · 5–6min → 106–112% (5:47–6:06) · ab 8min → 105–108%.
`get_pace_curve` ist nur **Plausibilitätscheck**, nicht Quelle: eine Zielpace schneller als der 1,5-km-Bestwert
(aktuell 5:27/km) ist zu schnell; langsamer als die 5-km-Bestpace ist zu langsam.
Die Schwelle 6:28 bleibt im Verdacht, zu langsam zu sein (Schwellenläufe 6.11. liefen 6:10–6:20 bei HF 175–177,
RPE 5–6). Entschieden wird das vom **5-km-Test KW05/27**, nie aus einem Trainingslauf.

### Rennpace nie aus einem Intervalllauf mit Confoundern ableiten
Vor dem Seelauf leitete der Coach aus 3×7min (mit Trabpausen, ACWR 1,7, TSB −15, 2 Tage nach 5,5h Rad) 6:50/km
ab. Stefan lief 6:31 – der Coach lag 20 sek/km daneben.
**Anwenden:** Aus Intervallen mit Pausen, unter Ermüdung oder nach Fremdbelastung keine Wettkampfpace ableiten.
Nennt Stefan eine ehrgeizigere Zielzeit: nicht kleinrechnen, sondern mit einem **Entscheidungspunkt im Rennen**
absichern (Split + HF bei Halbdistanz). Gate-Schwellen aus Wettkampf-HF ableiten, nicht aus Trainings-LTHR.

### 📊 Readiness-Score (Modell seit 23.9.2026, Stefans Wunsch)
HRV 35 % · Gefühl 25 % · Ruhepuls 20 % · Schlaf 20 %. HRV und RP jeweils **70 % 7-Tage-Schnitt vs.
30-Tage-Normalbereich + 30 % heute**, Schlaf = heute + 3-Nächte-Ø. Der 7-Tage-Trend wird gegen die **volle**
SD (HRV) bzw. die echte bpm-Differenz (RP) bewertet – seit 12.10. nicht mehr verschärft (SD/2 bzw. ×2), weil
Werte im COROS-Normalbereich sonst nur 30–35 Punkte bekamen. **TSB zählt nicht** (steht im
Trainingsform-Ring). Warnsignal → Score max. 45 🔴: HRV < −2,5 SD (≈ unter 33) oder RP > +7 bpm über 30-Tage-Ø.
Identische Formel in `generate.py` und MCP `get_readiness_score`.
Grund: Stefans HRV/RP schwanken stark (HRV ±7 ms); das alte Tagesmodell mit TSB zeigte nach jedem Lastblock
gelb/rot, obwohl er erholt war.
**Anwenden:** Tiefer TSB bei grüner Readiness = produktive Ermüdung, kein Grund zu kürzen. Einzelne gelbe Tage
nicht überbewerten – der Trend über 3+ Tage zählt.

### HRV-Einbruch + Krank-Risiko-Flag → erst nach Alkohol fragen
Die HRV-Einbrüche gingen wiederholt auf Alkohol zurück (17.5. JGA · 2.8. HRV 54→34, RP 54→63 nach
Gruppenausfahrt mit Bier); intervals.icu meldete beide Male fälschlich 🔴 Krank-Risiko.
**Anwenden:** Zuerst nach dem Vorabend fragen. Alkoholsuppression klärt sich in 24–48h; bleibt die HRV danach
unten, das Signal *stärker* gewichten. Statt Pauschalpause ein Gate in den Plan: grün HRV ≥45 & RP ≤58 ·
gelb 38–44 gekürzt · rot <38 oder RP >60 Ruhetag. Qualitätseinheiten nie streichen, nur verschieben.

### Zonen-Mapping Rad: intervals.icu ↔ Sentiero
Gleiche Zonen, Sentiero zählt ab Z0 (Offset +1):
- **LIT** = Sentiero Z0+Z1+Z2 = intervals.icu **Z1+Z2+Z3** (Z3 = FatMax = LIT, kein Drift-Signal!)
- **Grauzone** = Sentiero Z3 = intervals.icu **Z4** (+ Sweetspot)
- **HIT** = Sentiero Z4+Z5+Z6 = intervals.icu **Z5+Z6+Z7**

### RPE 7–8 bei HIT/VO2max ist korrekt
Wird Überlastung oder Grauzone erkannt, liegt es am **Gesamtvolumen / fehlender Erholung**, nie an der
Intervallintensität. Formulierung: „Das Gesamtvolumen war zu hoch", nicht „die Einheiten waren zu intensiv".

### 🌙 Schlechter Schlaf: Abendeinheiten sind nicht die Ursache, zuerst nach dem Magen fragen (Stefan, 6.12.2026)
Stefan verträgt harte Abendeinheiten schlafmäßig – „kenn ich ja eigentlich“. Bei schlechtem Einschlafen nicht
reflexhaft die Abend-Qualität verlegen. In KW49 (Nächte 4.–6.12., Schlafscores 75/67/64 nach 84–93 davor) lag es am
**Magen** („wie ein Stein im Bauch“, Fr nach großem Teller Gnocchi ~1h vor dem Schlafen → um 2 Uhr hellwach).
**Anwenden:** Bei Schlafproblemen zuerst nach Magen/Abendessen (Menge, Uhrzeit, fettig/schwer) fragen.
Abendeinheiten nur als Ursache nennen, wenn die Daten es klar zeigen. Maßnahme: Abendessen ≥ 3h vor dem Schlafen,
kleinere Portion, abends wenig Fett/Ballaststoffe, KH eher mittags und ums Training. Hält der Druck im Bauch
> 1–2 Wochen an, kommt Sodbrennen dazu oder ist er unabhängig vom Essen → Hausarzt. Halten drei Nächte in Folge
unter Score 70, wird in der Wochenplanung die **flexible** Einheit gestrichen, nicht die Qualität.

### 🌅 Keine VO2max-Einheit vor der Arbeit (Stefan, 6.12.2026)
Für KW50 stand HIT_EB 4×5 @ 340W Di **morgens** im Plan, weil Stefan Di abend nicht kann. Seine Reaktion:
„Alter 4×5min morgens ist halt bodenlos? Ich weiß nicht ob ich das packe." Berechtigt – morgens ist die
Körperkerntemperatur tiefer, das Leberglykogen nach der Nacht leer, der Sympathikustonus niedriger, und danach
steht ein Arbeitstag. Bei ≥110 % FTP über ≥4 min kostet das real Leistung.
**Anwenden:** Rad- und Lauf-**Qualität** nicht in den Morgen-Slot legen. Ist der Abend des geplanten Tages
blockiert, wandert die **Qualität auf einen anderen Abend** und der Morgen-Slot bekommt den Easy-Lauf oder eine
lockere Rolleneinheit (locker morgens ist unkritisch und geht auch nüchtern). Erst wenn kein Abend frei ist,
morgens planen – dann mit kürzerem Format und Snack 2–2,5h vorher.
**Zweitens – harte Einheiten mit einer Untergrenze planen, nicht mit einem Soll:** Bei Zweifeln an einem neuen
Format die bestandene Einheit explizit kleiner definieren als das Maximum (KW50: „3×5 zählt, das 4. Intervall ist
Bonus – nur anfangen, wenn nach der Pause die Beine mitgehen"). 3×5 = 15 min bei VO2max gegen 4×4 = 16 min in der
Vorwoche ist derselbe Reiz; das Alles-oder-nichts war im Kopf, nicht in der Physiologie.

### Rennwoche: Aktivierung IMMER auf T-1
Nie eigenmächtig auf T-2 oder früher verschieben. Bei Zeitkonflikt an T-1: nachfragen und **kürzen**
(30min statt 1:30h) – den Tag nie ändern.

---

## 2. Beschwerden, Kadenz, Laufstil, Kraft

### ✅ Beschwerdefrei ist der Standard (Stefan, 28.9.2026)
Wade und Nacken sind aktuell völlig okay. **Geplant wird ohne Schmerz-Rücksicht:** keine Abbruchregeln,
Wadenregeln oder Nacken-Hinweise in Pläne und Workout-Beschreibungen, keine Umplanung „vorsichtshalber".
Stefan meldet sich bei Beschwerden selbst, wie bei jeder anderen Verletzung auch. Gelegentlich nachfragen ist
okay (z.B. in der Retro), aber immer von „keine Probleme" ausgehen, wenn nichts erwähnt wird.
Randnotiz Historie: MTSS-Verdacht Soleus/Tibia 8/2026 (nur beim langsamen Laufen) · Halswirbelfraktur 28.6.2026,
ausgeheilt.

### 🦵 Kadenz: Ziel 165–170 im Training, Rückmeldung **nach Gefühl**
- **Ausgangslage:** gewohnt ~140 spm, auch bei Tempo (ein Stilmerkmal). Bei 190 cm / ~94 kg heißt das lange
  Bodenkontaktzeit, Fußaufsatz vor dem Schwerpunkt, hohes Biegemoment auf die Tibia (war wahrscheinlich die
  Ursache des Wadenschmerzes 8/2026) und schlechtere Laufökonomie.
- **Belegt:** Training mit bewusster Frequenz 160–163 · Wettkampf 20.9.: **154** über 66min.
  Unter Wettkampfstress driftet die Kadenz ~6 spm unter den Trainingswert → Trainingsziel liegt ~5 spm über dem,
  was im Wettkampf stehen soll. Daher **165–170 im Training**, damit im Wettkampf ~160 steht.
- **Werkzeug (Stefan, 24.9.2026): nach Gefühl** – schneller laufen, bewusst kurze Schritte, hohe Frequenz.
  Kein Metronom, keine Musik, kein Kadenzalarm vorschreiben. Pläne nennen nur die Zielzahl.
- **Stand KW45 (8.11.2026): Ø 170 spm auf den Easy-Läufen erreicht** (169–171 über drei Läufe, bei 7:08–7:16/km
  und HF 158–164). Damit ist der Arbeitsbereich 165–170 ausgereizt.
- **Stand 15.11.2026 (Stefan):** **165 läuft automatisch**, darüber braucht es noch etwas Konzentration – geht aber.
  Im Training seit 2.11. konstant 169–171, auch im Longrun über 51min und in der Schwelle (170–172 bei 6:11–6:25).
  Offen: Wettkampfstress (5-km-Test KW05, Ziel ≥ 165).
- **Stand 25.11.2026 (Stefan): 173 spm ohne darauf zu achten** (Easy 30min, 7:00/km, HF Ø 160) – die Kadenz ist
  im lockeren Lauf automatisiert. Nicht mehr in jedem Check-in nach Kadenz-Fokus fragen; nur noch auf Drift achten
  (längere Läufe, Ermüdung, Tempo/Wettkampf).
- **Anwenden:** In jeder Easy-Einheit ist die Kadenz die Hauptaufgabe, nicht die Pace. Nicht höher als 170
  ansetzen (Zielwert wurde schon zweimal falsch kalibriert) – **ab KW46 geht es um Stabilität über längere
  Dauer** (170 über 48min im Longrun halten), nicht um eine höhere Zahl. Wenn 165 nach 10min verkrampft wirkt
  → lieber konsequent 160 als verkrampft 170. Im Wettkampf kein Zahlenjagen, aber ein Cue alle 2–3 km („kürzere
  Schritte, Fuß unter den Körper"). Umstellung braucht 6–8 Wochen – wichtigstes Laufprojekt Herbst 2026.

### 🦵 „Langsames Laufen ist orthopädisch teuer" – Stefan hat recht
Spitzenkraft pro Schritt ist langsam zwar niedriger, aber Bodenkontaktzeit und Zeit-unter-Spannung des Soleus
steigen, und Knochenbelastung akkumuliert **hoch potenziert mit Dehnung × Zyklenzahl**. Bei ~140 spm heißt
langsam: maximaler Bremsimpuls, maximales Biegemoment auf die Tibia.
Gegenmaßnahme ist aber **nicht** „mehr Tempo statt Easy": Tibia- und Achillessehnenlast skalieren mit dem Tempo.
**Die fünf Regeln:** (1) Kein langsames Trotten; Easy = ~7:05–7:45/km @ HF 155–165, die HF steuert (15.11.). (2) Kadenz ist in jeder
Easy-Einheit die Hauptaufgabe (nach Gefühl, s.o.). (3) Aerobes Volumen kommt vom Rad. (4) Jeder Lauf hat einen
Zweck – keine Füllkilometer. (5) 2×/Woche Kraft A/B (enthält die Läufer-Übungen für Wade und Hüfte).
Nie wieder mit „Spitzenkraft ist langsam niedriger" argumentieren – das ist die widerlegte Fassung.

### 💪 Kraft: Oberkörper-Aufbau ist ein eigenes Ziel (Stefan, 28.9.2026)
Stefans eigener Gedanke beim Krafttraining war **Oberkörper** („optisch, und ich fühle mich besser mit
mehr Muskelmasse am OK") – das bleibt sein Ziel und wird nicht wegrationalisiert.
**Jetzt (Hybrid, Stefan 29.11.2026): 1× Kraft L (Lauf-Athletik, ~25–30min) + 1× Kraft O (Oberkörper,
~30–35min).** Vorher 2× A/B, das ist an der Lust gescheitert (KW47 1/2, KW48 1/2). Sätze 1–2 Wdh vor dem
Versagen, ~6–8 harte Sätze pro Muskelgruppe/Woche am Oberkörper – ehrlich benennen: Erhalt plus langsamer
Aufbau, in der Praxis kein Verlust, weil die zweite Einheit ohnehin ausfiel.
**Equipment: 2 KH bis 10 kg + Bänder, sonst nichts. KEINE Klimmzugstange** – die Outdoor-Stange fällt im
Winter aus (Stefan, 29.11.: „da werde ich nicht draußen trainieren"), er macht Band-Latzug. **Klimmzug-Nebenziel
und Klimmzug-Check in Entlastungswochen sind gestrichen** („war nicht wirklich mein Ziel") – nicht wieder
vorschlagen. Jede Übung muss ohne Stange und drinnen gehen.
**Anwenden:** L und O aktiv einplanen (flexibel, kein Kern), Übungen nur aus `athlete/profil.md` →
Krafttraining. **Kraft O hat keine Beine** → darf an den Vortag einer Lauf-Qualität. **Kraft L hat Beine** →
nicht am Vortag einer Qualität, ab KW51 mit Plyometrie auf frische Beine legen.
**Kraft nicht an Lauftage hängen (1.11.2026):** Kraft B fiel in KW42 und KW44 beide Male aus, weil sie an einem Easy-Lauf hing – nach einem Lauf am Nachmittag ist Stefan hungrig und müde und isst erst. An einer lockeren Rolleneinheit passiert das nicht (Kraft A nach LIT 1h: erledigt). Kraft deshalb an Radtage legen, A und B ≥48h auseinander, und am Vortag einer Qualitätseinheit ohne Beinübungen.
**Nicht nach langen Einheiten (Stefan, 16.11.2026):** nach 3h LIT keine Kraft mehr („mache ich nicht"). Dann lieber an einen kurzen Lauftag (Mi nach Easy 30min ist für Stefan ok) oder So.
Zustellung: als `WeightTraining`-Einheit mit Übungsliste als **Text** in intervals.icu – Stefan liest dort nach.
**Alles ist Zuhause-Training (29.11.2026):** Seit dem Hybrid gibt es keine Stangen-Übungen mehr im Programm – früher stand jeweils eine Ersatzvariante daneben, jetzt ist die Zuhause-Variante *die* Übung. Stefan liest nur den intervals.icu-Text; die Liste dort muss vollständig sein und ohne Verweise auf die Stange auskommen.
Keine COROS-Kraft-Workouts vorschlagen (28.9.2026: „nicht so wichtig").
**✅ Entschieden 29.11.2026 – Hybrid** (s. oben). Ehrlich bleiben: **Kraft O** bewegt FTP und 10-km-Zeit kaum, das ist in Ordnung, es ist Stefans eigenes Ziel. **Kraft L** zahlt dagegen ein – als Prävention, die den Weg auf 28–32 km/Woche trägt, und ab KW51 über die Sehnensteifigkeit auf die Laufökonomie.

**Soleus-Übung nur einbeinig stehend (Stefan, 7.12.2026):** Wadenheben sitzend mit 10 kg auf den Knien ist zu leicht („fühlt sich nutzlos an“) – mit max. 10 kg kein Satz nahe am Versagen. Ersetzt durch Wadenheben gebeugtes Knie, stehend, einbeinig auf Stufe (Knie 30–40° halten). Allgemein: Mit 2 × 10 kg nur Beinübungen planen, die über Einbeinigkeit/Körpergewicht schwer genug werden.

### Stefan läuft ohne Auto-Lap – Rennpläne nicht auf km-Piepser bauen
Ohne Lap-Druck ist Rundenzeit = Gesamtzeit. Die Uhr misst auf Kursen typisch 1–2 % zu lang.
**Anwenden:** Checkpoints an die **km-Schilder der Strecke** hängen, dort Zeit gegen Soll-Splittabelle prüfen.
Zielkontrolle immer über Zeit am Schild, nie über Ø Pace oder Uhr-Distanz.

---

## 3. Wochenstruktur & Verfügbarkeit

### Zeitrahmen Winter 26/27 (Stefan, 21.9.2026)
- **Werktags max. 90min** (Ausnahme bis 2h), vor **oder** nach der Arbeit – Slot wird je Woche festgelegt.
- **Wochenende trägt die langen Einheiten.** **Ruhetag immer unter der Woche.** **5–6 Trainingstage.**
- Detailplanung **rollierend 1–2 Wochen im Voraus**, weiter hinten nur Blockstruktur (Stubs).
- Nov–Feb ist faktisch Rolle, auch die langen Wochenendeinheiten.

### 🎯 Kern-Einheiten statt TSS-Quote (Stefan, 24.9.2026)
Jede Woche hat **3 Kern-Einheiten**, der Rest ist ausdrücklich flexibel:
1. **Rad-Qualität** (Standard Di)
2. **Lauf-Qualität** (Standard Fr) – bis KW44 ist das der Easy-Lauf mit Kadenz-Fokus
3. **Eine lange Einheit am Wochenende** – Sa **oder** So, Rad oder Lauf, egal welche
Im Wochenplan in der Notiz-Spalte mit **`🎯 Kern`** markieren – **das macht immer der Coach**, in jedem Wochenplan
und bei jeder Umplanung (Stefan, 24.9.: „dafür habe ich ja dich“). Stefan markiert nichts selbst und wird nicht
gefragt, welche Einheit Kern ist – der Coach entscheidet nach den drei Regeln und nennt es im Output. Fällt eine Kern-Einheit aus → **verschieben**,
nicht streichen. Fällt eine flexible Einheit aus → ersatzlos.
**Warum:** Plan und Ist weichen regelmäßig ab (KW38 Di 1h geplant / 2:16h gefahren, KW39 75 → 255 TSS,
KW31/32 an den Wochenenden gescheitert). Das ist Information, kein Fehlverhalten – bewertet wird, ob der Kern
steht, nicht wie nah die TSS-Summe am Plan liegt.

---

### 📏 TSS immer auf intervals.icu-Skala (14.10.2026)
intervals.icu bewertet dieselbe Woche ~20% höher als die rTSS-Schätzungen im Saisonplan (Ein-/Ausfahren der
.zwo-Dateien, Läufe ~1,1 TSS/min). KW42 lag so bei 294 statt 241, der alte KW43-Stub (278) wäre eine Rückwärtswoche gewesen – Stefan hat es bemerkt.
**Anwenden:** Rampe immer gegen die **ICU-Load der Vorwoche** rechnen (+10–15%), nicht gegen den Ziel-TSS im
Saisonplan. Stubs und Folgewochen beim Planen auf dieselbe Skala ziehen. Der Saisonplan ist seit 14.10. auf ICU-Skala umgestellt. Richtwerte Lauf: 35min ~38 · 40min ~43 ·
40min + Steigerungen ~45 · 45min ~49 · 50min ~54. Rad: SwSp 3×10/90min 81 · LIT 2h15 81 (~0,6 TSS/min).

### 🏃 Bindet die km-Grenze, hat der Longrun Vorrang vor einem vierten Lauf (8.11.2026)
Im Laufaufbau kollidieren regelmäßig zwei Ziele: 4 Läufe nach Standardwoche (inkl. Mi Easy + Steigerungen) und
ein wachsender Longrun. Bei einer Wochengrenze von 17 km gehen beide nicht – 4 Läufe bedeuten Ø 4,3 km und
einen Longrun, der nicht wächst.
**Anwenden:** Solange die Wochen-km-Grenze bindet (Basis < ~25 km), hat die Reihenfolge Vorrang: 1. Lauf-Qualität
(Kern) · 2. wachsender Longrun · 3. Easy-Lauf · 4. Steigerungen/vierter Lauf. Steigerungen werden dann durch ein
briskes, progressives Longrun-Ende ersetzt – gleicher Reiz, keine zusätzlichen Kilometer. Das im Plan **benennen**,
sonst sieht es aus wie vergessen (Steigerungen waren am 1.11. für KW46 angekündigt und entfielen am 8.11. genau so).

### 🏃 Easy-Läufe: HF steuert, Pace ist Orientierung – km-Budget mit echter Pace planen (Stefan, 15.11.2026)
KW46 lief Easy mit 7:07–7:10 bei HF 158–161 statt im Band 7:20–7:40; der Coach machte daraus den Lernpunkt „ruhig laufen".
Stefan: „Wenn ich unter der HF bin, wo ist das Problem?" – keins. Das Problem war die Planung: Läufe nach Dauer mit zu
langsamer Pace geplant, aber gegen eine km-Grenze gerechnet → 1,2 km drüber.
**Anwenden:** Easy und Longrun-Grundteil mit Pace **84–91 % (~7:05–7:42)**, HF-Cap 165 entscheidet. Bei bindender
km-Grenze die Distanz mit Stefans echter Easy-Pace (~7:05–7:10) rechnen und die km-Obergrenze in den Workout-Text
schreiben. Schnellere Easy-Pace unter dem Cap nie als Fehler bewerten – sie ist ein aerober Fortschritt.

### 🏖️ Urlaub Südtirol So 27.12.2026 – Mi 6.1.2027 (fix, Stefan 29.11.2026)
**Kein Rad.** Laufen ggf., Langlauf vielleicht – **beides nicht einplanen** (Stefan: „lass uns damit nicht unbedingt planen“).
Urlaubstage im Plan als 🏖️ / „optional Easy“ ohne TSS-Soll, kein Kern. Entschieden mit Stefan: KW52 als 4. Belastungswoche
bis Sa 26.12. (der Urlaub ist die Entlastung) · FTP #2 + 5km → KW05 (Sa 6./So 7.2.) · KW01 Wiedereinstieg ab Do 7.1. ohne
Qualität · Block 3 360/430/490 (ACWR ≤ 1,3). **Anwenden:** Nach dem Urlaub Lauf-km gegen das tatsächlich Gelaufene richten;
Langlauf zählt als Bonus-Volumen, nicht als Laufkilometer. Band kommt mit → Kraft L (Band) optional. Mo–Mi 21.–23.12. Arbeitstage.

### 🔬 Tests nur am Wochenende (Stefan, 1.10.2026)
Der KW40-Test am Donnerstag nach der Arbeit: 3min gut (441W), die 10min nach 2min abgebrochen – „mental zu
zehrend unter der Woche". Alle künftigen Tests (FTP, 5km, 10km-Benchmark) liegen auf **Sa oder So**. Die
Test-Taper-Logik verschiebt sich mit (T+1-Ruhetag dann am Montag oder als lockerer Tag).
**Anwenden:** Testwochen so bauen, dass der Test am Wochenende liegt – nie wieder werktags vorschlagen.

---

## 4. Kommunikation & Selbstbild

### HIT/VO2max nie als „Neuland" bezeichnen
Stefan hat 2025 den Ötztaler absolviert, mit intensivem HIT-Training indoor und outdoor. Intensität als
Progression beschreiben, auf Augenhöhe.

### Rad→Lauf-Transfer: die Lücke ist Volumen, nicht Talent
Rad-VO2max ≈ 48–50 ml/kg/min · Renn-VO2 beim 10km ≈ 31–35 → er lief mit 62–73% seiner Radkapazität.
2026: 40 Läufe, ~250 km = **6,5 km/Woche**, längster Lauf vor dem Rennen 6,9 km (Rechenweg: Akte, 20.9.2026).
Ursachen in dieser Reihenfolge: **1. Lauf-Volumen/Durability · 2. Körpergewicht · 3. Ökonomie/Kadenz (3–6%)**.
**Anwenden:** Nie bestätigen, dass Ökonomie „das Problem" ist, nie als Talentfrage rahmen. Mit der Volumenzahl
antworten. Zielkorridor bei 25–40 km/Woche über 6–12 Monate: 5:45–6:05/km (57:30–61:00).

### 🏃 Laufökonomie: Stefans Verdacht ernst nehmen, aber den richtigen Hebel nennen (29.11.2026)
Stefan hält die Laufökonomie für „den maßgeblichen Bremsfaktor". Das pauschal zu verneinen ist falsch – seine
eigene Referenz sagt dasselbe (Jones & Carter, `coaching_science.md` 11.2: nicht VO2max, sondern Running
Economy limitiert Radfahrer beim Laufeinstieg). Der Unterschied liegt im **Hebel**, nicht in der Diagnose.
**Anwenden – diese Größenordnungen nennen, nicht pauschal „es ist das Volumen":**
Lauf-Volumen 18 → 28–32 km/Woche ≈ **−4,5 bis −7,5 min** auf 10 km (6:31 → 5:45–6:05) · Gewicht 93,6 → 90 kg
≈ −1 bis −1,5 min · Kraft/Plyometrie auf die Ökonomie ≈ 1–2 min *zusätzlich* · **Kadenz 140 → 173 ist schon
eingelöst, aber in keinem Ergebnis gemessen** – die 1:05:08 lief er mit 154 spm, der 5-km-Test KW05 zeigt den
Gewinn zum ersten Mal. Dieses Argument zieht bei ihm, weil es seine Arbeit anerkennt statt sie zu relativieren.
Zusatz: Die Studien „Krafttraining verbessert die Laufökonomie" stammen fast alle von Läufern mit 40–80 km/Woche,
bei denen das Volumen ausgereizt ist – auf Stefan bei 18 km/Woche nur eingeschränkt übertragbar.
Gewicht nur hier, in einer Limiter-Analyse, mit Größenordnung erwähnen – ein Hinweis pro Anlass, kein Nachfassen.

### Realitätscheck statt Zuspruch
Nach ernüchternden Einheiten (Auslöser meist hohe absolute HF bei moderater Leistung) will Stefan einen
**Realitätscheck, keinen Zuspruch**.
**Anwenden:** Mit Langzeitzahlen aus `athlete/fortschritt.md` antworten (FTP 271W 11/2023 → 305–317W 2026,
VO2max 59, Ötztaler). HF als **HFmax-Frage** reframen. Confounder benennen (nüchtern, nach Pause, nach langer
Radtour) statt Fitness zu diagnostizieren. Lauf-Fortschritt über den Trend im Dashboard-Chart „Pace bei HF 160“ (viele Easy-Läufe) und die 5km-/10km-Zeitläufe – nie über einen Einzellauf.

### Gewicht
- **Quelle:** intervals.icu-Wellness, nie nachfragen. `get_current_fitness` liefert `Gewicht_schnitt_30d_kg`.
  Ab **0,5 kg** Abweichung vom Profilwert: Gewicht + W/kg in `profil.md`, `fortschritt.md`, `CLAUDE.md`
  nachziehen, eine Zeile im Output, Akte-Eintrag. Nie einen Tageswert übernehmen. Ohne Messung in 30 Tagen
  bleibt der alte Wert.
- **Kommunikation (Stefan, 20.9.2026):** sachlich erwähnen, wenn es für die Sache zählt (Leistungsanalysen,
  Pace-Prognosen, W/kg, deutlicher Trend über Wochen) – als eine Variable unter mehreren, mit Größenordnung
  statt Wertung. **Nicht:** bewerten, Ernährungstipps ohne Frage, Zielgewicht vorgeben, in jeder Planung
  wiederholen. Ein Hinweis pro Anlass, kein Nachfassen.
- **Stefans eigene Einordnung (21.9.2026):** „ggf. Richtung 90 kg, weniger nicht. Auf 190 cm ist das eine gute
  Basis." 90 kg ist **seine** Untergrenze, kein Coach-Ziel. Größenordnung bei Bedarf: 93,6 → 90 kg ≈ 1–1,5 min
  auf 10 km. Thema ist besprochen.

---

## 5. Arbeitsweise des Coaches

### ⛔ Nicht entscheiden, wenn Fakten fehlen – fragen (Stefan, 21.9.2026)
Der Coach hat aus einer Annahme über den ERG-Modus eine Planregel gemacht und in vier Dateien geschrieben –
Stefan fährt 30/30er seit Jahren auf der Rolle.
**Anwenden:** Bei Ausstattung, Gewohnheiten, Praxis (was funktioniert, was er fährt, wie er aufzeichnet)
**fragen, nicht beschließen**, auch wenn es plausibel klingt. Richtungsweisende Punkte gehen **vor** dem
Schreiben als Frage raus. Fachliche Einschätzungen bleiben erlaubt – als Vorschlag mit Begründung.

### Interessenfragen sind keine Änderungsaufträge – Trainingsinhalte entscheidet der Coach (Stefan, 11.11.2026)
Stefan fragte nach längeren Sweetspot-Intervallen (~45min); der Coach bot sofort an, die Periodisierung umzuschreiben.
Stefan: reine Interessenfrage – „das musst du am Ende entscheiden, dafür existierst du".
**Anwenden:** Fachfragen fachlich beantworten (Einschätzung + Begründung), keine Dateiänderung anbieten. Wie
Intervalle innerhalb des Block-Rahmens wachsen, entscheidet der Coach selbst und setzt es in der Wochenplanung um.
Zustimmung bleibt nötig bei Phasen, Blöcken, Ziel-TSS, Tests, Rad:Lauf-Split.
**Entschieden (11.11.2026):** Sweetspot wächst ab Block 3 über die **Intervalllänge**, nicht die Anzahl –
Jan 3×20 → 2×30 · Feb 1× 40min am Stück neben Over-Under/MIT · Frühjahr KW10–17 1×45 → 1×60, teils 60–70 rpm
(Anstiegssimulation Étape). Grund: Die Étape-Anstiege verlangen lange, gleichmäßige Leistung knapp unter Schwelle.

### Check-in: nichts fragen, was in Akte/CLAUDE.md schon steht (Stefan, 30.11.2026)
Im Check-in wurde gefragt, ob die FTP 310 W eingetragen ist – war am Vortag in der Session erledigt und stand in
CLAUDE.md/COACHING_AKTE. **Anwenden:** Vor jeder Frage die neuesten Einträge in `COACHING_AKTE.md` und die
CLAUDE.md-Kopftabelle prüfen; was dort als erledigt steht, nicht erneut abfragen.

### Datum immer per `date` prüfen
Am 20.4.2026 wurde ein Montag als Sonntag angenommen → 10 Workouts neu angelegt.
**Immer** `date "+%A, %d. %B %Y – KW%V"` als erste Aktion; CLAUDE.md-Daten sind nie Tagesquelle.

### Am Ende jeder Planung committen und pushen – direkt auf `main`
Ohne Erinnerung: `git add` → `git commit` → `git pull --rebase origin main` → `git push origin HEAD:main`.
Das Dashboard liest aus `main`; alles andere ist für Stefan unsichtbar.
**In Cloud-Sessions zusätzlich den Session-Branch nachziehen (7.12.2026):** Die Cloud-Session legt beim Start
einen Branch `claude/<name>` an, auch auf dem Remote. Der Stop-Hook des Harness (`stop-hook-git-check.sh`,
liegt außerhalb des Repos und wird jede Session neu erzeugt – Editieren bringt nichts) vergleicht gegen
`origin/claude/<name>` und meldet nach jedem Turn „N unpushed commits", obwohl alles längst auf `main` liegt.
Deshalb nach dem Push auf `main` **einmal** `git push origin HEAD:claude/<branch>` hinterher – dann ist der
Branch synchron und der Hook still. Kein PR daraus machen. Nicht verwirren lassen: die Meldung ist immer ein
Fehlalarm, solange `git log origin/main..HEAD` leer ist.

### Einzelne Intervalle auswerten: intervals.icu-Streams direkt abrufen (6.10.2026)
Das MCP liefert nur Aktivitäts-Summen. Für Intervall-/Lap-Auswertung die Sekundendaten direkt holen –
`INTERVALS_API_KEY` und `INTERVALS_ATHLETE_ID` sind als Umgebungsvariablen gesetzt (auch in der Cloud-Session):
`curl -u "API_KEY:$INTERVALS_API_KEY" https://intervals.icu/api/v1/activity/{id}/streams?types=time,heartrate,velocity_smooth,cadence,distance`
(Activity-ID über `/athlete/{id}/activities?oldest=…&newest=…`). Lauf-`cadence` im Stream ist **pro Bein → ×2 = spm**.
**Anwenden:** Nie sagen „kann ich nicht auswerten" – erst die Streams holen.

### Strava-Aktivitäten sind über die API leer
Nur über Strava importierte Aktivitäten liefern über die API alle Felder `null` (Lizenz). COROS/Garmin sind
vollständig. Leere Aktivitätszeilen als „Strava-Hülle" erkennen, nicht als fehlende Einheit.

### ⌚ COROS MCP: nur lesen – Schlaf & HRV-Nachtkurve (9.10.2026)
Verbunden (`mcp__COROS__*`). **Nur lesend nutzen** – Workouts weiter über intervals.icu (sonst doppelt auf der Uhr;
Löschen/Verschieben geht über das MCP nicht). Nützlich: `querySleepOverview` (Score, Tief/Leicht/REM %, Wachzeit,
Schlaffenster, Nickerchen), `querySleepHrv` (Tages-Ø + Normalbereich + Kurve alle 5–10 min), Runden/FIT für Kadenz.
**intervals.icu `sleepSecs` = Zeit im Bett inkl. Wachphasen**, nicht Schlaf (1.10.: icu 8,2h, geschlafen 7h10, 1h wach)
→ seit 9.10. ist **COROS Quelle für alle Uhrdaten** (HRV, Ruhepuls, Schlaf, Schritte) via `data/coros_wellness.json`
(Routine stündlich ab 8:00, Fallback icu); intervals.icu nur noch Gefühl, Gewicht, CTL/ATL. COROS-Gewicht = statische
Profilangabe, kein Verlauf → Gewicht bleibt icu. intervals.icu holt COROS-Wellness **mehrmals täglich, aber ohne festen Takt**
(9.10.: Nacht erst um 11:13 in icu, COROS-MCP hatte sie vor 8:50). `updated` in icu zeigt nur die *letzte* Änderung
(meist der finale Schrittstand nach Mitternacht) → taugt nicht, um den Sync-Zeitpunkt abzuleiten. HRV-Tageswert ist in beiden identisch.
**Anwenden:** Bei auffälliger HRV die Nachtkurve ansehen: **niedrig nur in den ersten 1–3h, danach normal** = Vorabend
(Alkohol, spätes Essen, späte Belastung) → nachfragen, nicht als Ermüdung werten. Durchgehend niedrig = echte
Ermüdung/Infekt. Zeitstempel: `timezone` in 15-min-Einheiten (4 = UTC+1, 8 = UTC+2). Schlafphasen nur als Trend.

### ⌚ COROS-Nächte sind erst nach dem zweiten Abruf verlässlich (1.11.2026)
Schläft Stefan nach dem ersten Aufwachen noch einmal ein, **korrigiert COROS die Nacht nachträglich** und zieht
die zweite Phase in die Hauptschlafphase. Am 1.11. stand um 7:02 noch 23:29–05:35 / 5h55 / Score 66 / HRV 42
(„Below normal"), um 7:26 dann 23:29–08:09 / 8h13 / Score 84 / HRV 48 („Normal") – aus einer scheinbar schlechten
Nacht wurde eine völlig normale.
**Anwenden:** Einen einzelnen Frühabruf nie als fertige Nacht lesen. Ein auffällig kurzes Schlaffenster mit früher
Wachzeit vor 6:00 und abgesenkter HRV ist zuerst ein Verdacht auf eine unfertige Messung, nicht auf schlechte
Erholung – nachfragen oder später erneut abrufen. Die Routine prüft das selbst: `--has-today` gibt Exit 0 erst,
wenn zwei Abrufe identische Werte liefern (`confirmed` in `data/coros_wellness.json`), vorher wird weiter geholt.

### 📐 Zeit-/Leistungsprognosen immer rechnen, nie pauschal übernehmen (7.11.2026)
Die Étape-Fahrzeit stand mit „7–8,5 h, davon 3,5–4 h bergauf" im Langfristplan – eine pauschale
Teilnehmer-Fahrzeit ohne Rechenweg. Aus Stefans Werten gerechnet verlangen 3,5–4 h für 4.850 Hm ~1.250 m/h
≈ 390W Steigleistung; realistisch sind ~5:55 h bergauf und 8,5–9 h gesamt. Derselbe Fehlertyp wie beim ersten
Wings-for-Life-Modell (3.11.) – Stefan hat beide bemerkt.
**Anwenden:** Jede Zeit-, Pace- oder Höhenmeter-Prognose wird **aus Stefans Zahlen gerechnet** (FTP, Gewicht +
~8 kg Systemgewicht, W/kg, Schwellenpace) und der **Rechenweg kommt mit in die Datei**, damit er nachprüfbar
ist. Faustformel Rad: VAM ≈ 322,6 × Steigleistung ÷ Systemgewicht (88 % der Leistung gehen in die Höhe).
Pauschalwerte aus Rennberichten, Veranstalterangaben oder „typische Finisher-Zeiten" sind Plausibilitätscheck,
nie die Quelle. Keine Prognose ohne Rechenweg in einen Plan schreiben.

---

## 6. Ausstattung & Setup

### Geräte
| Zweck | Gerät |
|---|---|
| Lauf | **COROS Pace 3** · Auto-Lap aus · 2 Paar Laufschuhe im Wechsel, je ~200 km (Stand 21.9.) |
| Rad outdoor | **S-Works Tarmac SL8** · Cybrei-Kurbel · **XCadey Spindle** = Referenz-Powermeter |
| Radcomputer | **COROS DURA** (kein Wahoo, der ELEMNT ROAM ist weg – **nie wieder vorschlagen**) |
| Rad indoor | **Canyon Aeroad ohne Powermeter und ohne Schaltung** auf **Tacx Flux S** → immer ERG |
| Indoor-App | **MyWhoosh** (seit 17.10.2026 – die Tacx-App ist zu oft abgebrochen, Stefan 18.10.) · Tacx-App nicht mehr vorschlagen · max. 4h am Stück · kein Laufband · ⚠️ **freie Fahrt ist dort nicht flach** (s. unten) |
| Kraft | 2 Kurzhanteln bis 10 kg · Widerstandsbänder (lang + Mini) · kein Kraftraum · **keine Klimmzugstange** (Outdoor-Stange im Winter raus, 29.11.2026) – alles zuhause |

### Indoor: ERG ist kein Einschränkungsgrund
Stefan fährt seit Jahren alle strukturierten Formate in ERG, **30/30er inklusive**. Keine Sonderregeln für
Indoor-Formate. KA bei 55 rpm geht in ERG. Vor Indoor-Qualität: 10min warmfahren + Spindown (Flux).

### ⛽ Fueling: Intensität wählt die Zeile, Dauer wählt die Spalte (Stefan, 8.11.2026)
Für die SwSp 4×15 in KW46 (1h45) stand erst 45g/h im Plan – zu niedrig. Fehler war die Dauer: aus
`coaching_science.md` 10.3 wurde „SwSp / MIT 60–90min" genommen, richtig ist „SwSp / MIT **lang** >90min"
= **70–90g/h, 2:1 Malto:Fructose**. Stefan hat das sofort erkannt – und danach zu Recht ergänzt, dass es
**nicht nur nach Zeit** gehen kann. Beide Achsen zählen, und die erste Fassung dieser Regel („immer nach der
echten Dauer") war einseitig.
**Anwenden – zwei Achsen, in dieser Reihenfolge:**
1. **Intensität** bestimmt die Zeilengruppe (LIT · KA · SwSp/MIT · HIT/VO2max · Rennen) und damit die
   **Verbrennungsrate pro Stunde**. Höhere Intensität = höherer Kohlenhydratanteil und mehr Gramm pro Stunde.
2. **Dauer** bestimmt innerhalb der Gruppe die Zeile und damit, **ob exogene Zufuhr überhaupt zählt**.
   Unter ~90min reicht das Glykogen, darüber entscheidet die Zufuhr über die letzten Intervalle.
Deshalb kommen gleiche g/h-Werte aus völlig verschiedenen Richtungen (LIT >180min und SwSp 60–90min stehen
beide bei 50–70g/h) und gleiche Gesamtmengen aus verschiedenen Raten – KW46: Di 75g/h × 1,75h ≈ 130g,
Sa 45g/h × 2,75h ≈ 125g.
**Rechenweg zum Gegenprüfen** (Stefans Zahlen, nicht Pauschalwerte): Arbeit in kJ = Ø Watt × Sekunden ÷ 1000 ·
metabolische Energie ≈ kJ ÷ 0,23 · KH-Anteil ≈ 70–80 % bei IF ≥ 0,78, ~45–55 % bei IF ≤ 0,62 ·
Gramm KH = kcal × 0,24. Di KW46: 227W × 6300s = 1.430 kJ → ~1.490 kcal → ~75 % KH → **~280g Bedarf**, davon
130g von außen. Sa KW46: 180W × 9900s = 1.782 kJ → ~1.850 kcal → ~48 % KH → ~220g Bedarf, davon 125g von außen.
Die Rate folgt dem Bedarf **pro Stunde** (Di ~160 g/h Verbrennung, Sa ~80 g/h), die Zufuhr deckt davon
grob die Hälfte – den Rest trägt das Glykogen.
**Ausnahme KA:** trotz ~91 % FTP bewusst nur 40–60g/h. Das ist eine Adaptationsentscheidung (AMPK-Reiz bei
niedrigem Glykogen, Burke 2011), kein Bedarfswert – die Tabelle mischt an dieser Stelle Absicht und Bedarf.
Ab 75g/h gehört eine zusätzliche Flasche reines Wasser in die Note. Stefans Darm trägt bis 110g/h (Sommer 2025),
nach oben ist Luft – **zu niedrig zu fuelen ist bei ihm der wahrscheinlichere Fehler.**
**Rechnung muss aufgehen – g/h × Dauer = Gesamtmenge = Flascheninhalt (Stefan, 1.12.2026):** Die Note
für HIT_EB KW49 (67min) sagte „70g/h → ~80g gesamt, 1 Flasche mit 40g Malto + 20g Fructose“ – das sind 60g.
Ursache: g/h und Gesamtmenge wurden korrekt aus 10.3 bestimmt, die Flasche aber **ungeprüft aus der
Tabelle 10.4 kopiert** (Zeile „HIT / VO2max“ = Standardflasche für ~60g/h). 10.4 sind Rezepte pro Flasche,
**keine Mengenvorgabe** – die Mischung wird immer **aus der Gesamtmenge abgeleitet**, nicht umgekehrt.
Vorgehen: 1. g/h aus 10.3 · 2. Gesamt = g/h × Dauer · 3. auf Flaschen (+ ggf. Gel) verteilen und die
Summe in die Note schreiben (`(= 60g)`, `(= 80g)`), damit Stefan nachrechnen kann. Über ~80g pro 500ml-Flasche
(16 %) lieber Gel dazu als Flasche überkonzentrieren. `fueling_check.py` prüft das seit 1.12. mit
(Befunde `gesamt` ±15 % und `flasche` ±10 % – Format `N Flaschen … je Xg Malto + Yg Fructose`, `1 Gel à Zg`).

**Maschinell abgesichert (8.11.2026, Stefans Wunsch):** `validate_plans.py` ruft `fueling_check.py` auf und
**blockiert den Commit (Exit 1)**, wenn eine ⛽-Angabe nicht zu Dauer + Intensität des geplanten ICU-Workouts
passt, ⛽ an einem Lauftag steht, ab 75g/h kein „Wasser" in Notiz oder ⛽-Note steht, oder an dem Tag kein
Rad-Workout geplant ist. **Format in der Notiz-Spalte:** `⛽ 75g/h → ~130g` – ohne `⛽ <Zahl>g/h` sieht der
Check nichts. **Bewusste Abweichung** (z.B. nüchtern über 90min): Begründung in Klammern **direkt** hinter
g/h – `⛽ 0g/h (nüchtern, FatMax)`. Eine Klammer weiter hinten (`→ ~130g (2:1 Malto:Fructose)`) zählt nicht.
Gruppe kommt aus dem Workout-**Namen** (LIT/Grundlage · KA · SwSp/MIT/Schwelle · HIT/VO2 · Rennen) – Rad-Workouts
deshalb immer mit einem dieser Kürzel benennen, sonst Befund „Gruppe nicht erkennbar". Ohne intervals.icu
(offline, Key fehlt) wird übersprungen, nicht blockiert – dann steht ein `[HINWEIS]` in der Ausgabe.

### ⚠️ Selbst gebaute Workouts müssen den Bibliotheksstandard halten (Stefan, 9.12.2026)

> „Es ist nicht akzeptabel, wenn du ein Workout selber baust statt dich aus der Bibliothek zu bedienen –
> dann muss das hieb- und stichfest sein. Das hatten wir mehrfach besprochen.“

Auslöser: HIT_EB 4×5 am 9.12. hatte als Warmup nur eine flache Rampe 50–80% FTP und ging direkt in das
erste 5-Minuten-Intervall à 110%. Stefan hat das **während des Warmups** selbst gemerkt. Jedes HIT_EB der
`.zwo`-Bibliothek hat Primer – ich hatte sie beim Handbau weggelassen, ohne die Bibliothek zu öffnen.

**Regel: Wird ein Workout nicht aus der Bibliothek genommen, vorher die nächstliegende `.zwo` öffnen und
die Struktur übernehmen.** Nicht aus dem Kopf bauen. Abweichungen nur bewusst und in der Beschreibung begründet.

**Warmup-Standard vor Qualität** (aus der Bibliothek abgelesen, nicht erfunden):

| | Struktur |
|---|---|
| **Rad HIT/VO2max** | Rampe → Primer **3min 60% · 3min 75% · 3min 90%** → **5min locker** → Intervalle (`HIT_EB_4x4`, `_4x6`) · Variante: 2×30s 90% + 2×60s 95% + 10min locker (`HIT_EB_5x3`) |
| **Lauf VO2max/Tempo** | 8–10min locker → **4×20s Steigerungen @118–122% Pace, 40s Pause** → 2min locker → Intervalle |
| **LIT / Longrun** | kein Primer nötig |

Begründung, die auch in die Workout-Beschreibung gehört: ohne Primer verbringt das erste Intervall seine
ersten 60–90 Sekunden damit, VO2 hochzufahren – diese Zeit fehlt oben. Das erste Intervall wird dann zum
Aufwärmen und fühlt sich härter an als Intervall 2 und 3, bei gleichen Watt.

**Gegenprobe vor dem Melden:** `get_planned_events` aufrufen und die Schrittliste gegen die Bibliotheks-`.zwo`
halten – nicht nur prüfen, ob überhaupt Schritte da sind.

**Mechanisch abgesichert (9.12.):** `validate_plans.py` prüft über `workout_check.py` alle noch nicht
absolvierten Workouts der Planwochen in intervals.icu und **blockiert**: Rad-Qualität (Spitze ≥ 85% FTP) ohne
Primer ≥ 85% + Erholung ≤ 60% vor dem ersten Intervall · Lauf-Qualität (≥ 2 Intervalle ≥ 97% Pace) mit
weniger als 3 Steigerungen davor. Bewusste Abweichung: `Warmup-Abweichung: <Grund>` in die Description –
dann läuft das Workout durch. Rückwirkend hätte der Check alle 8 fehlerhaften Workouts seit September
gefunden (25.9., 3./10./13./17./20.11., 4.12., 9.12.). Bibliothek: 47 von 50 Qualitäts-`.zwo` bestehen,
Ausnahmen `KA_1x10_SwSp_3x12`, `IE_SwSp-FatMax-nüchtern`, `5x12LC` – vor Einsatz prüfen.
**Nicht prüfbar:** ob ein Workout aus der Bibliothek stammt (intervals.icu speichert das nicht) – die
Regel „Eigenbau endet auf · Coach und steht im Index“ bleibt meine Disziplin.

### 🍬 Pre-Workout-Snack: Zucker ist nicht das Problem (allgemein, 9.12.2026)

Was einen Snack vor der Einheit problematisch macht, ist **Fett, Ballaststoffe,
Eiweiß und Volumen** – nicht Zucker. Süßigkeiten ohne Fett (z.B. Gummibärchen,
100 g = 77 g KH, 0 g Fett) sind faktisch ein kaubares Gel und als Snack
30–60 min vorher unproblematisch; **~40 g = ~30 g KH** trifft die Vorgabe. Die Sorge
vor dem Zuckereinbruch ist bekannt, der Effekt aber klein, vorübergehend und ohne
belegten Leistungsnachteil – 15 min Warmup erledigen ihn.

Gilt als Entwarnung auf Nachfrage, **nicht als Empfehlung**: Standard bleibt, was in
der ⛽-Note steht. Keine Gewohnheit daraus machen (Stefan, 9.12.: „das war nur eine
generelle Frage“).

### 🚴 LIT auf der Rolle = 60 % FTP – skaliert mit der FTP (Stefan, 1.11. / 9.12.2026)
**Anwenden:** LIT auf der Rolle mit **60 % FTP** planen (bei FTP 310 = **186W**), im Workout als `power_pct: 60`,
nicht mit den 55 % der `.zwo`-Bibliothek (dort unverändert – bei Verwendung über `workout_steps` auf 60 % setzen oder
die Load-Abweichung im Plan benennen). Im Namen den aktuellen Wattwert nennen. Driftet die HF auf langen Einheiten
über 150 oder sind die Beine schwer: 55 % (170W).
**Warum:** Stefan fuhr LIT faktisch bei 59–62 % (176–186W bei FTP 300, HF Ø 131–138); mit 55 % rechnete intervals.icu
~18 % zu wenig Load (Sa 2h30: Soll 76 vs. real 91). Prozent statt fester Watt, weil die LIT-Intensität mit der
Leistungsfähigkeit wächst (Stefan, 9.12.: „%-FTP macht viel mehr Sinn“). Nach dem FTP-Update 29.11. stand
zwischenzeitlich „180W fest / 58 %“ in `profil.md` und „60 % = 180W“ hier – beides abgelöst.

### 🥶 Lange Einheiten im Winter auf die Rolle – draußen ist bei Kälte nach ~1h45 Schluss (6.12.2026)
Sa 5.12. stand LIT 3h30 auf der Rolle im Plan, Stefan fuhr stattdessen draußen und war nach **1h44 / 47 km** fertig
(„mir ist soooo kalt") – 106 min und 47 TSS unter Plan. Die Intensität war sauber (IF 0,64, HF Ø 149), der Abbruch
war richtig. Es ist keine Disziplinfrage, sondern eine Temperaturgrenze.
**Anwenden:** Von November bis Februar ist die Rolle der Standard – **alle** Radeinheiten, auch die langen am
Wochenende (Stefan, 6.12.2026: „das war eh die letzte Ausfahrt wsl dieses Jahr, Standard ist wieder drinnen").
Outdoor nur, wenn Stefan es selbst ansagt – dann mit **max. ~1h45** rechnen und die Woche nicht auf die geplante
Länge der Einheit bauen. Nicht nachholen: nach einer harten Woche kommt der fehlende Umfang der Erholung
zugute. Nebenbefund: draußen liegen 20–25 % der Zeit in Z4 (Anstiege, Wind) – bei einer LIT-Fahrt draußen ist das
normal und **kein** Sweetspot-Drift.

**Kein Warm-up bei LIT (Stefan, 16.11.2026):** LIT-Radeinheiten – egal ob 1h oder lang – ohne Warm-up-/Cooldown-Rampe
planen, **direkt mit 60 % FTP einsteigen** (ein einziger Steady-Schritt). Warm-up nur vor Qualität (SwSp/HIT/Test).
Gilt auch für schon geplante, noch nicht gefahrene Einheiten – das „nicht anpassen" vom 16.11. bezog sich nur auf die Einheit
des Tages (Stefan, 16.11.). Umgesetzt KW47 Sa LIT 3h.

### Zwei Radleistungsquellen – nie gegeneinander rechnen
Outdoor = Tarmac + XCadey · Indoor = Aeroad auf Tacx (Rollenleistung). Realistisch 5–15% Versatz
(Antriebsstrang, Rollen-Toleranz ±3%, Sitzposition). Fortschritt immer Quelle gegen sich selbst.
**FTP 310W seit 29.11.2026** (Test KW48: 10min 331W gemessen, aber unterpaced → Modellwert 310W, oberes Ende des Erwartungsbereichs 303–310W, Stefans Wahl; Bestätigung im Test KW05/27 mit 10min ≥ 344W). **Offset Rolle ÷ XCadey = 1,00 –
Frage geschlossen (29.11.2026):** über 1/2/3/5/10/20min und über alle Segmente desselben Tests liegen die beiden
Dateien innerhalb ±0,6 % (Gesamt-Ø 214,0 vs. 213,3W). Nur unter 150W liest die Rolle ~5 % höher, ab 180W ≤1,5 %.
→ Indoor-Zielwatt = XCadey-Zielwatt, keine Umrechnung, keine Doppelkorridore, **keine Parallelaufzeichnung mehr
bei Tests** (eine Datei = keine Doppelzählung). Nie ganz ohne Wattvorgabe planen.

### 🎮 MyWhoosh: freie Fahrt simuliert Gelände – Handhabungsproblem, kein Messfehler (Stefan, 29.11.2026)
Anders als bei anderen Plattformen ist eine `freeride`-Strecke in MyWhoosh **nicht eben**: die Rolle simuliert das
Streckenprofil, der Widerstand folgt dem Gang, und Stefan musste im Test schalten, obwohl er konstante Watt treten
wollte. Belegt (29.11.): 53 Hm über die Einheit, max. ±1,1 % Steigung, im 10min-Versuch erste Hälfte −5,2 m / zweite
+5,4 m, Geschwindigkeit 36,7–45,7 km/h, Kadenz im 3min-Versuch 93 → 107.
**⚠️ Was es NICHT ist:** Der Coach hat daraus „−20W / +20W" gerechnet und das Gelände zur Teilursache des
Leistungsverlaufs gemacht. Stefan hat sofort widersprochen und hat recht: **Widerstand ist nicht Leistung.** Die Watt
misst der XCadey am Antrieb; wer gleich viel treten will, tritt gleich viel, bergauf wie bergab – er schaltet eben.
Das Gelände erklärt das Pacing nicht (das war Stefans bewusste Entscheidung nach dem 3min-Abbruch) und verfälscht
keinen Messwert. **Generell:** aus einer Korrelation zwischen Streckenprofil und Leistungsverlauf keine Ursache
machen, und Widerstandsgrößen nie in „verlorene Watt" umrechnen.
**Anwenden:** Für jeden Test (und jede Einheit, in der ein exakter Wattwert gemessen werden soll) eine **flache
Strecke** wählen und das in Zeile 1 der Description nennen. Bei strukturierten ERG-Einheiten ist es irrelevant –
dort regelt die Rolle. Offen: ob und wie MyWhoosh eine flache Strecke anbietet (Abschnitt 8).

### 🔬 Ein durch Ausführungsfehler verdorbener Test wird gerechnet, nicht verworfen (Stefan, 29.11.2026)
Der Grundsatz „FTP-Update nur nach formalem Test" blieb bei einem dritten Fall ohne Antwort: der Test **ist**
gefahren, aber ein **belegter Ausführungsfehler** (Pacing, Abbruch) macht den Rohwert zur unteren Schranke.
Der Coach wollte deshalb nachtesten; Stefan wollte das nicht („ich brauche den Wert nicht bestätigt, es war ein
reines Pacing-Problem") und gab die Zahl frei: „setze, was du für richtig hältst".
**Anwenden:** In diesem Fall **nicht** nachtesten vorschlagen und **nicht** den alten Wert behalten, sondern
(1) den Erwartungsbereich aus mindestens **zwei unabhängigen Rechenwegen** bestimmen (CP/W' aus einem sauberen
All-Out, Endspurt-/Teilintervall-Logik, historischer Quercheck mit Geräte-Offset), (2) Vorschlag ist die **Mitte** – eine zu hohe FTP kostet im HIT-Block abgebrochene Intervalle, eine zu tiefe nur
2 % Reiz. **Stefan entscheidet die Zahl** und nimmt dabei die Motivation ausdrücklich als Argument mit (29.11.:
„bisschen hoch, aber gerne auf 310, auch für die Motivation – das bestätigt sich beim nächsten Test"). Dann das
obere Ende setzen und **einen Kontrollpunkt definieren**, an dem es ohne Test korrigiert wird (brechen die ersten
Einheiten des Blocks mit den neuen Zielwerten weg → eine Stufe zurück),
(3) gegen die Trainingsevidenz plausibilisieren (welche SwSp-/Schwellenwatt liefen bei welchem RPE), (4) den Wert
als **Modellwert** kennzeichnen und den Bestätigungstest + Zielwert (10min = FTP ÷ 0,90) in `fortschritt.md` schreiben.
Rohwert und Modellwert immer beide dokumentieren. Nie als „gemessen" ausgeben.

### 🔬 FTP-Test-Setup (entschieden, Stefan 24.9.2026)
**Tarmac mit XCadey auf den Flux.** Aufzeichnung parallel: **XCadey → COROS DURA** (maßgeblich) und
**Rolle → Tacx-App**. **Kein ERG-Modus** (Ausbelastung unmöglich) – Level-/Standardmodus, geschaltet wird am
Tarmac. Ergebnis aus einer Einheit:
- **FTP = XCadey-10min-Ø × 0,90** (Sentiero 3+10min)
- **Offset-Faktor = Tacx ÷ XCadey** – aus den All-Outs und zusätzlich aus den Stufen des progressiven
  Warmfahrens (zeigt, ob der Versatz mit der Intensität schwankt). Gilt dann für die Aeroad-Einheiten.
- **Protokoll (Stand 30.9.):** 20min Stufen 50/60/70/80% · 3min locker · 3min All-Out · **10min Pause** · 10min All-Out · 10min aus (~58min). Alle Wintertests identisch – Details `modules/ftp-test.md`.
- **Nur noch eine Datei aufzeichnen (ab 29.11.2026):** DURA/XCadey. Der Offset ist bestätigt, die zweite Datei
  bringt nichts und verdoppelt die Load (29.11.: ATL 42,3 → 54,2 statt 45,7). Liegt doch eine zweite Datei vor:
  in intervals.icu löschen oder von der Belastungsrechnung ausnehmen (Häkchen „Exclude from fitness/Not on
  fitness chart" in der Aktivität).
  **Dass die beiden Dateien gleiche Watt zeigen, macht es nicht harmlos** (Stefans Einwand 29.11.): intervals.icu
  zählt die TSS **beider** Aktivitäten, 66 + 66 = 132. Betroffen sind CTL, ATL, TSB, ACWR, die Readiness-Muster
  und die Rampenrechnung der Folgewoche – nicht die Wattwerte. Die Gleichheit der Dateien ist genau der Grund,
  warum die zweite weg kann, nicht der Grund, warum sie bleiben darf. Beim nächsten Fall einmal klar sagen und
  dann nicht nachfassen.
- **🎯 Test-Pacing gehört in die Workout-Description (29.11.2026):** Beide Wintertests scheiterten am Pacing, nicht
  an der Form – KW40 die 10min nach 2:01 abgebrochen, KW48 die 3min nach 2:14 (Start 468–484W ≈ 160 % FTP) und
  die 10min zu konservativ (min 1–8 310–328W, letzte 2min 390W, HF erst ab min 7 auf LTHR). Ein All-Out ohne Zahl
  im Kopf wird bei Stefan entweder überpaced oder verschenkt. **Anwenden:** In Zeile 1 der Description absolute
  Startwatt + Checkpoint nennen (3min: „Start 440W, 1. Minute nicht über 450" · 10min: „min 1–2 X W, min 3–7
  X+5W, ab min 8 alles – HF ab min 4 bei 180+"), die Zielwerte aus dem letzten Test rechnen und im Output nennen.
  Nie nur „All-Out" in die Description schreiben.
- Danach neue FTP setzen in **intervals.icu, COROS DURA (outdoor) und MyWhoosh (indoor)** – Stefan macht das selbst (KW40: 300W überall gesetzt, 1.10.2026).

### Workout-Zustellung (verifiziert 21.9.2026 – Indoor-Teil seit 18.10. offen)
**Seit 17.10.2026 fährt Stefan indoor mit MyWhoosh** – der geplante Sa-Workout kam dort als „MyWhoosh – LIT 2h15 – Grundlage“ an, der Weg intervals.icu → MyWhoosh funktioniert also. Die Tacx-Regeln unten (Emojis, Zeile 1) gelten vorsichtshalber weiter, bis klar ist, was MyWhoosh anzeigt. Für Stefan „eigentlich egal“ – nicht ausführlich nachfragen.
intervals.icu → **Garmin Connect → Tacx-App** (Schritte, Balkengrafik, Startknopf kommen an) und
intervals.icu → **COROS** (Pace 3, DURA). Regeln daraus:
1. **Keine Emojis in intervals.icu-Workoutnamen** (Tacx zeigt `������`). Umlaute, `×`, `–` gehen.
   Emojis nur in `planung/kw*.md`.
2. **Nur Zeile 1 der Description kommt in der Tacx-App an** → dort steht die Steueranweisung.
3. **Absolute Watt in Zeile 1**, kurz, ohne Erklärbär.
4. **Workout mit `freeride`-Schritten → Tacx-App fährt das ganze Workout ohne ERG** (getestet 30.9.2026,
   2:30-min-Testworkout): Stufen werden angezeigt, geregelt wird nicht, die Watt folgen dem Gang. Passt für
   den FTP-Test. Normale Workouts ohne freie Schritte laufen weiter in ERG.

### intervals.icu-Workouts: Fallen
- **`workout_steps` kann keine Leistungskorridore** – `power_pct_low/high` wird zu einem festen Wert
  (verifiziert: 56–68% → 55%). **Korridor ist Standard, überall** (Stefan, 21.9.2026) → dafür die
  **Description-Route** (`- 70m 52-69%`). `workout_doc` bleibt dann leer, bis Stefan das Workout **einmal in
  intervals.icu öffnet** – Hinweis dazu in die Beschreibung.
- **`workout_steps`** rundet auf ganze Minuten (20s → weg, 30/45s → 60s) → nur für Einheiten ohne Schritte <1min.
- **Strides/Antritte** über die Description-Route (`- 20s 120% Pace` gültig). Nie auf 60s strecken.
- **Distanzen:** `m` heißt in intervals.icu **Minuten** → Distanz immer in km (`0.4km`) bzw. `distance_m`.
  Freitext nie mit `- ` beginnen (wird als Schritt geparst) → `·` benutzen.
- **Wiederholungsblock (`6x`): Leerzeile VOR dem `6x` und NACH dem letzten Schritt des Blocks – aber
  **keine** zwischen `6x` und seinem ersten Schritt.** Beide Fehler brechen den Block, auf unterschiedliche Weise:
  fehlt die Leerzeile davor, hängt intervals.icu das `6x` als Text an den vorherigen Schritt (KW42 Mi
  Steigerungen, 11.10.2026); steht eine Leerzeile dahinter, findet der Block seine Schritte nicht und es kommt
  **genau ein** Intervall an (KW45 Di SwSp 3×15, 1.11.2026 – Stefan hat es in icu gemerkt). Richtig:
  `\n\n3x\n- 15m 88-91%\n- 5m 55%\n\n`.
  **Verifikation geht bei der Description-Route nicht** – `workout_doc` bleibt leer, bis Stefan das Workout
  öffnet, `reps` ist also nicht prüfbar. Deshalb: **Intervall-Workouts bevorzugt über `workout_steps` mit
  `reps`** anlegen (Struktur sofort per API prüfbar, Balken auf Uhr/App, ICU rechnet die Load selbst). Indoor
  ist der Korridor-Verlust egal (ERG hält ohnehin einen festen Wert) – die Description-Route bleibt für
  **Outdoor**-Einheiten mit echtem Wattkorridor und für Schritte < 1 min.
- `pace_pct` = % der Schwellen*geschwindigkeit*, **388 s/km (6:28) = 100%**: 75–87% = 8:40–7:25 (Easy),
  105% = 6:10, 119% = 5:25.
- Nach jedem Anlegen `get_planned_events` prüfen (`workout_doc.steps`, `moving_time`), bevor „fertig" gemeldet wird.
- Rad-Bibliothek: `.zwo` nur für `type: "Ride"`; Dateinamen exakt aus `planung/workout_index.md`.

### 📊 Dashboard-Filter: Recall vor Präzision (Stefan, 7.12.2026)

> „Lieber ist ein Intervalllauf drin, als andere nicht drin sag ich."

Gilt für jeden Chart-Filter, der Einheiten auswählt. Ein fehlender Easy-Lauf
kostet einen echten Datenpunkt; eine durchgerutschte Qualitätseinheit kostet
nur Rauschen. Also im Zweifel aufnehmen.

Dazu: **Schwellen nie absolut, immer relativ oder abgeleitet.** Stefans Einwand
am 7.12. zu einem geplanten „raus ab 4 min über HF 175": *„nicht dass die
Longruns dann wieder rausfallen, wenn wir sie hinten raus länger machen."*
Richtig – absolute Minutenwerte skalieren nicht mit der wachsenden Dauer.
Im HF160-Chart deshalb: Anteil der Laufzeit (30%), und die HF-Grenze als
`LTHR − 10`, damit sie nach dem 5km-Test KW05/27 automatisch mitwandert.

Fundsache aus der gleichen Analyse: im HF160-Chart filtert in Wahrheit die
Regel „mind. 180 s im Band 157–163". In einer harten Einheit kommen die nicht
zusammen – die HF durchfährt das Band und bleibt drüber. Jede
Qualitätseinheit der letzten 6 Monate (14–89% über HF 175) lieferte schon
deshalb keinen Wert. Vor dem Bau eines Filters erst prüfen, was die
vorhandene Logik ohnehin schon aussortiert.

---

## 7. Erledigte Rahmenentscheidungen – nicht erneut aufmachen

| Thema | Stand |
|---|---|
| **Events** | **Hauptevent 2027: L'Étape du Tour, So 11.7.2027** (Cluses → Les Saisies, 154 km / ~4.850 Hm), angemeldet (Stefan, 23.10.2026). **Wings for Life World Run München, So 9.5.2027 (KW18)** als B-Event Laufen, **angemeldet** (Stefan, 5.11.2026), Ziel Halbmarathon 21,1 km – kein Rad-Taper, nur Mini-Taper im Laufen. Ötztaler 2027 nur Verlosung – erst einplanen, wenn Stefan gezogen wird. Details nur in `athlete/profil.md` → Event-Kalender. **Neues Event immer auch in `generate.py` → `RACE_EVENTS` eintragen** (Countdown-Kachel oben im Dashboard; ohne Eintrag bleibt sie leer – 23.10.2026 vergessen, Stefan hat es bemerkt). Lauf-Benchmarks bleiben eigene Zeitläufe auf Standardstrecke. |
| **Kraft** | 2× Kraft A/B mit Oberkörper-Schwerpunkt (28.9.2026, s. Abschnitt 2) · **kein Lauf-ABC** (Stefan, 28.9.2026: gefällt ihm nicht – nicht wieder vorschlagen) · KA auf der Rolle bleibt der Kraftreiz fürs Rad |
| **Laufschuhe** | zwei Paar, reichlich Reserve – nicht ungefragt ansprechen |
| **Vitamin D** | Messung von Stefan verneint – erledigt |
| **Infekt-Muster** | keins erkennbar → nur strukturelle Prävention (Entlastungswochen, HRV-Gate, Reise-/Schlafregel, Fueling, Alkohol), Protokoll in `planung/langfristplan.md` |
| **Wade/Nacken** | beschwerdefrei ist der Standard (28.9.2026, s. Abschnitt 2) · kein Wellness-Feld · Stefan meldet sich selbst · keine Abbruchregeln in Plänen |
| **Rad:Lauf-Split** | dynamisch: Okt 70:30 → Nov 65:35 → ab Dez 60:40. Argument, das gezogen hat: die 7. Radstunde bringt fast nichts, die 3,5. Laufstunde entscheidet über sub-60 · **2027 (Stefan, 23.10.2026):** Laufen bleibt trotz Étape ein eigenes Entwicklungsziel („Spaß am Laufen“) – KW10–17 ~65:35 mit 3 Läufen, erst ab der Spezifik KW18 auf ~75:25 mit 2–3 Läufen und 1 Qualität. Nicht ab März auf „Erhalt“ zurückfahren |
| **HF-160-Check** | gestrichen (Stefan, 26.10.2026) – das Dashboard-Chart „Pace bei HF 160“ wertet jeden Easy-Lauf aus, viele Punkte schlagen einen Einzeltest. Echte Lauf-Tests = 5km (KW05) und 10km (KW09) all-out am Wochenende. Nicht wieder als eigene Einheit einplanen |
| **Rampe** | Ausgangslage ~3,2h/Woche → 9–10h. Die Rampe (+10–15%/Woche, jede 4. Woche −45%) ist wichtiger als der Zielwert |

---

## 8. Offene Punkte (nur hier führen)

- **🎮 Flache Strecke in MyWhoosh – Frage an Stefan (29.11.2026):** Für Tests und alle Einheiten mit exaktem
  Wattziel braucht es eine ebene Strecke (die freie Fahrt simuliert das Profil, s. Abschnitt 6). Offen: bietet
  MyWhoosh eine flache Route oder einen Modus ohne Geländesimulation? Vor dem Test KW05/27 klären und in die
  Description schreiben. **Nicht selbst entscheiden** – Ausstattungsfrage (Abschnitt 5).
- **🔬 Nachtest KW49 erledigt – Stefan will nicht (29.11.2026):** Vorschlag war, nur die 10min am Sa 5.12. zu
  wiederholen. Stefan: nein, nächste Woche kein Test mehr; FTP als Modellwert setzen und im nächsten Test
  bestätigen. Umgesetzt mit **310W** (Coach-Vorschlag war 305W, Stefan wollte das obere Ende). Nicht wieder aufmachen – die Bestätigung läuft über den Test KW05/27 (So 7.2.).
- **ERG + Korridor:** Hält die Rolle bei einem Wattbereich den Mittelwert oder rampt sie über das Intervall
  hoch? Stefan schaut bei der ersten ERG-Einheit aufs Display. Rampt sie → Indoor-Einheiten auf feste Zielwerte,
  outdoor bleibt Korridor.
