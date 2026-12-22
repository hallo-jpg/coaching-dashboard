# Coaching-Akte – Logs & Notizen

*Letzte Aktualisierung: 22. Dezember 2026*

---

## 22. Dezember 2026 – KW52 Di: Ruhetag statt Rad-HIT

Stefan seit dem Wochenende körperlich erschöpft (nicht krank, nicht nur die Beine), Mo sehr stressig, Kraft O ausgefallen.
Readiness 73, HRV 45, TSB −16. HIT_EB 4×6 entfällt ersatzlos statt verschoben (Ausnahme von R-3.2: keine zwei Qualitäten in
drei Tagen bei Erschöpfung, 4×6 saß in KW51). Rest unverändert auf Stefans Wunsch, Lauf-VO2max 4×4 bleibt am Fr. Plan 427 → ~340 TSS.

## 21. Dezember 2026 – Kraft-Beschreibungen neu formatiert (R-6.16)

Stefan: Kraft-Workouts in intervals.icu schlecht lesbar. Ursache: intervals.icu rendert Markdown, einfache
Zeilenumbrüche fallen weg. Neues Format getestet an Kraft O (Mo), Kraft L (Mi), Plyo-Block (So) – abgenommen →
R-6.16, Skill Kraft-Abschnitt. Hevy/COROS als Weg geprüft und zurückgestellt (H-6.16). **Ablauf dauerhaft umgestellt**
(Stefan: „hab es bisher schon immer so gemacht und nie paarweise“): Übung für Übung statt Paare, 60 s Pause (bis 90 s
bei Grundübungen) → `athlete/profil.md` → Krafttraining, Übungslisten 1.–n. statt a/b. KW52 schon so angelegt; ab KW53
noch keine Kraft-Einheiten in intervals.icu.

## 20. Dezember 2026 – KW51 Retro + KW52 geplant

**KW51 Retro:** 🟢 Kern 3/3 · Lauf 19,9 km (+3 %) · Kadenz Easy 174 · Kraft 1/2 (Kraft L ausgelassen, Zeit) · HIT 4×6
@ 340W 4/4 ohne Abfall (RPE 8), Lauf 4×800 gehalten (I1 22 s zu schnell, RPE 8, Bahn) – beide Qualitäten mit Reserve.
TSS 433 / 414.
**KW52 (Stefan 20.12.: Mo abends · Di · Mi nur morgens · Do ~2h, „egal“ → Ruhetag · Fr bis 3h morgens · Sa max. 3h ·
So ~1,5h vormittags, keine Bahn):** Mo LIT 1h + Kraft O · Di HIT_EB 4×6 @ 341W, Pause 3 statt 4min (3×6 zählt) ·
Mi Easy 35min + Kraft L früh · Do Ruhetag · Fr Lauf-VO2max 4×4min @ 5:37–5:52 vormittags (auf Zeit, weil keine Bahn) ·
Sa LIT 3h · So Plyo + Longrun 58min. ~427 TSS, flach auf 433 (4. Belastungswoche, Urlaub = Entlastung). Lauf ~20,5 km
(Grenze 21,9). **R-8.4 geklärt** (Coach-Ruling, kein Einwand): R-1.13 gilt vor der Arbeit, am Feiertag ist Qualität
vormittags mit Frühstück 2–2,5h vorher ok → in R-1.13 ergänzt. Stub KW02 angelegt.

## 17. Dezember 2026 – KW51 Fr: 4×800m statt 4×4min

Stefan läuft Fr mit einem Kumpel → Lauf-Qualität als 4×800m (4:30–4:42 = 5:37–5:52/km, Zone für ~4,5-min-Intervalle,
R-1.6), Trabpause 400m, Distanz über `distance_m`. Gleicher Reiz, ~18 statt 16 min im Zielbereich, 7,0 km (Woche
~19,7, Grenze 21,2). Load 71 statt 65 → KW51 ~414. Altes 4×4 in intervals.icu gelöscht.

## 15. Dezember 2026 – Bugfix: Cooldown-Rampe lief aufwärts

Stefan: der Cooldown der HIT 4×6 stieg an statt abzufallen. Ursache im intervals-MCP (`intervals-mcp/server.js`,
`buildZwo` + `generate_zwo`): intervals.icu liest beim `<Cooldown>` `PowerLow` als Start und `PowerHigh` als Ende –
der Server schrieb es vertauscht, und `buildZwo` ignorierte zudem `power_pct_low/high` (Defaults 40→55). Gefixt und
gegen intervals.icu geprüft (55 → 45 % kommt absteigend an). Keine weiteren geplanten Workouts betroffen. Wirkt nach
Neustart des MCP-Servers.

## 13. Dezember 2026 – KW51 geplant · KW50 Retro

**KW50 Retro:** 🟢 Kern 3/3 · Lauf 19,3 km (+14 %, Grenze 18,6 – Longrun 8,1 statt 7,4 km) · Kadenz Easy 170 · Kraft 2/2 ·
HIT 4×5 @ 340W 4/4 ohne Abfall, Lauf 5×3 5/5 @ 5:27–5:37 – beide Qualitäten mit Reserve.
**KW51 (Stefan 13.12.: Di abends ok · Mi Weihnachtsfeier → Ruhetag · Fr nach der Arbeit · Sa 3h · So früh):**
Di HIT_EB 4×6 @ 341W (Pause 4min, 3×6 zählt) · Fr Lauf 4×4 @ 5:37–5:52 · Sa LIT 2h45 · So Plyo-Start + Longrun 54min
+ Kraft L. ~408 TSS (+9 % auf 374 Ist, daher 2h45 statt 3h). Lauf 19,5 km bewusst flach, weil die Plyometrie startet
(R-2.4).

## 10. Dezember 2026 – Wissensstruktur abgeschlossen

**Was jetzt gilt:** Jede Regel steht genau einmal in `COACH_MEMORY.md` (`R-x.y`), Geschichte und alte Werte in
`COACH_MEMORY_HINTERGRUND.md` (`H-x.y`), Kennzahlen nur in `athlete/profil.md` → Kennzahlen, CLAUDE.md ist Wegweiser
mit Zuständigkeitskarte und Tabelle „Kennzahlen – wo sie stehen“, der Check-in-Ablauf steht in
`planung/checkins/ROUTINE.md` (Routine-Prompt seit 10.12. nur noch „Repo vorbereiten → ROUTINE.md befolgen“).
`consistency_check.py` prüft Kennzahlen, abgeleitete Watt-/Pace-Werte, abgelöste Begriffe und Verweise – blockiert
Commits (Hook), läuft in `validate_plans.py` und in CI. Nachweis: jede alte Aussage hat ein Ziel; Stichprobe 10 Regeln
alt gegen neu ohne Verlust (`docs/superpowers/plans/2026-12-09-wissensstruktur-stichprobe.md`).
**Nachschärfungen nach dem Eintrag unten (gleicher Tag):**
- Lauf-Steuerung (R-1.6): bis zum 5-km-Test KW05/27 Easy, Longrun und gleichmäßige Abschnitte nach HF, kurze
  Intervalle weiter Pace aus der Zone; **ab dem Test** zügige Abschnitte wieder Pace führend mit HF als Deckel, Easy
  und Longrun-Grundteil dauerhaft nach HF (Stefan: „Okay, das klingt sinnvoll“).
- Kraft (R-2.4): L und O mindestens 24 h auseinander (Folgetag ok); Kraft L am So auch am Longrun-Tag, später am Tag;
  Plyometrie am Longrun-Tag **vor** dem Longrun (Coach-Ruling).
- KW50 So Longrun nach HF neu angelegt (≤165 / 166–174 / bis ~180); Easy-Workouts ohne „Kadenz 170“ im Namen.
**Kraft-Lage flexibel** (Stefan: „wir können Kraft flexibel legen oder da wo es Sinn macht … das machen wir in der
Planung“): keine festen Lage-Verbote mehr, der Coach schlägt vor, Stefan verschiebt; die Erfahrungen (Nachmittagslauf,
3h LIT) bleiben Hinweise (R-2.4). Damit erledigt: Mo „Easy + Kraft O“ und KW1 Sa „LIT 2h30 + Kraft O“.
**Offen für die Planung von KW52 (R-8.4):** Fr Lauf-VO2max morgens vs. R-1.13 (Feiertag).


## 10. Dezember 2026 – Stefans Entscheidungen zur Wissensstruktur

**Anlass:** Offene Punkte aus dem Umbau der Wissensstruktur. Stefan: „Gerne alles Updates ja“.
1. **Kraft L/O:** „egal, 24h sind auch okay“ → L und O dürfen 24 h auseinander liegen, die ≥48h-Regel entfällt (R-2.4).
   Übrige Lage-Regeln bleiben (nicht an Lauftage, nie nach langen Einheiten, Kraft L nicht vor Qualität, Plyo frisch).
2. **Kadenz:** „kadenz 170 immer das Ziel aber nicht mehr Hauptgrund“ → Kennzahl `kadenz_ziel` 165–170 → **~170**;
   läuft automatisch, im Blick behalten, aber kein Hauptthema eines Laufs mehr (R-2.2).
3. **Easy und Schwelle:** „Easy Tempo wie es sinnvoll ist. Das Ding ist ja die Schwelle stimmt aktuell nicht und ich
   laufe easy eher nach HF Cap 165“ → Easy nach HF ≤ 165, Pace ergibt sich, Band 84–91 % nur fürs km-Budget (R-3.5);
   bis zum 5-km-Test KW05/27 Paces nur Orientierung, Lauf über HF, Schwellenpace 6:28 bleibt bis zum Test (R-1.6).
4. **Saison- und Langfristplan aktualisiert** (ohne Struktur-, Block- oder TSS-Änderung): FTP-Stand (Baseline 300W,
   310W seit 29.11.), FTP-Test KW05/27 statt KW01 (Urlaub), Kadenz- und Easy-Zeilen, abgelaufene Fenster („bis KW44
   Kadenz-Easy“, „max. 1×/Woche bis KW47“) entfernt, Wings for Life 9.5.2027 in die Event-Liste, MyWhoosh statt
   Tacx-App, Zustellung wie R-6.12, Testaufbau nur DURA-Datei + Offset 1,00, Winter indoor (R-6.7), 305W (4iiii) und
   „Split Squat“ aus dem Langfristplan.
5. **MyWhoosh:** „ja tut es und dann zählt die reale Strecke“ → `freeride` schaltet ERG ab, dann zählt das
   Streckenprofil (R-6.12) → FTP-Test auf flacher Strecke; „ja bestimmt“ → konkrete Strecke vor KW05/27 auswählen
   (R-8.1 bleibt offen). **Indoor-Zielwert:** „leicht oberhalb der Mitte ist gut“ → fester Wert leicht oberhalb der
   Mitte des Zielbereichs, z.B. HIT_EB ~110 % (R-7.10, R-6.13); welchen Wert MyWhoosh aus einem Bereich hält, ist
   ungeklärt – deshalb immer ein fester Wert über `workout_steps` (R-6.12).
Alte Wortlaute: `COACH_MEMORY_HINTERGRUND.md` H-1.6, H-2.2, H-2.4, H-3.5, H-6.12, H-7.10, H-8.1 („überholt 10.12.2026“).


## 9. Dezember 2026 – LIT auf der Rolle = 60 % FTP

**Anlass:** Beim Design der Wissensstruktur fiel ein Widerspruch auf: `COACH_MEMORY` „60 % FTP = 180W“ (stimmte bei
FTP 300), `profil.md` seit dem FTP-Update „180W fest, empirisch, 58 %“. **Stefan:** „%-FTP macht doch viel mehr Sinn“ –
entschieden: **60 % FTP**, bei 310W = 186W; HF > 150 auf langen Einheiten → 55 % (170W).
**Umgesetzt:** Do 10.12. LIT bis 2h neu angelegt (60 %, Load 72 statt 67, Fueling-Note neu), alte Events gelöscht ·
`kw50.md` Do + Total ~374 · `kw52.md` Mo, `kw1.md` Do auf 186W · `profil.md` Zielwatt-Tabelle · COACH_MEMORY 6 ersetzt.

## 8. Dezember 2026 – 5-km-Test KW05/27: Szenarien + Stefans Ziel

Prognose aus Stefans Zahlen (Rechenweg): Riegel aus 1,5 km (8:10) → 29:14 · aus VO2max-3min (~5:30, 92–94 %) →
29:15–29:55 · aus Schwellenläufen (~6:05–6:10 ×104 %) → ~29:30 · aus 10 km Sept. → 31:14 (veraltet, Untergrenze).
Bis Februar +1–3 %. **Best 28:15–28:45 · realistisch 29:00–29:45 (~29:20) · Worst 30:30–31:15.**
**Stefans Ziel: unter 28:15** (≤ 5:39/km). Nicht kleinrechnen (Seelauf-Lehre) – mit Entscheidungspunkt absichern:
km 1 ≤ 5:45, Halbzeit 2,5 km entscheidet (HF ≤ 185 und kontrolliert → auf 5:35 gehen, sonst 5:42 halten).

## 8. Dezember 2026 – KW50 zweite Umplanung: Sa Ruhetag, Longrun So, LIT Do

Stefan: Sa zu stressig für den Longrun → Sa Ruhetag. Longrun (wieder progressiv, 2 Tage nach dem Lauf-VO2max)
+ Kraft L So nachmittags = Kern-WE-Einheit. Die 3h15 Rolle entfällt, Ersatz **Do LIT 45min–2h** (Stefans Vorschlag,
passt: LIT-Rad am Vortag kostet die Lauf-Qualität nichts). Verlorene ~70–100 TSS nicht kompensiert (Regel), die lange
Radeinheit kommt KW51 zurück. ~365 TSS · Lauf 17,7 km.

## 7. Dezember 2026 – KW50 Ad-hoc: lange Einheit Sa → So, Ruhetag Mo ↔ Do

Stefan: Sa geht die lange Radeinheit vermutlich nicht, So schon; Sa evtl. später Nachmittag eine Einheit, unsicher.
„Soll ich heute etwas machen?" → Readiness 84 🟢 (HRV 49, RHR 57, Schlaf 8,5h) – der Grund für den Mo-Ruhetag
(Schlafdefizit) ist weg. **Umbau (Stefan ok):** Mo LIT 1h + Kraft O (vom Do) · Do Ruhetag (direkt vor Lauf-VO2max) ·
Sa Longrun 52min **locker** + Kraft L, nur falls es klappt (fällt er aus: ersatzlos, Kraft L So) · So LIT 3h15 Rolle
nachmittags 🎯. Die lange Einheit nicht auf heute vorgezogen – 3h15 an einem Werktag geht nicht, eine gekürzte
Version ersetzt den Reiz nicht. Longrun ohne progressiven Schluss, weil er 24h nach dem Lauf-VO2max liegt.
~401 TSS (ICU) · Lauf 17,4 km.

## 6. Dezember 2026 – KW49 Retro + KW50 geplant

🟡 Kern 3/3 angetreten (Sa lang nur 1h44 von 3h30) · Lauf 16,9 km (+15%, Grenze 16,2) · Kadenz Easy 170 · Kraft 1/2 ·
TSS 325 / Plan 385. **Kernerkenntnis:** Beide Qualitätseinheiten standen mit 0% Abfall – die FTP 310W hat ihre erste
Belastungsprobe bestanden (4×4 @ exakt 340W, HF 181–185). Verloren gingen Do (Erkältungszeichen) und die Hälfte der
Sa-Ausfahrt (Kälte draußen).

**Zwei Coach-Korrekturen aus dieser Woche:**
1. **Lauf-VO2max-Zielpace war zu langsam – aber die Diagnose war erst falsch.** Erste Fassung: „Zielpaces künftig
   aus den Bestwerten statt aus der Schwelle rechnen." **Stefan hat widersprochen** („macht das Sinn? Ist ja nur
   aktuell so weil die Schwelle vermutlich nicht stimmt") – und hat recht, das wäre ein Workaround mit
   Verfallsdatum. Der echte Fehler war kleiner: Die Zone Z4 = 105–119% = **5:25–6:10** war richtig, gewählt wurde
   daraus das *langsame* Ende für 3-Minuten-Intervalle. Richtig ist: innerhalb der Zone wählt die **Intervalldauer**
   das Ende (3min → 114–119%, 5–6min → 106–112%). → KW50 **5:30–5:40** statt 5:40–5:50. → COACH_MEMORY korrigiert.
2. **Lange Einheiten im Winter gehören auf die Rolle.** Draußen war bei Kälte nach 1h44 Schluss (geplant 3h30).
   Keine Disziplinfrage – ab jetzt nicht mehr über ~1h45 draußen einplanen. Stefan bestätigt: „das war eh die letzte
   Ausfahrt wsl dieses Jahr, Standard ist wieder drinnen jetzt." → COACH_MEMORY.

**KW50 geplant (~407 ICU statt 440 im Saisonplan):** Mo Ruhetag · Di Easy 30min morgens · Mi HIT_EB **4×5** @ 340W
abends 🎯 · Do LIT 1h + Kraft O · Fr Lauf-VO2max **5×3** @ 5:30–5:40 🎯 · Sa LIT 3h15 Rolle vormittags 🎯 ·
So Longrun 52min + Kraft L. Terminvorgaben Stefan: Di nur morgens, Sa vormittags, So nachmittags.
Progression beider Qualitäten über die **Intervalllänge/-anzahl bei gleichem Zielwert** (Rad 16→20min, Lauf 12→15min).
**🔄 Nachträgliche Umplanung (6.12., gleiche Session):** Erste Fassung hatte die Rad-Qualität Di morgens, weil Di
abend blockiert ist. Stefan: „Alter 4×5min morgens ist halt bodenlos? Ich weiß nicht ob ich das packe."
→ **Rad-Qualität auf Mi abend, Easy-Lauf auf Di morgens** (Mi abend ist diese Woche frei). Dazu die Einheit mit
Untergrenze statt Soll definiert: **3×5 ist die bestandene Einheit** (= 15min bei VO2max gegen 16min in KW49,
derselbe Reiz), das 4. Intervall ist Bonus. Beide Regeln → COACH_MEMORY. Concurrent bleibt sauber: Mi Rad-Qualität,
Do LIT + Kraft O als Trenntag, Fr Lauf-Qualität.
**Warum 405 und nicht 440:** KW49 kam bei 325 heraus, Schlaf drei Nächte schwach (Score 75/67/64, Ursache Magen),
und Block 2 hat vier Belastungswochen ohne Entlastung (Urlaub ab 27.12. ist die Entlastung). Prognose Ende KW50:
CTL 43,3 · ATL 58,8 · ACWR ~1,36 – nach oben ist in KW51/52 nicht mehr viel Platz.
**Gate:** bleibt der Schlaf bis Mi schlecht, fällt Do (LIT 1h) weg, nicht die Qualität.

## 30. November 2026 – KW49 Di ↔ Mi getauscht

**Stefan:** Kann doch Di abend, dafür Mi abend nicht.
**Änderung:** HIT_EB 4×4 @ 340W (🎯 Kern) Mi → **Di abend** · Easy 30min Kadenz 170 Di → **Mi (früh/mittags)**. TSS unverändert ~385.
**Warum so:** Der Kern bekommt den freien Abend. Di ist T+2 nach dem FTP-Test mit Ruhetag dazwischen, also frisch genug.
Nebeneffekt: zwischen Rad- und Lauf-VO2max (Fr) liegen jetzt zwei lockere Tage statt einem. intervals.icu: Events neu angelegt, alte gelöscht.

## 29. November 2026 – Urlaub Südtirol 27.12.–6.1. fix · Umplanung Jahreswechsel

**Stefan:** Urlaub 27.12.–6.1. ist fix. Laufen ggf., Langlauf vielleicht – nicht damit planen. „Gibt es Probleme? Nimm mich mit.“
**Probleme benannt:** (1) FTP #2 + 5km in KW01 lägen 3 Tage nach 11 Tagen ohne Rad → Wert zu tief, Bestätigung der 310W wertlos.
(2) Block 3 mit 470/490/510 direkt nach dem Urlaub = ACWR ~1,7. (3) CTL-Saisonziel 60–68 nicht mehr erreichbar.
**Entscheidungen Stefan (alle drei mit Zustimmung, `periodisierung.md` geändert):**
(1) Tests → **KW05**: 5km Sa 6.2., FTP #2 So 7.2. (Ende Entlastung). (2) **KW52 voll belasten bis Sa 26.12.** (Coach-Vorschlag war
Mo–Mi Block, dann frei – Stefan wollte mehr) → 4. Belastungswoche ~410, der Urlaub übernimmt die Entlastung. (3) **Wiedereinstieg**:
KW01 ~235 (ab Do 7.1., keine Qualität) · Block 3 **360 / 430 / 490** · KW05 ~260 inkl. Tests.
**Rechnung CTL:** ~50 Ende KW52 → ×e^(−11/42) ≈ 0,77 → ~39 ohne, ~42 mit Urlaubsläufen · KW02 360 vs. chronisch ~280 = ACWR 1,29 ·
Block 3 Ø ~65/Tag → **~50 Ende Januar** (in der Rückfrage hatte der Coach ~55 genannt – nachgerechnet sind es ~50). Saisonziel CTL wird verfehlt,
FTP-/Lauf-/Kadenzziel bleiben erreichbar.
**Dateien:** `kw52.md` neu (Stub), `kw53.md` + `kw1.md` angelegt (Dateiname `kw1`, nicht `kw01` – der Parser baut den Pfad aus der Zahl),
`periodisierung.md`, `langfristplan.md`, `profil.md`, `fortschritt.md`, `CLAUDE.md`, `COACH_MEMORY.md` (Abschnitt 3 + 8), `kw49.md`/`kw51.md` Ausblick.
**Offen für KW51-Planung:** Arbeit Mo–Mi 21.–23.12.? · Band mit in den Urlaub?

## 29. November 2026 – Kraft-Format: Hybrid entschieden, Klimmzug gestrichen

**Entscheidung Stefan:** **Hybrid** – 1× **Kraft L (Lauf-Athletik)** + 1× **Kraft O (Oberkörper)** statt 2× A/B.
Oberkörper bleibt ausdrücklich gewollt („will da schon auch nach wie vor Oberkörper trainieren").
**Klimmzug-Nebenziel gestrichen:** Stefan hat keine eigene Stange, die Outdoor-Stange fällt im Winter aus
(„da werde ich nicht draußen trainieren"), er macht ohnehin Band-Latzug – „war nicht wirklich mein Ziel".
→ **Ab sofort ist jede Kraftübung eine Zuhause-Übung ohne Stange.** Der Klimmzug-Check in Entlastungswochen
entfällt ebenfalls.

**Auslöser war Stefans These:** „Laufökonomie ist der maßgebliche Bremsfaktor." Nicht pauschal verneint –
seine eigene Referenz (Jones & Carter, `coaching_science.md` 11.2) sagt dasselbe. Unterschied ist der Hebel,
und dazu die Größenordnungen auf 10 km: **Volumen 18 → 28–32 km/Woche ≈ −4,5 bis −7,5 min** · Gewicht
93,6 → 90 kg ≈ −1 bis −1,5 min · Kraft/Plyometrie ≈ 1–2 min zusätzlich · **Kadenz 140 → 173 bereits eingelöst,
aber noch nie gemessen** (die 1:05:08 lief er mit 154 spm – der 5-km-Test KW01 zeigt den Gewinn zum ersten Mal).
Ergänzt: Die Kraft-Ökonomie-Studien stammen fast alle von Läufern mit 40–80 km/Woche – auf Stefan bei 18 km
nur eingeschränkt übertragbar. Als Regel in `COACH_MEMORY.md` 4 abgelegt.

**Umgesetzt ab KW49** (nicht erst KW50): Do 3.12. **Kraft O** (ohne Beine → passt vor die Lauf-Qualität am Fr),
So 6.12. **Kraft L** (mit Beinen → ans Wochenende). Events 162008751/162008853 gelöscht, neu 162013183 (O) und
162013189 (L).
**Kraft L:** einbeiniges Wadenheben gestreckt · einbeinige RDL · Wadenheben gebeugtes Knie · Hip Thrust ·
Copenhagen Plank · Monster Walks. **Plyometrie erst ab KW51** (Pogo/Ankle Hops, Skippings, 5–8min vor dem
Kräftigungsteil auf frischen Beinen) – Sprünge belasten dieselben Strukturen wie die Laufkilometer, und mit
der Wadengeschichte 8/2026 wird nicht beides gleichzeitig hochgefahren.
**Kraft O:** Liegestütze · Band-Latzug kniend · KH-Schulterdrücken · vorgebeugtes KH-Rudern · Pike-Liegestütze ·
Band Pull-Apart · Curl · Trizeps überkopf. ~6–8 harte Sätze pro Muskelgruppe/Woche statt ~10 – ehrlich: Erhalt
plus langsamer Aufbau, praktisch kein Verlust, weil die zweite Einheit ohnehin ausfiel.

**Geändert:** `athlete/profil.md` (Kraftabschnitt komplett neu) · `planung/langfristplan.md` ·
`planung/periodisierung.md` · `CLAUDE.md` · `planung/kw49.md` · `COACH_MEMORY.md` (Kraft-Eintrag ersetzt,
offener Punkt geschlossen, Geräte-Tabelle, neue Regel zur Laufökonomie).

---

## 29. November 2026 – KW48 Retro 🟢 + KW49 geplant (Block 2 VO2max Woche 1)

**KW48 Retro:** 🟢 Kern 3/3 · Lauf 8,1 km (Grenze 12,7, Mo-Lauf ersatzlos entfallen) · längster 4,3 km ·
Kadenz Easy 173 · Kraft 1/2 (Kraft A Di ausgelassen, „macht gerade keinen Spaß") · keine Beschwerden.
TSS 216/210. LIT-Disziplin ✅ (178–180W, IF 0,59/0,60). Polarisation Rad+Lauf LIT 91 / Grauzone 3 / HIT 6.
HRV stabil 43–55. CTL 41,3 → 39,8. Auffällig positiv: **Sa 25min bei 6:32/km mit Ø HF 162** (vier Wochen
vorher 7:07/km bei HF 168) – ein kurzer Lauf, keine Diagnose, aber passt zum Trend. Test siehe eigener
Eintrag oben. Lernpunkt: absolute Watt/Pace in Zeile 1 jeder All-Out-Description.

**KW49 geplant:** Mo Ruhetag (T+1) · Di 🏃 Easy 30 (**nur früh**) · Mi 🎯 HIT_EB 4×4 @ 340W + ⛽ ·
Do LIT 1h + Kraft A · Fr 🎯 Lauf-VO2max 4×3min · Sa 🎯 LIT 3h30 + ⛽ · So Longrun 48min + Kraft B.
**ICU 385 TSS** statt 420 aus dem Saisonplan. Lauf 16,2 km (Grenze 16,7). CTL-Prognose 39,8 → 41,8.

**Entscheidungen:** (1) **Stefan kann Di nur früh** → Rad-Qualität von Di auf Mi verschoben, der kurze
Easy-Lauf bekommt den engen Früh-Slot. Eine VO2max-Einheit gehört nicht in einen Vor-der-Arbeit-Slot.
(2) Mo bleibt Ruhetag (T+1 nach dem Test), dafür ist Do ein lockerer Radtag statt Ruhetag – trennt die
beiden Qualitätstage Mi und Fr. (3) **385 statt 420 TSS**: das Lauf-Budget (Basis 15,2 km → Grenze 16,7)
lässt nur drei Läufe zu; Rad-Stunden stumpf aufzufüllen bringt in Woche 1 eines VO2max-Blocks nichts.
Rad:Lauf landet dadurch bei ~74:26 statt 60:40 – bekannter Effekt der km-Grenze, zieht ab KW50 zurück.
(4) 4×4 mit **5min Pause** statt der 4min aus dem Protokoll – in KW50/51 werden die Pausen kürzer, nicht die
Intervalle härter. (5) **Schwellen-Beobachtung 3/3 läuft aus:** Block 2 hat keine Schwellenläufe mehr, der
5-km-Test KW01 setzt die Werte sauberer. (6) Sa von 3h auf 3h30 verlängert (+17 TSS, CTL-Träger).
(7) KW52-Stub angelegt (~240, Übergang Weihnachten, mit Südtirol-Hinweis).

**Checks:** kein Deload-Signal (TSB −5,7 · ACWR 1,14 · Readiness 82 🟢) · Check A: nächster Test KW01/27,
> 21 Tage → keine Ankündigung · Check B: keine neuen Power-PRs (331W/441W sind die frischen Referenzen) ·
Check C: keine Lauf-PRs (1,5 km 8:10 · 5 km 30:46 · 10 km 1:05:08 unverändert). Gewicht 93,2 kg (Ø 30d) vs.
Profil 93,6 → Δ 0,4 kg, kein Update.

**⚠️ Offen, bei der KW50-Planung ansprechen:** Kraft-Format. Stefan hat am 26.11. gesagt, die Lust auf
Oberkörper A/B ist weg und er könnte sich eher **Lauf-Athletik** vorstellen (KW47 1/2, KW48 1/2). KW49 ist
bewusst unverändert mit A/B geplant – nichts eigenmächtig umgebaut. Das gehört besprochen, bevor es dritte
Woche in Folge halb ausfällt.

**Angelegte Events:** 162008696 (Di Easy) · 162008699 (Mi HIT_EB) + 162008701 (⛽) · 162008750 (Do LIT) ·
162008751 (Do Kraft A) · 162008752 (Fr Lauf-VO2max) · 162009073 (Sa LIT 3h30) + ⛽ · 162008851 (So Longrun) ·
162008853 (So Kraft B). Alle über `workout_steps`, Struktur per `get_planned_events` geprüft.

---

## 29. November 2026 – FTP-Test KW48 ausgewertet · FTP 310W gesetzt

**Ergebnis:** 10min **331W** (XCadey) × 0,90 = **298W** → **FTP bleibt 300W** (Δ 0,7 %, innerhalb der Messstreuung).
Der geschätzte Baseline-Wert vom 1.10. (Stefans „333W wären drin gewesen") war damit richtig. Readiness 82 🟢,
TSB −3 am Testmorgen (geplant +5 bis +10), Gewicht 93,5 kg → kein Gewichts-Update (Ø 30d 93,2 vs. Profil 93,6, Δ 0,4 kg).

**3min nach 2:14 abgebrochen – Überpacing, nicht Form:** 15s-Abschnitte 468·453·481·474·484·433·444·429·459W.
Start bei ~160 % FTP, ~30–40W über dem KW40-Versuch, der über die vollen 3min gleichmäßig bei 441W lief. W' war
nach 2:14 leer. Kein verwertbarer P3 → 441W (1.10.) bleibt Referenz (bestes 3min-Fenster heute 396W).

**10min unterpaced:** Minuten 308·310·312·311·311·328·328·325·376·404W – 1. Hälfte 310W, 2. Hälfte 352W, letzte
2min **390W**; HF erst in min 7 auf LTHR 185. Drei Rechenwege für den wahren Wert: (1) beste 5min des Tages 352W
lagen in der 2. Hälfte → frisch ≥345W · (2) CP/W' aus KW40-3min: P10 = 441 − W' × 0,00389, W' 25–27 kJ → 336–344W ·
(3) Quercheck 4iiii 10min 352W × 0,957 → 337W. **Erwartungsbereich 337–345W ⇒ FTP 303–310W.** Nicht gesetzt.

**Offset-Frage geschlossen:** Rolle (MyWhoosh/Flux) ÷ XCadey = 1,00 über 1/2/3/5/10/20min (1,005 · 1,004 · 0,994 ·
0,998 · 0,998 · 0,996), Gesamt-Ø 214,0 vs. 213,3W. Nur unter 150W liest die Rolle ~5 % höher, ab 180W ≤1,5 %.
→ Keine Parallelaufzeichnung mehr bei Tests. Die zweite Datei vom 29.11. hat die Load verdoppelt (ATL 42,3 → 54,2
statt 45,7) – Stefan löscht sie bzw. nimmt sie aus der Belastung.

**Geändert:** `athlete/fortschritt.md` (FTP-Verlauf, KW48-Testdetails, Power-PR 10min = 331W, CP/W' 284W untere
Schranke, nächster Test) · `athlete/profil.md` (FTP bestätigt, Offset 1,00) · `CLAUDE.md` (FTP-Zeile, Fixpunkte) ·
`COACH_MEMORY.md` (Abschnitt 6: Offset geschlossen + nur eine Datei + **neue Regel „Test-Pacing gehört in die
Description"**; Abschnitt 8: Nachtest-Vorschlag). Zonen, `generate.py` und `profil.md`-Zielwatt unverändert, weil
die FTP gleich bleibt.

**Entscheidung Stefan (29.11., nach dem Auswertungs-Vorschlag):** **kein Nachtest** nächste Woche – „ich brauche
den Wert nicht bestätigt, es war ein reines Pacing-Problem". Stattdessen FTP jetzt auf einen Modellwert setzen und
im nächsten Test bestätigen; Zahl dem Coach überlassen („setze, was du für richtig hältst, 310 oder sowas").

**→ FTP auf 310W gesetzt** (3,31 W/kg @ 93,6 kg, +3,3 % über Baseline). Der Coach hatte **305W** vorgeschlagen
(Mitte des Bereichs), Stefan hat 310 gewählt: „bisschen hoch, aber gerne auf 310, auch für die Motivation – das wird
sich beim nächsten Test bestätigen." Übernommen. **Kontrollpunkt statt Nachtest:** die SwSp 3×20 @ 275W aus KW47
liefen bei RPE 7-8-8 und +11 bpm Drift, mit FTP 310 sind das 88,7 % (unteres Ende Sweetspot), mit 305 wären es
90,2 %; HIT_EB 4×4 bei 112 % heißt jetzt 347W statt 342W. Brechen die ersten Einheiten in Block 2 mit den neuen
Zielwerten weg, wird ohne Test auf 305 korrigiert. **Bestätigung in KW01/27: 10min ≥ 344W.**

**❌ Korrektur am selben Tag – mein Trugschluss zum MyWhoosh-Gelände:** Ich hatte die Höhendaten
(10min-Versuch: erste Hälfte −5,2 m, zweite +5,4 m) in „−20W / +20W Widerstand" umgerechnet und daraus gemacht,
das Gelände sei eine **Teilursache** des Leistungsverlaufs (min 1–4 312W / min 6–10 350W). Stefan hat sofort
widersprochen: „nur weil es hochgeht, trete ich ja die gleichen Watt." Er hat recht – **Widerstand ist nicht
Leistung.** Die Watt misst der XCadey am Antrieb, und wer gleichmäßig treten will, schaltet eben. Die Korrelation
zwischen Streckenprofil und Leistungsverlauf war genau das: eine Korrelation. Die zahme erste Hälfte war Stefans
bewusste Entscheidung nach dem 3min-Abbruch, wie er sie von Anfang an beschrieben hatte. **Was bleibt:** die freie
Fahrt bei MyWhoosh ist nicht flach, das kostet **Ruhe in der Ausführung** (dauernd schalten, Kadenz 93 → 107,
Geschwindigkeit 36,7–45,7 km/h) und ist ein Grund, für Tests eine flache Strecke zu wählen – aber kein Messfehler
und keine Erklärung des Ergebnisses. Korrigiert in `fortschritt.md` und `COACH_MEMORY.md`, dort zusätzlich als
generelle Regel („aus Korrelation keine Ursache, Widerstandsgrößen nie in verlorene Watt umrechnen").

**🧮 Doppelzählung – erledigt:** Zwischenstand war ATL 54,2 statt 45,7, weil intervals.icu die TSS **beider**
Aktivitäten zählte (66 + 66 = 132) – betroffen waren CTL, ATL, TSB, ACWR, Readiness-Muster und die Rampenrechnung
für KW49, nicht die Wattwerte. Stefan hatte eine der Dateien bereits gelöscht und darauf hingewiesen; nachgeprüft:
nur noch eine Aktivität am 29.11., **CTL 39,8 · ATL 45,4 · TSB −5,7**. Passt. Geblieben ist die
**MyWhoosh/Rolle-Datei**, die DURA-Datei ist weg – bei Offset 1,00 ohne Folgen (10min 330,9 vs. 331,2W), für den
nächsten Test aber die DURA-Datei behalten, XCadey ist die Referenz. KW48 endet damit bei **CTL 39,8** – Basis für
die KW49-Rampe.

**Geändert:** `athlete/profil.md` (FTP 310W, W/kg 3,31, alle 7 Rad-Zonen Z0 <161 / Z1 161–192 / Z2 193–217 /
Z3 218–288 / Z4 289–319 / Z5 320–428 / Z6 429+, Zielwatt SwSp 276 · KA 282 · MIT 313 · HIT_EB 329–347 ·
HIT_IE 388; **LIT bleibt 180W** als empirischer Wert, nicht als FTP-Prozentsatz) · `generate.py` →
`get_zone_data()` · `CLAUDE.md` · `planung/periodisierung.md` (nur Ergebniszeile FTP #1b) ·
`athlete/fortschritt.md` (FTP-Verlauf, historischer Vergleich, Testdetails, Power-PR, CP/W', nächster Test) ·
`COACH_MEMORY.md` (FTP 310W · MyWhoosh-Regel korrigiert · Modellwert-Regel um „Stefan entscheidet die Zahl,
Motivation zählt mit, dafür Kontrollpunkt" ergänzt · Doppelzählungs-Klarstellung).

**Stefan muss selbst setzen:** FTP **310W** in **intervals.icu**, **COROS DURA** (outdoor) und **MyWhoosh** (indoor).

**Noch offen:** KW49 (Block 2 VO2max Woche 1) ist nicht geplant – kommt mit den neuen Zonen. Flache
MyWhoosh-Strecke: Frage an Stefan offen.

---

## 22. November 2026 – KW47 Retro 🟢 + KW48 geplant (Entlastung + FTP-Test)

**KW47 Retro:** 🟢 Kern 3/3 · Lauf 18,2 km (Grenze 18,8, +6%) · längster 7,9 km (+8%, Grenze 8,0) · Kadenz Easy 172 · Kraft 1/2 (B So ersatzlos gestrichen, Event 156808292 gelöscht) · keine Beschwerden. TSS 446/441. SwSp 3×20 @ 275/274/274W, RPE 7-8-8, HF-Drift +11 → Block 1 ausgereizt. Schwelle 3×8 konstant 6:17/6:20/6:25 bei HF max 181–183, RPE 6, starker Wind (Beobachtung 2/3 → Schwelle eher ~6:15–6:20). LIT 3h Ø HF 138. Longrun 54min 6:55 @ 164 / 6:43 @ 167, 173 spm – Stefan: sehr gut gefühlt, HF in Teil 1 schwer unter 165 zu halten, bewusst nicht gebremst (Ø 164 = am Cap, okay). HRV-Dellen Mi (Magen) und Sa (späte Mahlzeit) je in 24h ausgeglichen. CTL 37,3 → 41,3.
**KW48 geplant:** Mo Easy 30 · Di LIT 45 + Kraft A (Entlastungsform) · Mi 🎯 Easy 30 · Do Ruhetag (T-3) · Fr LIT 1h + Kraft B ohne Beine + Klimmzug-Check (T-2) · Sa 🎯 Easy 25 (T-1) · So 🎯 FTP-Test 3+10 (bestand, 154981269). **ICU 210 TSS** (Test nur mit 30 bewertet, real ~75 → ~250, −44% ggü. 446). Lauf ~11,5 km (ICU) / ~11,9 realistisch, Grenze −30% = 12,7.
**Entscheidungen:** (1) Kraft in der Entlastung je Übung 1 Satz weniger. (2) Readiness-Gate Test ≥ 70, sonst Sa 5.12. (3) KW50-Stub: Kraft B von Sa (nach LIT lang) auf So gelegt (Regel 16.11.). (4) KW51-Stub angelegt (~460), mit Hinweis Urlaub/Test-KW01 ansprechen. (5) KW49 Mo = T+1 nach dem Test → bei der KW49-Planung als Ruhetag/sehr locker prüfen.
**Checks:** Deload-Signal ACWR 1,54 (> 1,5) – Entlastung liegt ohnehin an, nur erwähnt · TSB −22 · HRV 7d-Ø 49,7 im Normalbereich · FTP-Test bereits geplant · keine XCadey-Power-PR-Referenz für 10/20min (Indoor nicht vergleichbar) · keine Lauf-PRs. Gewicht 93,2 kg (Ø 30d) vs. 93,6 → kein Update.
**Angelegte Events:** 159117925 (Mo Easy) · 159117927 (Di LIT) · 159117930 (Di Kraft A) · 159117934 (Mi Easy) · 159117937 (Fr LIT) · 159117943 (Fr Kraft B) · 159117947 (Sa Easy). Alle über `workout_steps`, Struktur per API geprüft.

---

## 15. November 2026 – KW46 Retro 🟡 + KW47 geplant (Block 1 Schwelle Woche 3)

**KW46 Retro:** 🟡 Kern 3/3 · Lauf 18,3 km (Grenze 17,1, +1,2 km) · längster 7,3 km (+9%) · Kadenz Easy 171 · Kraft 1/2 (A Mo – Migräne) · keine Beschwerden. TSS 412/382. SwSp 4×15 4/4 im Korridor bei RPE 6. Alle drei Läufe schneller als vorgegeben (Easy 7:10, Schwelle 6:25→6:11 bei RPE 7–8, Longrun 7:07/6:55 + 3min extra) → km-Überschreitung und Polarisation Rad+Lauf LIT 60 / Grauzone 33 / HIT 7 (Grauzone teils gewollt: SwSp-Block, Anstiege der Draußen-LIT). HRV 49 → 59, Readiness So 95.
**KW47 geplant:** Mo LIT 1h + Kraft A (ohne Beine) · Di 🎯 SwSp 3×20 @ 275W · Mi Easy 30 · Do Ruhetag · Fr 🎯 Lauf-Schwelle 3×8 konstant 6:25 (Beobachtung 2/3, gleiche Struktur wie 13.11. für Vergleichbarkeit) · Sa 🎯 LIT 3h + Kraft B · So Longrun 54min. **ICU 435 TSS** (+6% ggü. Ist 412, Saisonplan 400).
**Entscheidungen:** (1) Lauf-Budget von 17,1 × 1,1 = **18,8 km** gerechnet, nicht von der Ist-Überschreitung 18,3 (Dashboard zeigt 20,1) – so im Check-in 14.11. angekündigt. Geplant 17,8, realistisch ~18,5. (2) Kraft an Radtage (Mo/Sa) gemäß COACH_MEMORY statt an Lauftage wie im Stub. (3) Keine Steigerungen, kein vierter Lauf (km-Grenze bindet). (4) Rad:Lauf ~72:28 statt 65:35 – Folge der km-Grenze.
**Korrektur nach Stefans Einwand (15.11.):** „Wenn ich unter der HF bin, wo ist das Problem?“ – berechtigt. Lernpunkt „ruhige Läufe wirklich ruhig“ war falsch: Easy 7:07–7:10 bei HF 158–161 liegt unter dem Cap und ist ein guter aerober Wert. Die km-Überschreitung war ein Planungsfehler (Dauer mit zu langsamer Pace geplant, gegen km-Grenze gerechnet), die Grauzone kam kaum aus den Easy-Läufen (~7min). Geändert: Mi Easy + So Longrun per PUT auf Pace 84–91 % (~7:05–7:42), brisk 91–94 %, HF-Cap steuert, Longrun-Grenze 8 km im Text · ICU-Load 38/72 → Woche 439 · Lauf ~18,0 km geplant (ICU). Regel in COACH_MEMORY 3.
**Checks:** kein Deload-Signal (TSB −17,9 · ACWR 1,48 bei CTL 37 und Readiness 95) · FTP-Test 29.11. bereits geplant · keine Power-/Lauf-PRs. Gewicht 93,3 kg (Ø 30d) vs. 93,6 → kein Update.
**KW50-Stub** angelegt (Block 2 VO2max Woche 2, ~440).
**Angelegte Events:** 156203109 (Mo LIT) · 156203113 (Mo Kraft A) · 156203116 (Di SwSp) + 156203122 (⛽) · 156203131 (Mi Easy) · 156203135 (Fr Schwelle) · 156203138 (Sa LIT) + 156203143 (⛽) · 156203147 (Sa Kraft B) · 156203151 (So Longrun). Alle über `workout_steps`, Struktur per API geprüft (SwSp `3x`-Block mit 91,7 %).

---

## 12. November 2026 – Urlaub Südtirol 27.12.–6.1. · Test-Timing

**Stefan:** Überlegt, ob der Test 29.11. nötig ist oder erst im Januar „richtig". Urlaub Südtirol 27.12.–6.1., kein Rad, Laufen + evtl. Langlauf.
**Coach:** Test 29.11. bleibt – er ist jetzt der einzige saubere FTP-Wert bis Februar. Der KW01-Test läge 3 Tage nach 11 Tagen ohne Rad und würde zu tief ausfallen. Vorschlag (offen, braucht Stefans Ok): FTP #2 → So 7.2. (Ende Entlastung KW05), 5 km Sa 6.2. oder KW01. Urlaub in COACH_MEMORY → Offene Punkte. Test-Setup: Stefan fährt ihn wie am 1.10. (Tacx-App, Freeride-Schritte, kein ERG, XCadey → DURA).

---

## 12. November 2026 – Standortbestimmung · FTP-Test auf KW48 vorgezogen

**Stefan:** SwSp fühlt sich nicht hart an (RPE 5–7), Laufschwelle sollte besser sein – will das Maximum rausholen, zu früh zum Anheben?
**Daten:** Di 4×15 @ 269/269/270/272W · HF 166→171 (+5) · RPE 6. Baseline 300W war geschätzt (10min nach 2:01 abgebrochen). CTL 27 → 34 seit KW40, keine Ausfallwoche. Lauf 6.11. 3×6min 6:10/6:20/6:13 @ HF 175–177 (LTHR 185), RPE 5–6. Kadenz 170–176. Pace bei HF ~160 seit Oktober flach (7:08–7:16) – Engpass bleibt Laufvolumen.
**Coach:** FTP vermutlich 310–320W, aber nicht nach Gefühl anheben → **FTP-Test vorgezogen auf So 29.11. (KW48)**, Entlastungswoche als Mini-Taper, Block 2 VO2max startet mit gemessenen Zonen. KW01-Test bleibt. Stefan: „ja". `periodisierung.md` (mit Zustimmung), `kw48.md` umgebaut (~217 TSS), Test in intervals.icu angelegt (154981269 + Fueling-Note).
**KW47 Di:** SwSp **3×20 @ 275W** (Coach-Entscheidung; Stefan bot 5×20 an – abgelehnt: +67% Arbeitszeit direkt vor der Entlastung, kaum mehr Reiz).
**Laufschwelle:** bleibt 6:28 bis Beobachtung 2 (KW47). Fr 13.11. bei 6:25 HF ≤ 180 und RPE ≤ 6 am Ende Intervall 3 → vorläufig ~6:18. 5km-Test KW01 setzt den Wert.

---

## 8. November 2026 – Fueling-Check in validate_plans.py

**Stefan:** „Und wie willst du sicherstellen, dass das nicht noch einmal vorkommt?" – nach dem 45g/h-Fehler und der danach einseitig formulierten Regel.
**Ehrliche Antwort:** Ein Memory-Eintrag allein reicht nicht – derselbe Fehlertyp (Prognose ohne Rechenweg) kam am 7.11. vier Tage nach der Regel vom 3.11. wieder. Was nachweislich funktioniert hat, ist `validate_plans.py`: seit es läuft, ist der Parser-Fehler nicht wiedergekommen. Deshalb zwei Antworten für zwei Fehlerarten: **falsche Zahl → maschinell prüfen**, **falsche Begründung → Rechenweg im Output zeigen** (nicht maschinell prüfbar).
**Gebaut (mit Stefans Okay, Superpowers: brainstorming → TDD → Verifikation):** `fueling_check.py`, von `validate_plans.py` aufgerufen. Prüft je Tag mit ⛽ gegen das geplante ICU-Workout: Band aus `coaching_science.md` 10.3 (Gruppe aus dem Namen, Zeile aus `moving_time`), Name ↔ IF, ⛽ an Lauftagen, Wasserflasche ab 75g/h (auch in der ⛽-Note), kein Workout am Tag. **Blockiert mit Exit 1** (Stefans Wahl), bewusste Abweichungen über eine Begründung in Klammern direkt hinter g/h. Offline → Hinweis, kein Block.
**Belege:** 31 neue Tests (Suite 158 → 189, alle grün) · 16 Mutationen am Code, alle von Tests gefangen · **live:** echter KW46-Plan grün; Di zurück auf 45g/h gesetzt → `[FEHLER] Fueling Di: 45g/h außerhalb 70–90g/h (swsp, 105min)`, Exit 1 · ohne API-Key → `[HINWEIS]`, Exit 0.
**Unterwegs gefunden:** (1) Die erste Mutationsprobe war selbst fehlerhaft – Pythons Bytecode-Cache hat bei gleich langen Mutationen in derselben Sekunde den Code der vorherigen Mutation ausgeführt; mit `-B` wiederholt, sechs echte Lücken gefunden und mit Tests geschlossen. (2) Im Design stand „45g/h bei KA ohne Begründung → Befund" – falsch, 40–60g/h ist das KA-Band selbst. Test bildet die Tabelle ab.
**Nebenbei:** lokaler Branch `claude/friendly-maxwell-8r2w3f` gelöscht, Session arbeitet auf `main`. Ursache der Hook-Meldungen war ein beim Sessionstart angelegter und dann stehengebliebener Remote-Branch gleichen Namens (meine frühere Aussage, es gebe ihn nicht, war falsch). Er und ~20 weitere alte `claude/*`-Branches liegen noch auf GitHub – nicht gelöscht, nicht verlangt.

---

## 8. November 2026 – KW46 Di: Fueling auf 75g/h korrigiert

**Stefan:** „Dienstag wirklich 45g/h? Erscheint mir wenig eigentlich" – zu Recht.
**Fehler:** Für die SwSp 4×15 (1h45) stand 45g/h → ~75g im Plan. In `coaching_science.md` 10.3 gilt für SwSp **über 90min** aber 70–90g/h mit 2:1 Malto:Fructose; die 60–90-min-Zeile (50–70g/h) und das gleichnamige Flaschenprotokoll aus 10.4 (~45g/h) wurden fälschlich übernommen. Doppelter Fehler: falsche Dauerzeile und dann noch das Protokoll am unteren Rand davon.
**Korrigiert:** **75g/h → ~130g gesamt**, 2:1 Malto:Fructose, Salz ~2g – 2 Flaschen à 500ml mit je 45g Malto + 22g Fructose + 1g Salz, plus dritte Flasche reines Wasser (Regel ab 75g/h aus 10.2). Stefans Darm trägt 110g/h (Sommer 2025), die Menge ist unkritisch.
**Sa unverändert:** LIT 2h45 = 165min fällt in „LIT lang" (90–180min, 30–50g/h), 45g/h ist dort die obere Kante und bleibt.
**Umsetzung:** Die Note liess sich per API nicht ändern (HTTP 403 auf PUT), daher Di-Workout + Note gelöscht (153145781, 153145788) und neu angelegt: **153454098** (Workout, Load unverändert 113, `4x`-Block per API verifiziert) + **153454100** (⛽-Note).
**Regel daraus** in `COACH_MEMORY.md` Abschnitt 6 – erste Fassung war einseitig: „immer gegen die Gesamtdauer legen". **Stefans Nachfrage:** „Aber das sollte ja auch nach Intensität gehen, nicht nur nach Zeit oder nicht!?" – richtig. Regel neu gefasst als **zwei Achsen**: Intensität wählt die Zeilengruppe (= Verbrennungsrate pro Stunde), Dauer wählt die Zeile darin (= ob exogene Zufuhr überhaupt zählt). Mein Fehler lag auf der Dauer-Achse, die Regel durfte deshalb aber nicht die Intensitäts-Achse verschlucken.
**Gegenrechnung aus Stefans Zahlen (neu im Memory als Rechenweg):** Di 227W × 6300s = 1.430 kJ → ~1.490 kcal → ~75 % KH = **~280g Bedarf** (~160 g/h Verbrennung), 130g von außen. Sa 180W × 9900s = 1.782 kJ → ~1.850 kcal → ~48 % KH = ~220g Bedarf (~80 g/h), 125g von außen. Gleiche Gesamtmenge, halbe Rate – genau der Punkt, den Stefan gemacht hat. Beide Vorgaben bleiben damit unverändert richtig.
Ebenfalls notiert: **KA ist die Ausnahme** – 40–60g/h trotz 91 % FTP ist eine Adaptationsentscheidung (AMPK bei niedrigem Glykogen), kein Bedarfswert; Tabelle 10.3 mischt dort Absicht und Bedarf.

---

## 8. November 2026 – KW45 Retro 🟢 + KW46 geplant (Block 1 Schwelle Woche 2)

**KW45 Retro:** 🟢 Kern 3/3 · Lauf 14,1 km (genau an der Grenze) · längster 5,7 km · **Kadenz Easy 170** (Ziel 167) · Kraft 2/2 · keine Beschwerden. TSS 333/338, Polarisation Rad+Lauf LIT 82% / Grauzone 11% / HIT 7%. Erste Belastungswoche nach der Entlastung komplett durchgezogen, alle sieben Einheiten absolviert. Kadenz-Arbeitsziel 165–170 damit erreicht, nicht nur angetastet. Di SwSp 3/3 im Korridor (274/274/275W, RPE 7, HF-Drift +3 bpm) → Reserve vorhanden. LIT-Korrektur auf 180W bestätigt: Soll 90, real 88. Einziger Makel: Fr Schwelle 0/3 im Zielkorridor (6:10–6:20 statt 6:30–6:45) bei HF 175–177 und RPE 5–6 → die Vorgabe war zu langsam, nicht der Lauf zu hart.
**KW46 geplant:** Mo Easy 30min Kadenz 170 + Kraft A (ohne Beine) · Di 🎯 SwSp 4×15min 270W (1h45, `workout_steps` + `reps: 4`, per API verifiziert) · Mi Kraft B komplett · Do Ruhetag · Fr 🎯 Lauf-Schwelle 3×8min 6:25–6:40 · Sa 🎯 LIT 2h45 180W · So Longrun 48min progressiv. **ICU-Soll 382 = +15% ggü. KW45 (333)**, Saisonplan-Ziel 370 – obere Kante der Rampe, bewusst gewählt, weil die Vorwoche ohne Ausfall und mit Reserve lief.
**Entscheidungen:** (1) **Progression nur über Dauer, nicht über Intensität** – Rad 4×15 statt schnellere Watt, Lauf 3×8min statt schnellere Intervalle. Das ist die Antwort auf die Reserve aus KW45. (2) **Longrun startet** (So, 48min / 6,5 km, letzte 16min progressiv). Bis KW45 war der längste Lauf 6,7 km vom 23.10. – ab jetzt wächst er wöchentlich. (3) **Keine Steigerungen**, obwohl am 1.11. für KW46 angekündigt: das Lauf-Budget (Grenze 17,1 km) lässt bei wachsendem Longrun nur 3 Läufe zu, und das briske Longrun-Ende übernimmt die Rolle ohne zusätzliche km. (4) **Kadenz-Ziel bleibt 170** und wird nicht weiter angehoben (Obergrenze des Arbeitsbereichs, COACH_MEMORY) – ab jetzt Stabilität über längere Dauer statt höhere Zahl. (5) Rad:Lauf landet bei 69:31 statt 65:35, weil die km-Grenze bindet; löst sich ab KW47 mit dem Longrun von selbst.
**Schwellenpace-Beobachtung (Stefans Variante vom 8.11.):** 6:28 / LTHR 185 bleiben. Fr ist Beobachtung 1 von 3 und als Entscheidungsexperiment gebaut: erstes Intervall bei 6:38 starten, erst bei HF < 178 nach 4min in Intervall 2+3 auf 6:25; Pace/HF/RPE je Intervall notieren. Entscheidung nach KW48, endgültig gesetzt vom 5-km-Test KW01/27. Regel in COACH_MEMORY, Abschnitt 1.
**Gewicht:** 93,2 kg (Ø 30d, 16 Messungen) vs. 93,6 im Profil → 0,4 kg, unter der 0,5-kg-Schwelle, kein Update.
**Checks:** kein Deload-Signal (TSB −9,1 · ACWR 1,28 · HRV 7d-Ø 49,7 im Normalbereich 46–54) · keine Test-Ankündigung (nächster Test 5km + FTP #2 in KW01/27, 62 Tage) · keine Power-/Lauf-PRs.
**KW49-Stub** angelegt (Block 2 VO2max Woche 1, ~420 TSS).
**Angelegte Events:** 153145630 (Mo Lauf) · 153145730 (Mo Kraft A) · 153145781 (Di SwSp) + 153145788 (⛽) · 153145946 (Mi Kraft B) · 153146031 (Fr Schwelle) · 153146085 (Sa LIT) + 153146087 (⛽) · 153146153 (So Longrun). Alle über `workout_steps`, Struktur per `get_planned_events` gegengeprüft – keine Description-Route, kein „einmal öffnen" nötig.

---

## 7. November 2026 – Étape: FTP-Zielwert 330W + Zeitschätzung korrigiert

**Stefan:** „Was hältst Du für einen FTP für realistisch zum L'Étape Event?" – und nach dem Hinweis auf die zu optimistische Zeitschätzung: korrigieren, „wenn es so falsch ist, ist eh die Frage, woher das kam".
**FTP-Einschätzung:** Planwert **330W / ~3,6 W/kg** zum 11.7.2027. Korridor 315–320W (konservativ, 2–3 verlorene Wochen) · 325–335W (realistisch, Winterziel +8–12 % erreicht) · 340–345W (gut gelaufen, ≤1 verlorene Woche). Über 345W nicht realistisch. Begründung: die 300W der KW40-Baseline sind ein Formwert bei CTL 27 nach Unfall-/Infektjahr, historisch standen 317W (4iiii outdoor 4/2026) und 324W (2025) – deshalb mehr Erwartung als die üblichen +3–5 %/Saison. Entscheidungspunkt ist der KW09-Test.
**Woher die falsche Zeitschätzung kam:** Sie wurde am 23.10.2026 beim Eintragen des Events vom Coach als „grob geschätzt 7–8,5 h, davon ~3,5–4 h bergauf" in `langfristplan.md` geschrieben – **ohne Rechenweg und ohne Bezug zu Stefans Werten**, erkennbar eine pauschale Teilnehmer-Fahrzeit für die Étape. Im Akte-Eintrag vom 23.10. ist keine Herleitung dokumentiert, es gibt also keine Datenquelle, die verteidigt werden müsste. Gegenrechnung: 4.850 Hm in 3,5–4 h = ~1.250 m/h → bei 101 kg Systemgewicht ~390W Steigleistung. Nicht Stefans Bereich.
**Korrigiert in `planung/langfristplan.md`** (Abschnitt Saison 2027): Szenario-Tabelle mit Rechenweg – heute 300W/93 kg → ~6:30 h bergauf, ~9,5–10 h gesamt · realistisch 330W/92 kg → ~5:55 h bergauf, **~8,5–9 h gesamt** · gut gelaufen 340W/90 kg → ~5:35 h bergauf, ~8–8,5 h gesamt. Formel VAM ≈ 322,6 × Steigleistung ÷ Systemgewicht. Hebel: +30W ≈ −35 min, −2 kg ≈ −10–15 min. Fueling-Hinweis von „über 8 h" auf „über 9 h" angepasst.
**Regel daraus** in `COACH_MEMORY.md` Abschnitt 5: Prognosen immer aus Stefans Zahlen rechnen und den Rechenweg mit in die Datei schreiben; Pauschalwerte sind Plausibilitätscheck, nie Quelle. Zweiter Fall dieses Fehlertyps nach dem Wings-for-Life-Modell (3.11.).
**Nicht geändert:** Winterplan und `periodisierung.md` bleiben unberührt – der FTP-Zielwert ist ein Rahmenwert für den Frühjahrsplan nach KW09.

---

## 5. November 2026 – Wings for Life: angemeldet ✅

**Stefan:** Startplatz ist fix, angemeldet. Status in `profil.md`, CLAUDE.md und COACH_MEMORY nachgezogen. Ziel bleibt Halbmarathon (21,1 km = 5:26/km), Realitätscheck KW01 (5 km < 26:00) und KW09 (10 km < 55:00).

---

## 3. November 2026 – Neues Event: Wings for Life World Run München (9.5.2027)

**Stefan:** will sich für den Wings for Life Run in München anmelden – als Event vermerken, was ist realistisch, welche Pace?
**Eingetragen:** So 9.5.2027 (KW18) als B-Event Laufen in `profil.md` (Event-Kalender), `generate.py` → `RACE_EVENTS`, CLAUDE.md, COACH_MEMORY Abschnitt 7, `langfristplan.md` (Saison 2027). Anmeldung öffnet 4.11.2026, 11 Uhr.
**Prognose (Stand 3.11., korrigiert am offiziellen Rechner):** Das Catcher Car fährt ab 0:30 mit 14 km/h und wird alle 30 min um 1 km/h schneller. Mein erstes Modell (15 km/h erst ab 1:30) war zu langsam und lag ~1 km zu optimistisch. Stefans Screenshot vom offiziellen Rechner (5:31/km → 20 km in 1:50:37) bestätigt das neue Modell exakt. Anker 10 km in 1:05:08. Ziel unter 60 Minuten im März, im Mai ~57–59 min → Wings-Pace (~1:30 h Dauer) ~6:05/km → **eingeholt bei ~15 km**. Spanne: 6:15 → 14,2 km · 6:10 → 14,7 · 6:05 → 15,3 · 6:00 → 15,8 · 5:55 → 16,4 · konservativ 6:25 → 13,2 km.
**Stefans Ziel (3.11.): Halbmarathon, „schauen wir mal wie das so läuft“.** Das Auto erreicht 21,1 km nach 1:54:45 → nötig sind **5:26/km** über knapp 2 h. Das entspricht etwa 10 km in 53–54 min, also ~11–12 min schneller als der Seelauf. Ehrlich eingeordnet ein Stretch-Ziel: dafür müsste das Laufen im Frühjahr deutlich mehr als nach Plan zulegen (Volumen, Gewicht, Kadenz). Als Ziel eingetragen, Realitätscheck nach KW01 (5 km < 26:00 wäre auf Kurs) und KW09 (10 km < 55:00).
**Dashboard:** Countdown-Header zeigt die zwei nächsten Events 50/50 nebeneinander (Stefan, 3.11.).
**Konsequenz für den Plan:** Kein Eingriff in den Winter. Im Frühjahrsplan (ab KW10) braucht es einen Longrun von 16–18 km bis Mitte April; KW18 bekommt einen Mini-Taper nur im Laufen (Rad-Aufbau für die Étape läuft weiter). Prognose nach 5-km-Test KW01 und 10-km-Benchmark KW09 neu rechnen.

---

## 1. November 2026 – KW45 korrigiert: LIT 180W, Di-Intervalle, Mi ohne Rad

**Stefan:** LIT gerne höher · „Ein Problem mit Dienstag, es kommt nur ein Intervall an irgendwie in intervals.icu?"
**Ursache Di:** Coach-Fehler in der Description-Route. Eine Leerzeile **zwischen** `3x` und dem ersten Wiederholungs-Schritt – damit findet intervals.icu die Schritte des Blocks nicht und legt genau ein Intervall an. COACH_MEMORY kannte nur den umgekehrten Fehler (fehlende Leerzeile **vor** dem `6x`, KW42) und war mit „Leerzeile davor und danach" zu unscharf formuliert – jetzt präzisiert, inkl. der Konsequenz, dass sich die Description-Route gar nicht gegenprüfen lässt (`workout_doc` bleibt leer, bis Stefan öffnet).
**Fix Di:** Neu angelegt über `workout_steps` mit `reps: 3` (ID 150663673), per API verifiziert: `WIEDERHOLUNG 3x → 900s @ 270W / 300s @ 165W`, Dauer 5400s, ICU-Load 91. Preis ist der Wattkorridor (fest 270W statt 265–275W) – indoor in ERG irrelevant, outdoor bleibt der Korridor Standard. Regel in COACH_MEMORY: Intervall-Workouts bevorzugt `workout_steps` + `reps`.
**LIT 180W (Stefans Zustimmung):** Vorgabe von 55% (165W) auf **60% FTP = 180W** – das ist, was er real fährt (176–186W über sechs Rolleneinheiten). Sa 2h30 neu angelegt (ID 150663346, Load 90 statt 76). Neuer Eintrag in COACH_MEMORY, Abschnitt 6. Die `.zwo`-Dateien bleiben bei 55% und müssen bei Verwendung angepasst werden.
**Mi ohne Rad:** Mit dem ehrlichen LIT-Wert lag KW45 bei 365 TSS = +21% ggü. KW43 (302), über der Rampengrenze von +15%. Statt die lange Sa-Einheit zu kürzen entfällt die flexible 45-min-Rolle am Mi (ID 150663227 gelöscht); Kraft B bleibt am Mi auf einem Nicht-Lauftag, Do bleibt Ruhetag. **Woche jetzt 338 TSS = +12%**, Rad:Lauf 70:30 (vorher 74:26, Soll 65:35).
**Gelöschte Events:** 150658444 (Di alt), 150658471 (Mi LIT), 150658582 (Sa 165W), 150663109 (Di Description-Route v2), 150663227 (Mi LIT 180W). Die beiden ⛽-Fueling-Notes für Di und Sa stehen unverändert.

---

## 1. November 2026 – KW44 Retro + KW45 geplant (Block 1 Schwelle Woche 1)

**KW44 Retro:** 🟢 Kern 2/2 · Lauf 10,0 km (−19% unter der Grenze) · längster 5,6 km · Kadenz Easy 165 · Kraft 1/2 · keine Beschwerden. TSS 191/167. Entlastung hat gewirkt: ATL 46 → 32, TSB −13,5 → −1,2, HRV stabil 46–51. Kraft B zweimal verschoben und dann gestrichen – beide Male hing sie an einem Lauftag (Do nach dem Lauf satt/müde, Fr noch platt). Intervall-Check Mo: 5 statt 4 Steigerungen in 4:27–4:57 statt ~5:20/km.
**KW45 geplant:** Mo Easy 30min Kadenz 167 + Kraft A (ohne Beine) · Di 🎯 SwSp 3×15min 265–275W (Description-Route, einmal in icu öffnen) · Mi LIT 45min + Kraft B (komplett) · Do Ruhetag · Fr 🎯 Lauf-Schwelle 3×6min 6:30–6:45 (erster Schwellenreiz des Winters, HF bis 175–180) · Sa 🎯 LIT 2h30 · So Easy 30min. ICU-Soll 324, real erwartet ~340 (+13% ggü. KW43 302).
**Entscheidungen:** (1) Kraft an die Rolle statt an Lauftage – B liegt jetzt Mi, A/B 48h auseinander, A ohne Beine wegen Di-Qualität. (2) Lauf-Budget erlaubt nur 3 Läufe à 13,9 km → der Longrun wächst erst ab KW46; Rad:Lauf landet bei ~75:25 statt der geplanten 65:35, weil die km-Grenze schlägt. Das ist gewollt, nicht vergessen. (3) Kadenz-Ziel von 165 auf 167 angehoben (4 Wochen stabil auf 165). (4) Keine Steigerungen in KW45 – ab KW46 wieder, dann mit Tempovorgabe.
**Offen für Stefan:** LIT-Wattvorgabe generell von 55% (165W) auf 60% (180W) ziehen? Er fährt LIT faktisch bei 176–186W, dadurch rechnet ICU für die Sa-Einheit nur 76 statt der realen ~91 TSS – Plan und Dashboard-Soll liegen systematisch zu tief. Löschen/Ändern des bestehenden Sa-Workouts war in dieser Session nicht erlaubt (Berechtigung), die Einheit steht noch mit 165W.
**KW48-Stub** angelegt (Entlastung −50%, ~200 TSS).

---

## 29. Oktober 2026 – KW44 Do: Kern-Lauf ✅, Kraft B auf Fr

**Stefan:** Nach dem Lauf zu müde, erst mal essen (großer Hunger) – Kraft B heute nicht mehr, morgen nachholen.
**Daten:** 41min · 5,6 km · 7:20/km · Ø HF 162 / max 173 · Kadenz 165 · 53 TSS – sauber im Easy-Band, Kadenz-Ziel gehalten.
**Coach:** Kraft B (147957037 gelöscht) → Fr (149720947), **ohne Beinübungen**: Sa Umzug liefert die Beinlast. Kraft A Di → Fr = 72h Abstand. Mi bleibt Ruhetag unter der Woche. Noch platt am Fr → ersatzlos streichen. Hunger nach dem Lauf am Nachmittag = zweites Mal diese Woche (Mo schon hungrig) → Snack 60–90min vor Nachmittagsläufen.

---

## 27. Oktober 2026 – Dashboard-Fix: Kombi-Tage (Ausdauer + Kraft)

**Stefan:** Di beide Einheiten gemacht, Anzeige komisch – grauer Punkt, Rolle als oranges „+“.
**Ursache:** Zwei Dinge. (1) Timing: Kraft A lag um 19:00:41 in icu, der Build lief 19:01:14 – 33 s zu knapp, die Kraft fehlte im Build. (2) Echter Bug in `generate.py`: `is_kraft` wurde schon wahr, sobald irgendwo ein 💪 im Text stand. Kombi-Tage („🚴 LIT-1h + 💪 Kraft A“) galten damit als reine Kraft-Tage → `_plan_sport()` suchte WeightTraining, die 1h-Rolle (35 TSS) landete als Bonus-„+“, die 26min-Kraft (4 TSS) als Plan-Erfüllung, Hantel-Icon statt Rad.
**Fix (Stefans Entscheidung):** Ausdauer schlägt Kraft. Nur reine Kraft-Tage sind Kraft-Tage; an Kombi-Tagen ist Rad bzw. Lauf die Haupteinheit, die Kraft läuft als „+“ mit. Di jetzt: ✅ erledigt · Rad-Icon · Split 35 + 4. Betrifft auch alle Lauf+Kraft-Tage (Do). 7 neue Tests, Suite 131 grün.

---

## 26. Oktober 2026 – KW44 Mo: Lauf zäh, Kraft A auf Di

**Stefan:** Lauf direkt nach der Arbeit, hungrig, nur ein Cookie ~5min vorher · HF „all over the place“, auch bei gewohnten Paces · Kadenz ständig bewusst halten müssen · Workout vorher nicht in icu geöffnet → keine Intervalle auf der Uhr, nach App gelaufen · Kraft heute nicht mehr.
**Daten:** 31min · 4,4 km · 7:07/km · Ø HF 168 / max 193 · Kadenz 165 · 44 TSS. Vergleich 14.10. (Easy 40 + 6 Steigerungen): 7:01 · Ø 166 / max 187 · 165 spm → im normalen Band, Ø +2 bpm. Confounder: nüchtern/Zucker kurz vorher, nach Arbeitstag, Steigerungen im Schnitt. Max 193 ist echt (Stefan: Sensor passte) – COROS-Runden: Easy-Teil 24:40 @ 7:21 · HF 164 (152→172 Drift) · Kadenz 166 · dann **5 Steigerungen** à ~75 m in 4:27–4:57/km (geplant ~5:20, 4) · Kadenz 168–177 · HF stieg über die 40s-Pausen von 174 auf 187–193. Coach hatte das vorschnell als Sensorfehler gedeutet – korrigiert, COACH_MEMORY ergänzt.
**Coach:** Kein Fitnesssignal (Einzellauf mit Confoundern). Kadenz 165 trotz schlechtem Tag gehalten = Fortschritt. Kraft A (147957030 gelöscht) → Di nach LIT 1h (148593885), Kraft B Do bleibt (48h Abstand). Pre-Run-Snack-Tipp: 60–90min vorher etwas Kleines statt Zucker direkt davor.

---

## 26. Oktober 2026 – HF-160-Check gestrichen

**Stefan:** Ein Einzellauf an einem Tag zeigt die Entwicklung schlechter als das Dashboard-Chart über viele Läufe; echte Testwerte wären 5/10 km all-out.
**Coach:** Zugestimmt – das Chart (HF 157–163, ab Min 10, ohne Pendelläufe) macht jeden Easy-Lauf zum Mini-Check, ein Einzeltest streut ±10 s/km mit der Tagesform. HF 160 misst Ökonomie, 5/10 km die Schwellenleistung – beide Zeitläufe stehen schon (KW01, KW09). Kein zusätzlicher All-out in der Entlastungswoche.
**Mit Zustimmung geändert:** `periodisierung.md` (KW44-Zeile, Testfenster) · `langfristplan.md` (Messgrößen, Lauftests) · `modules/checks.md` · `modules/retro.md` · COACH_MEMORY (Realitätscheck, Abschnitt 7). KW44 Do → Easy 40min Kadenz 165 + Kraft B (icu 147957036 umbenannt/umgebaut).

---

## 26. Oktober 2026 – KW44 LIT 1h30 auf So

**Stefan:** Umzug ist Sa Nachmittag, schnell erledigt → Einheit auf So.
**Coach:** LIT 1h30 (147957039) + Fueling-Note (147957045) per API auf 1.11. verschoben, Beschreibung angepasst. Sa kein Training.

---

## 25. Oktober 2026 – KW43 Retro + KW44 geplant

🟡 Kern 3/3 · Lauf 12,3 km (+16%, Grenze 13,6) · längster 6,7 km (+20%, geplant 6,2) · Kadenz Easy 165 · Kraft 0/2 · SwSp 3×12 @ 267W mit RPE 5, Sa LIT 2h30 IF 0,60 – Kern und Kadenz sitzen, Kraft fiel komplett aus (Fr nach dem Lauf, So „kein Training mehr“).

**Stefan:** So nur Spaziergang · KW44 keine zeitliche Einschränkung · am WE Umzugshilfe, Tag noch offen.
**Daten:** Readiness 88 🟢 (HRV 60, 7d-Ø 51,0, Normal 46–55 · RP 55 · Schlaf 10,1h) · CTL 32,7 · ATL 46,2 · TSB −13,5 · ACWR 1,41 (CTL < 35, Readiness grün → kein Deload-Signal, Entlastung ist ohnehin geplant) · Gewicht 30d 93,8 (kein Update).
**KW44 (Entlastung, ~165 TSS = −45% ggü. 302):** Mo Easy 30 + 4 Steigerungen + Kraft A (2 Sätze) · Di LIT 1h · Mi Ruhetag · **Do HF-160-Check** (🎯, aus dem So-Stub vorgezogen – nach einem Umzugstag wäre er nicht vergleichbar) + Kraft B (2 Sätze) · Fr Ruhetag · **Sa LIT 1h30** (🎯, rutscht auf den umzugsfreien Tag, bei zwei Umzugstagen ersatzlos) · So Umzug/frei. Lauf ~9,5 km. Kraft bewusst an Laufeinheiten unter der Woche gehängt.
intervals.icu: 147957027 (Mo Lauf) · 147957030 (Kraft A) · 147957032 (Di LIT 1h) · 147957036 (Do HF-160-Check, 30min @ 86–87% LTHR) · 147957037 (Kraft B) · 147957039 (Sa LIT 1h30) + Fueling-Note. Alle Description-Route → einmal öffnen. Stubs KW46/47 angelegt (Standardwoche als Rahmen – reine `–`-Tage bricht der Parser).

---

## 23. Oktober 2026 – Étape: Saisonplan + Laufen 2027

**Stefan:** (1) `periodisierung.md` auf die Étape anpassen: ja. (2) Laufen: „finde langsam Spaß am Laufen“, will kontinuierlich besser werden – in der Event-Vorbereitung zurückfahren ok, aber März ist zu früh.
**Coach:** `periodisierung.md` – nur Kopf, Auftrag, Events-Zeile, 10km-Benchmark-Text; Blöcke unverändert. `langfristplan.md` → Laufen 2027: KW10–17 weiter 3 Läufe/~28–32 km/~65:35, erst KW18–26 auf 2–3 Läufe/~20–25 km/~75:25 mit 1 Qualität, ab KW28 wieder hoch. COACH_MEMORY Abschnitt 7 (Rad:Lauf-Split) ergänzt.

---

## 23. Oktober 2026 – Hauptevent 2027: L'Étape du Tour

**Stefan:** angemeldet für die **Étape du Tour 2027, So 11.7.2027** (Cluses → Les Saisies, 154 km, ~4.850 Hm) – Hauptevent 2027. Ötztaler-Verlosung folgt, Ausgang offen.
**Coach:** Event in `athlete/profil.md` (Event-Kalender, autoritativ), `CLAUDE.md`, `COACH_MEMORY.md` (Abschnitt 7) eingetragen · Rückwärtsrechnung als Rahmen in `planung/langfristplan.md` → „Saison 2027". Winterplan bis KW09 bleibt unverändert – FTP, CTL und Laufaufbau zahlen direkt auf die Étape ein. `periodisierung.md` nicht angefasst (Zustimmung nötig): die Zeilen „kein Zielrennen" / „Events: keine geplant" sind veraltet, die Anpassung ist Stefan vorgeschlagen. Ötztaler erst einplanen, wenn gezogen.

---

## 20. Oktober 2026 – KW43 Kraft A auf So

**Stefan:** Di keine Zeit für Kraft, will es diese Woche nachholen.
**Coach:** Kraft B bleibt Fr nach dem Easy-Lauf, Kraft A wandert auf So (≥ 48h Abstand, Beinübungen wieder drin, Mo Ruhetag). Do wäre nur 24h vor B gewesen. intervals.icu 145801180 auf 25.10. verschoben.

---

## 18. Oktober 2026 – Indoor-App: MyWhoosh statt Tacx-App

**Stefan:** Tacx-App ist zu oft abgebrochen (u.a. KW42 Di SwSp) → fährt seit Sa 17.10. mit MyWhoosh. COACH_MEMORY (Geräte, FTP-Liste, Zustellung) und `athlete/profil.md` nachgezogen. Tacx-Regeln für Workoutnamen/Zeile 1 gelten vorsichtshalber weiter.

---

## 18. Oktober 2026 – KW42 Retro + KW43 geplant

🟡 Kern 2/3 · Lauf 10,6 km (Grenze 16,5) · längster 5,6 km · Kadenz Easy ~165 · Kraft 1/2 · Fr-Lauf, Kraft B und der auf So verschobene Lauf wegen Kränkeln ausgefallen – SwSp 3×10 @ 267W und Sa LIT 2h12 (186W, HF 145, IF 0,62) sauber.

**Stefan:** So-Lauf entfällt, noch leicht kränklich, „nichts wildes“ → KW43 wie geplant. Mo Abend keine Zeit · Di nur kurz/ab ~21 Uhr · Mi–Fr normal · Sa 2–2,5h indoor · So wahrscheinlich.
**Daten:** Readiness 84 🟢 (HRV 52, 7d-Ø 50,0, Normal 47–56 · RP 56 · Schlaf 8,6h) · CTL 30,9 · ATL 41,9 · TSB −11,0 · ACWR 1,36 · Gewicht 30d 93,8 (kein Update). Kein Deload-Signal, objektiv kein Infektmuster → kein Krank-Modus.
**KW43:** Mo Ruhetag · Di Kraft A ohne Beine · **Mi SwSp 3×12 @ 267W** (🎯, von Di) · Do Easy 40 + 6 Steigerungen · **Fr Easy 45 Kadenz** (🎯) + Kraft B · **Sa LIT 2h30** (🎯, statt 2h45 – Stefans Zeitfenster) · So LIT 1h optional → ~305 TSS (+11% ggü. Ist 274).
**Lauf-Budget neu gerechnet:** aus dem Ist 10,6 km → Grenze ~13,6 km (Dashboard-Formel). Ab 21.10. fällt der Seelauf aus dem 30-Tage-Fenster → längster Lauf max. ~6,2 km. Der Vorentwurf (3 Läufe, ~18 km, längster ~7 km) hätte beides gerissen → 2 Läufe, ~11,8 km; der Mo-Lauf entfällt ersatzlos.
intervals.icu: So-Lauf 145177029 gelöscht · 145801180 (Kraft A) · 145801181 (SwSp 3×12, Description-Route + Fueling) · 145801183 (Do) · 145801184 (Fr Lauf) · 145801185 (Kraft B) · 145801187 (Sa LIT 2h30 + Fueling) · 145801190 (So LIT 1h). Description-Route-Workouts brauchen einmal Öffnen in intervals.icu → ICU-TSS danach in kw43.md übernehmen (bisher Schätzwerte).

---

## 16. Oktober 2026 – KW42 Fr kränklich, Lauf auf So

**Stefan:** Fühlt sich heute (Tag 1) diffus kränklich, „nicht bereit, will nichts riskieren“. Kein Fieber genannt, keine konkreten Symptome.
**Daten:** Readiness 80 🟢 · HRV 52 (Normal 47–56) · RP 54 → objektiv unauffällig, eher Frühphase oder nur leicht.
**Entscheidung (Stefan):** Fr Easy 45 Kern → **So vor dem Biathlon, optional** · Sa LIT 2h15 bleibt stehen · Kraft B entfällt ersatzlos (flexibel). Kein voller Krank-Modus, solange es diffus bleibt.
**Coach:** Sa nur fahren, wenn es nicht schlechter wird (kein Fieber, nichts unterhalb des Halses) – sonst Sa Ruhe und melden, dann Krank-Modus mit Rampe. Lauf-Budget unverändert (~16 km). intervals.icu: Fr-Lauf + Kraft B gelöscht, So-Lauf neu angelegt.

---

## 14. Oktober 2026 – KW43/44 auf ICU-Skala korrigiert

**Stefan:** KW42 landet bei ~294 TSS, KW43 steht mit 278 im Plan – passt nicht zur Rampe.
**Coach:** Stimmt. Der KW43-Stub stammte noch aus dem Saisonplan (rTSS-Schätzskala 170/241/278). Seit KW42 rechnet die Datei mit den intervals.icu-Werten (SwSp mit 34min Ein-/Ausfahren 81 statt 65, Läufe ~1,1 TSS/min) → derselbe Plan liegt ~20% höher. Zusätzlich hätte der Stub das Lauf-Budget gesprengt (4 Läufe = 180min ≈ 25 km bei Grenze ~18,5).
**KW43 neu:** Mo Easy 40 + Kraft A (43) · **Di SwSp 3×12** (🎯, 86) · Mi Easy 40 + 6 Steigerungen (45) · Do Ruhetag · **Fr Easy 50 Kadenz** (🎯, längster Lauf ~7 km, 54) + Kraft B · **Sa LIT 2h45** (🎯, 99) · So Ruhetag → **~327 (+11%)**, ~6h25 + Kraft, Lauf ~18 km. Workouts werden nach der KW42-Retro angelegt.
**KW44** auf ICU-Skala nachgezogen: Inhalt unverändert, 148 → ~194 (−40%).
**Saisonplan angepasst (Stefans Zustimmung, „so wie es am Ende auch sein soll und wird“):** Ziel-TSS in `periodisierung.md` auf ICU-Skala – Block 1 340/370/400 · KW48 ~200 · Block 2 420/440/460 · Übergang ~240 · KW01 ~330 · Block 3 470/490/510 (durch 9–10h gedeckelt statt ×1,2) · KW05 ~280 · Block 4 490/510/500 · KW09 ~350. Gegenprobe: ~70 TSS/Tag im Januar ergibt CTL 60–68 = Saisonziel. KW45-Stub 270 → 340.

## 14. Oktober 2026 – KW42 Mi: Easy + Steigerungen, HF höher

**Stefan:** HF höher als sonst – Ermüdung von gestern oder zu schnell angegangen? Verbesserung im HF-160-Chart sichtbar.
**Streams:** 40min / 5,6 km · Easy-Teil (0–32 min) ~7:25/km @ HF 159–169, Kadenz 165–167 · Steigerungen 6×~20s @ 4:47–5:39, 171–179 spm, HF-Peaks 182–187 → Ø HF 166 ist durch die Steigerungen hochgezogen. Mo zum Vergleich: ~7:00 @ 160–165.
**Coach:** Nicht zu schnell angegangen (Start 7:11 @ 147, Easy-Teil langsamer als Mo). Plausibel ist der Vortag: erste SwSp-Einheit, HRV heute 43 (−1,9 SD), RP 57 (+2), TSB −14,8, Readiness 68 🟡. Ein Datenpunkt mit Confounder → keine Fitnessaussage, nicht gegen den HF-160-Trend werten. Do Ruhetag passt, Fr Easy 45 (🎯 Kern) wie geplant. Lauf-km KW42: 10,6 von max. ~16,5.

---

## 12. Oktober 2026 – Readiness-Formel entschärft

Stefan: Readiness „seit der Umstellung bodenlos“. Nachgerechnet: COROS-Umstellung ändert praktisch nichts (HRV/RP identisch mit icu, nur Schlaf = echte Schlafzeit, ≤2 Punkte). Ursache war der 7-Tage-Trend: HRV gegen SD/2, RP-Differenz ×2 → HRV-7d-Ø 48,7 bei Normal 47–57 (COROS „Normal“) ergab 30 Punkte. Jetzt volle SD bzw. echte bpm-Differenz (`generate.py` + MCP `computeReadiness`). Effekt 12.10.: **67 → 79**, 8.–10.10.: 72–74 → 76–77. Warn-Cap (HRV < −2,5 SD, RP > +7) unverändert.

## 11. Oktober 2026 – KW41 Retro + KW42 geplant

🟢 Kern 2/2 · Lauf 13,5 km (Grenze ~14) · längster 5,1 km · Kadenz Easy 164 · Kraft – (London optional) · So LIT 2h ruhig (181W @ HF 136, IF 0,60) – nach 8 Tagen ohne Rad nichts verloren.

**Stefan:** So 18.10. kein Training (Biathlon zuschauen) · Wetter schlecht → Rad indoor, Laufen auch bei Regen · sonst frei.
**Daten:** Readiness 72 🟡 (seit 7.10. 72–78, HRV-Delle London 44–49, heute 52 = Normalbereich, RP +0,1, Gefühl 1/4) · CTL 28,3 · ATL 35,9 · TSB −7,6 · ACWR 1,27 · Gewicht 30d 93,7 (kein Update). Kein Deload-Signal; Delle passt zu Reise + viel Gehen.
**KW42:** Mo Easy 35 + Kraft A · **Di SwSp 3×10 @ 267W** (🎯, SwSp_3x10.zwo) · Mi Easy 40 + 6 Steigerungen · Do Ruhetag · **Fr Easy 45 Kadenz** (🎯, längster Lauf) + Kraft B · **Sa LIT 2h15** (🎯, Rolle) · So frei. Lauf ~16 km bei Grenze 16,5. Der So-Lauf aus dem Vorentwurf entfällt ersatzlos, Sa bleibt bei 2h15 (nicht verlängert, kein Nachholen).
**Nachtrag:** Mi-Steigerungen liefen nur 1× (fehlende Leerzeile vor `6x`), per API korrigiert → 6×20s, 40min. Regel in COACH_MEMORY.
**TSS:** ICU-Load 294 statt 241 (Saisonplan). Grund: SwSp_3x10 hat 34min Ein-/Ausfahren → ICU 81 statt geschätzt 65; Läufe bewertet ICU höher als die rTSS-Tabelle (35min 38, 45min 49). Volumen in Stunden ~5h45 + Kraft – im Rahmen der Rampe.
intervals.icu: 143497069 (Mo Lauf) · 143497072 (Kraft A) · 143497075 (SwSp + Fueling) · 143497181 (Mi, Description-Route) · 143497186 (Fr Lauf) · 143497187 (Kraft B) · 143497280 (Sa LIT, Description-Route + Fueling). KW40 ohne Retro mit archiviert, Stub KW45 angelegt.

---

## 9. Oktober 2026 – KW41 Fr: Lauf ausgelassen, Sa optional

**Stefan:** Heute zu stressig zum Laufen – vielleicht morgen vor dem Flug.
**Coach:** Passt. Der Do-Lauf (Kern) ist erledigt: 35min / 5,1 km @ 6:51, HF 163, Kadenz 165. Fr ist flexibel → ersatzlos. Sa optional 30–35min easy vor dem Flug (LHR 13:35), nur wenn es ohne Hetze geht. Lauf-km KW41: 9,3 von max. ~14. Readiness 74 🟡 (RP +3, HRV im Normalbereich), Gefühl durchweg gut – kein Grund zur Sorge, aber auch kein Grund, etwas nachzuholen. So LIT 2h bleibt Kern.

---

## 6. Oktober 2026 – KW41 Di: Lauf mit 1-min-Intervallen

30min / 4,2 km · Readiness 92 🟢. **Auswertung aus den Streams (intervals.icu-API):** 12min easy @ ~7:15, HF 159, 163 spm · dann 5×~1min mit 2–3min Trab: 5:25 · 5:22 · ~6:15 (bergauf, laut Stefan) · 5:29 · ~5:45 – also VO2max-Tempo (Z4 5:25–6:10), nicht das vorgeschlagene „zügig" 6:15–6:40. HF-Peaks 182 · 182 · 183 · 186 · 186, Pausen-HF steigt von 166 auf 174 → kumulativ, aber kontrolliert. **Kadenz in den Intervallen 170–177 spm** (Rennen @ 6:31: 154) – die hohe Frequenz ist da, sobald das Tempo steigt. Fahrtspiel der Woche erledigt, Rest easy. Lauf-km KW41: 4,2 von max. ~14.
Coach-Fehler: erst behauptet, Intervalle seien nicht auswertbar – die API-Streams sind in der Cloud-Session per `INTERVALS_API_KEY` erreichbar → COACH_MEMORY Abschnitt 5.

---

## 4. Oktober 2026 – KW41 London: Woche nach Gefühl

**Stefan:** Morgens laufen geht in London gut, Mo nicht (24k Schritte am Tag, viel Bewegung im Urlaub). Kraft B heute ausgelassen („keine Lust, passt auch"). KW41 ohne konkrete Workouts: laufen an den Tagen, an denen es passt, HF-Cap 165, evtl. Intervalle zum Spaß.
**Coach:** Einverstanden. Leitplanken statt Workouts: 3 Läufe à 30–40min, max. ~14 km (Vorwoche 7,8 km, Ø 4 Wochen ~11,5 km), Mo frei wegen der Gehbelastung. Intervalle 1× ok als lockeres Fahrtspiel (6×1min zügig ~6:15–6:40, 1min Trab), keine Ausbelastung – die Rampe bleibt formal ohne Lauf-Qualität, ein spielerischer Reiz stört sie nicht. Kraft in London optional. Kern: ein Lauf (Do) + So LIT-2h.
So-Lauf London: 31min / 4,2 km @ 7:23, HF 158, Kadenz 164 – Kadenz sitzt jetzt auch ohne Druck nah am Ziel.
intervals.icu: Läufe bewusst nicht angelegt. **Nachtrag:** So LIT 2h angelegt (ID 141437034, 160–200W, Description-Route) + Fueling-Note 40g/h. ICU-Load 70 statt geschätzt 55 → Plan-TSS übernommen.

---

## 1. Oktober 2026 – Rad-Qualität ab KW42 statt KW43

**Stefan:** Will nach London direkt wieder mit Intervallen starten, „außer du sagst, das muss sein".
**Coach:** Muss nicht – die Rampe ohne Qualität schützt das Laufgewebe, nicht das Rad. Sweetspot statt VO2max (bei CTL 27 der beste Hebel, HIT kommt in Block 2). Laufen bleibt bis KW45 Easy (Volumen ~13 km/Woche + Kadenz-Projekt).
**Periodisierung geändert (mit Stefans Zustimmung):** KW42 Di SwSp 3×10 @ 267W (statt LIT 1h15) · KW43 Di SwSp 3×12 (statt 3×10) · Block 1 KW45 unverändert ab 3×15. Ziel-TSS Rampe 170 / 241 / 278.

---

## 1. Oktober 2026 – FTP-Baseline KW40: 300W (geschätzt)

**Test (Do, Tarmac/XCadey auf dem Flux, kein ERG):** Readiness 90 🟢 · Warmfahr-Stufen XCadey 147/174/205/237W · **3min All-Out 441W** (30s-Abschnitte 448·445·431·437·435·451, sauber gepaced) · 10min All-Out nach **2:01 @ 328W** abgebrochen (HF 180, max HF 199).
**Stefan:** „Für 10 Minuten hat mir heute die mentale Power gefehlt.“ Er ist sicher, dass er die 2 min auch über 10 min gehalten hätte. → **FTP 300W als Ausnahme übernommen, 10min-Wert geschätzt** (≈333W × 0,90). Coach-Rechnung aus 328W wäre 295W gewesen; Stefan setzt 300W.
**Kennzahlen:** 3,21 W/kg @ 93,6 kg · CP ~287W / W' ~27,8 kJ (rechnerisch) · vorher 305W (4iiii, 4.4.2026 – nicht vergleichbar). Winterziel +8–12 % → ~325–335W bis KW09/27.
**Offset Tacx ÷ XCadey** (sekundengenau aus beiden Aufzeichnungen, Versatz 2 s): Stufen 1,03–1,05 · 3min 1,01 · 10-min-Versuch 0,99 · Ausfahren 0,99 → **Faktor 1,0**, Indoor-Watt = XCadey-Watt.
**Neue Regel (Stefan):** Tests künftig **nur am Wochenende**, werktags nach der Arbeit mental zu zehrend → `COACH_MEMORY.md`, KW01/KW09-Tests in Periodisierung und Langfristplan auf Sa/So gelegt.
**Umgesetzt:** Zonen + Zielwatt in `profil.md`, Dashboard-Zonen (`generate.py`), `fortschritt.md` (FTP-Verlauf, Power-PR-Referenz auf XCadey zurückgesetzt, CP/W'), CLAUDE.md, KW40 (Do ✅, Sa 160–200W). intervals.icu: Tacx-Aufzeichnung gelöscht (Doppelzählung), Sa-Workout Zeile 1 auf 160–200W. **Nachtrag Stefan:** FTP 300W in DURA und Tacx-App gesetzt. Ab sofort nur noch DURA (outdoor) und Tacx-App (indoor), MyWhoosh nicht mehr.

---

## 30. September 2026 – FTP-Test-Protokoll angepasst

**Stefan:** Fragt, ob der Testaufbau so Sinn ergibt („sieht irgendwie komisch aus").
**Coach:** Stufen fürs Warmfahren bleiben, weil sie den Offset-Faktor bei niedriger Last liefern. Zwei Änderungen: 3min locker zwischen der 245-W-Stufe und dem 3-min-All-Out, und die Pause zwischen den All-Outs von 5 auf **10min** verlängert. Nach 5min ist W' nicht zurück, die 10min (→ FTP und CP) fielen sonst zu tief aus. Vergleichbarkeit mit April geht nicht verloren, denn mit XCadey statt 4iiii ist das ohnehin ein neuer Nullpunkt. Abbruchregel aus der Description entfernt (Regel 28.9.). Protokoll gilt für alle Wintertests (KW40/KW01/KW09).
intervals.icu: Workout neu angelegt (ID 140289502, ~58min), altes gelöscht, Fueling-Note bleibt.

---

## 28. September 2026 – Mo-Lauf als Pendellauf mit Rucksack

**Stefan:** Heimweg von der Arbeit mit Rucksack gelaufen, schwerer als sonst, „vielleicht nicht die beste Referenz, aber Training erledigt. Wenn Rucksack dabei war, sage ich es dazu."
28min / 3,6 km @ 7:38, HF 162 (max 174), Kadenz 162. Kraft A 17min. Kern Mo ✅. Neue Regel in `COACH_MEMORY.md` (Pendellauf = Confounder). Im Dashboard werden Läufe mit „Pendel"/„Rucksack" im Namen nicht mehr im HF-160-Chart gezählt.

---

## 28. September 2026 – Lauf-ABC wieder gestrichen

**Stefan:** „gefällt mir nicht so, lass uns das Lauf-ABC nicht machen." → aus Profil, Plänen KW40–44, Periodisierung, Langfristplan, Skill und intervals.icu (Mo-Lauf) entfernt. Steigerungen bleiben wie vorher. In `COACH_MEMORY.md` als „nicht wieder vorschlagen" vermerkt. Kraft A/B bleibt unverändert.
*Athletenprofil → `athlete/profil.md` | Periodisierung → `planung/periodisierung.md`*

---

## 28. September 2026 – Kraft neu aufgesetzt · Lauf-ABC · beschwerdefrei als Standard

**Stefan:** fragt nach Lauf-ABC und woher die „Lauf-Athletik" kommt – sein ursprünglicher Gedanke beim Krafttraining war **Oberkörper**, nicht nur Beine + Core. Ziel: optisch, sich besser fühlen mit mehr Muskelmasse am OK. Equipment: 2 KH bis 10 kg, Bänder, Outdoor-Klimmzugstange in der Nähe (schafft aktuell keinen Klimmzug).
**Eingeräumt:** Die Lauf-Athletik stammt vom Coach (Saisonplanung 21.9., Begründung MTSS + Laufvolumen). Die Ganzkörper-Einheit stand dort nur als „optional, wenn Stefan sie erwähnt" – damit war sein eigentliches Ziel untergegangen. Außerdem existierten drei verschiedene Übungslisten (Profil, KW41, Workout-Index).
**Stefan zu Beschwerden:** Wade wieder völlig okay, Nacken zu 95% kein Thema → **nicht mehr mit Schmerzen planen**, er meldet sich wie bei jeder Verletzung. Nachfragen ok, Standard ist „keine Probleme".
**Neu:**
- **Kraft A (Drücken) / B (Ziehen)** 2×/Woche, je ~30–35min, Sätze 1–2 Wdh vor dem Versagen, ~10 harte Sätze pro Muskelgruppe/Woche, Läufer-Beinübungen am Ende · Nebenziel erster Klimmzug bis KW09/27 · Reise-Variante mit Bändern (London: Bänder mitnehmen).
- **Lauf-ABC** 2×/Woche, ~8min im Lauf nach dem Einlaufen + Steigerungen – Technik-Werkzeug fürs Kadenz-Projekt.
- Abbruch-/Wadenregeln aus Plänen, Skill, Retro (Kennzahl „Athletik" → „Kraft", „Wade/Nacken" → „Beschwerden nur auf Meldung") und Workout-Beschreibungen entfernt.
**KW40:** Mo Kraft A Einstieg (3 Wdh Reserve, ohne Beine wegen FTP-Test Do) + ABC im Lauf · So London Kraft B mit Bändern. In intervals.icu neu angelegt, alte Athletik-Einheiten gelöscht. KW41–44 nachgezogen.
→ `athlete/profil.md` (einzige Quelle für die Übungen), `COACH_MEMORY.md`, `CLAUDE.md`, `periodisierung.md` (Standardwoche, Kraft-Zeile – mit Stefans Zustimmung im Gespräch), `langfristplan.md`, Coach-Skill + Module, `workout_index.md`.

---

## 27. September 2026 – KW39 Retro + KW40 geplant

🟢 Kern 3/3 · Lauf 8,0 km (−42%) · Kadenz Easy 163 (So **166**) · Athletik 1/1 · Mehrbelastung 324 / 245 TSS (Urlaub, bewusst) · Grauzone ~15% durch Hügel in den LIT-Fahrten.

**Stefan:** Mo nur morgens · Sa ca. 1h Sport vor dem Abflug · sonst frei.
**Daten:** Readiness 95 🟢 (7 Tage 93–100) · CTL 27,1 · ATL 46,2 · TSB −19,0 · ACWR 1,7 (bei CTL < 35 und grüner Readiness kein Deload-Signal) · Gewicht 30d 93,7 kg (kein Update, < 0,5 kg).
**KW40:** Mo Easy 35min + Athletik (morgens, 🎯) · Di LIT 1h · Mi Vorbelastung 45min 3×1min · **Do FTP-Test** (🎯) · Fr Ruhetag · Sa LIT 1h vor dem Flug (🎯, reisebedingt kurz) · So London Easy 35min + Athletik im Zimmer. ~270 TSS statt ~195 laut Saisonplan (KW39 war 324 statt 75), Lauf 9,3 km bei Grenze 11,3.
**Abweichung vom Test-Modul:** T-3 (Mo) Easy-Lauf statt Ruhetag, Ruhetag auf T+1 (Fr) – drei Tage ohne Qualität bleiben, Stefan wollte Mo trainieren.
**KW41 nachgezogen:** Läufe 3×40min → 35/30/35min, sonst läge die Woche über der +3-km-Grenze (Basis ~10,3 → max. ~13,3 km).

---

## 26. September 2026 – KW39 Sa-Lauf auf So verschoben

**Stefan:** heute müde, keine Lust auf den Lauf · abends Autofahrt Kroatien → München · So daheim.
**Daten:** Readiness 97 🟢 (HRV 54, RP 55, Schlaf 9,3h, Ermüdung subjektiv 2/4) · TSB −21,6 nach 4 Radtagen.
**Entscheidung:** Bonus-Lauf + erste Lauf-Athletik Sa → So. Flexible Einheit, Streichen wäre auch ok – aber So passt: Mo Ruhetag, Test erst Do, 30min easy stören nicht. Sa = Ruhetag + Reise. Nach später Ankunft/kurzer Nacht fällt So ersatzlos weg.

---

## 25. September 2026 – KW39 Sa: Bonus-Lauf freigegeben

**Stefan:** fühlt sich gut, fragt nach 30min Lauf am Sa. **Daten:** Readiness 100 🟢 (HRV 57, RP 54, Schlaf 9h, subjektiv alles niedrig) · TSB −23,6 nach 4 Radtagen (Mi–Fr 239 TSS, Fr 5×5 RPE 4) · Lauf Di 22.9. 30min @ 7:32, HF 155, **160 spm**, Wade unauffällig.
**Entscheidung:** Sa-Bonus als Lauf statt Rad – Beine vom Rad müde, Laufen ist Abwechslung und bringt die Kadenzarbeit. Easy 30min, Kadenz 165 nach Gefühl, HF-Cap 165 + erste Lauf-Athletik (15min, Eigengewicht, 2×12). Lauf-km KW39 damit ~8 km. So bleibt Ruhetag.

---

## 24. September 2026 – System-Aufräumen: Memory, Skill, Retro, Kern-Einheiten

**Anlass:** Stefan wollte das Coaching „auf den Prüfstand“. Befund: `COACH_MEMORY.md` enthielt sich widersprechende
Regeln (Metronom ja/nein, ERG-Formate zurückgenommen und trotzdem noch gültig, FTP-Testaufbau offen/entschieden,
Kadenzziel 155–165 vs. 165–170, doppelte Absätze, beantwortete Fragen als „offen“). Der Coach-Skill (1.366 Zeilen)
nannte noch RadRace als Ziel, lud die Memory nicht und widersprach ihr mehrfach (Emojis im Workoutnamen, Kraft
„nicht aktiv einplanen“, Schwelle 6:03, FTP-Test „outdoor/4iiii“).

**Stefans Entscheidungen:**
| Frage | Entscheidung |
|---|---|
| FTP-Testaufbau | Tarmac mit XCadey auf den Flux · XCadey → DURA + Tacx-App parallel · kein ERG → FTP + Offset-Faktor aus einer Einheit |
| Kadenz-Rückmeldung | **nach Gefühl** – kein Metronom, keine Musik, kein Alarm |
| Wochen-Retro | Note aus Kern-Einheiten, Lauf-km (+10%), längstem Lauf (30-Tage-Regel), Kadenz Easy, Athletik, Wade/Nacken · TSS nur Info · Polarisation Rad + Lauf |
| Kern-Einheiten | **3 pro Woche**: Rad-Qualität · Lauf-Qualität · eine lange WE-Einheit – Kern wird verschoben, der Rest ist flexibel |
| Wade/Nacken-Wellness-Feld | nicht gewünscht |

**Umgesetzt:**
- `COACH_MEMORY.md` neu strukturiert (ein Thema = ein Eintrag, Pflegeregel oben, erledigte Entscheidungen als Tabelle, offene Punkte nur in Abschnitt 8).
- Coach-Skill in Kern (`SKILL.md`, 268 Zeilen) + Module `modules/retro.md`, `checks.md`, `krank.md`, `ftp-test.md`, `event.md` aufgeteilt. Pflicht-Ladetabelle im Kern, jeder Output nennt die gelesenen Module (`Module: …`).
- MCP `get_recent_activities` liefert jetzt IF, Kadenz (Lauf in spm – intervals.icu speichert Doppelschritte, 77 = 154 spm) und Lauf-Pace.
- KW33–37 und Rosenheimer-Raceplan ins Archiv, KW39 entdoppelt, KW40 mit Testaufbau + Stufen-Warmfahren, KW40/41 mit `🎯 Kern`.
- CLAUDE.md, `periodisierung.md`, `langfristplan.md`, `profil.md`, `fortschritt.md` auf denselben Stand gebracht.
- Korrektur nebenbei: TSB-Prognose im Taper rechnete mit falschen Abklingfaktoren (0,965/0,916 → richtig 0,976/0,867).

---

## 23. September 2026 – Reise angekündigt: London 3.–10.10.

**Stefan:** Sa 3.10. bis Sa 10.10. in London · **kein Rad** · Laufen möglich, eher morgens.

**Betroffen:** KW40 Sa (LIT-1h30) + So · KW41 Mo–Sa, davon Rad Di LIT-1h15 und Sa LIT-2h. Der FTP-Test Do 1.10. liegt **vor** der Reise und bleibt.

**Fachliche Leitplanke (Vorschlag):** Das fehlende Radvolumen wird **nicht** in Laufkilometer umgerechnet — die Wade (MTSS-Verdacht) verträgt keinen Sprung. London-Woche = Laufwoche mit Easy-Läufen morgens + Kadenz + Athletik, TSS bewusst unter Plan. Die Rampe startet dann nach der Rückkehr.

**Flüge (Stefan, 23.9.):** Hin Sa 3.10. MUC 16:00 (LH2478) · zurück Sa 10.10. LHR 13:35 (LH2475), Landung MUC ~16:30.

**Umbau:** KW40 Sa LIT-1h30 bleibt, vormittags vor dem Flug · So-Lauf in London. KW41: Läufe Mo/Mi/Fr morgens in London (der So-Lauf rückt auf Fr) · Di-Rad entfällt ersatzlos → Ruhetag · Sa Rückreise = Ruhetag · **LIT-2h von Sa auf So**. KW41-TSS ~151 statt ~195, Laufvolumen unverändert.

**Geklärt:** London = **Urlaub** · kein Gym/Laufband → Athletik als Körpergewicht-Programm im Zimmer, bei Regen wird trotzdem gelaufen. Stefan: „das wird schon".

---

## 21. September 2026 – Wintersaison 2026/27: Zielsetzung & Langfristplanung

**Stefans Auftrag:** Den Winter durchziehen, ~9–10h/Woche, **FTP und Laufleistung parallel** steigern.
Keine Events geplant — wenn, dann nur als Zwischenziele. „Im Fokus steht ganz klar kontinuierlich
besser werden." Zusätzlich: weniger langsame Läufe (orthopädisch teuer) und Tipps zur Krankheitsprävention.

**Ausgangslage:** CTL 23,3 · ATL 35,2 · TSB −11,9 · Readiness 76 🟡 · letzte 4 Wochen **~3,2h/Woche**.
9–10h ist damit eine Verdreifachung — die Rampe ist der eigentliche Plan, nicht die Zielstruktur.

### Entscheidungen (von Stefan bestätigt)

| Frage | Entscheidung |
|---|---|
| Zeitrahmen | werktags max. 90min (Ausnahme 2h), vor **oder** nach der Arbeit · Wochenende lang · Planung rollierend 1–2 Wochen im Voraus |
| Indoor | kein Problem, wetterabhängig |
| Rad:Lauf | **dynamisch**: 70:30 (Okt) → 65:35 (Nov) → 60:40 (ab Dez). Stefan wollte spontan 70:30, 60:40 akzeptiert, „wenn wir beides gut steigern" |
| Laufziel | **10km sub-60 im Frühjahr 2027** |
| Leistungsmessung | **Stefans Vorschlag übernommen:** S-Works einmalig auf die Rolle, 3+10min-Test, XCadey parallel zur Tacx → **ein FTP + ein Offset-Faktor**. Keine zwei parallel gepflegten FTP-Werte („wir müssen das nicht übertreiben, ich bin kein Profi") |

### Fachliche Klärung: langsames Laufen

Stefans Aussage bestätigt und diesmal vollständig begründet: Spitzenkraft pro Schritt ist nur eine von
drei Lastdimensionen; Bodenkontaktzeit und Soleus-Zeit-unter-Spannung steigen langsam, Knochenlast
akkumuliert hoch potenziert × Zyklen. Bei 140 spm und 94 kg ist **langsames Trotten sein teuerster
Laufmodus**. **Aber:** die Konsequenz ist nicht „mehr schnell" (Tibia-/Achilleslast skaliert mit Tempo,
~7–8× KG), sondern kein Junk-Trotten, Kadenz 165–170, aerobes Volumen vom Rad, jeder Lauf mit Zweck,
2×/Woche Athletik. Regeln in `langfristplan.md` (Abschnitt Laufbelastungs-Budget) und `COACH_MEMORY.md`.

### Krankheitsprävention → Planbestandteil

2026 ~4 Wochen durch Infekte verloren (KW16, ~10.–22.8.), beide mitten im Aufbau. Protokoll in
`langfristplan.md`: 3:1-Rhythmus mit echter Entlastungswoche, HRV-Gate, keine harte Einheit 48h nach
Reise/Schlafdefizit, KH während Einheiten >75min, Alkohol vor Schlüsselwochen, Vitamin-D-Wert messen,
Zinkacetat in den ersten 24h, Grippeimpfung, Handhygiene. Blöcke à 3 Wochen mit eigenem Abschluss,
damit eine verlorene Woche den Block nicht kippt.

### Geschriebene Dateien

- `planung/periodisierung.md` — **neuer Saisonplan Winter 26/27 (KW40–KW09)**, ersetzt den Frühjahrsplan KW14–27
- `planung/langfristplan.md` — überarbeitet: Dual-Ziel, Baseline-Reset FTP, Laufbelastungs-Budget, Krankheitsprävention, Leistungsmessung, neue Testfenster
- `athlete/profil.md` — Status 21.9., Wintersaison-Ziele, Event-Kalender (leer), Zeitrahmen 90min
- `planung/kw40.md` – `kw44.md` — Baseline-Woche + Rampe + Entlastung (validiert gegen den Dashboard-Parser)
- `COACH_MEMORY.md`, `CLAUDE.md` — Regeln und Schnellreferenz nachgezogen

### Nachtrag gleicher Tag – Rückfragen beantwortet

| Frage | Stefans Antwort | Konsequenz im Plan |
|---|---|---|
| Kraft | nur Eigengewicht + Widerstandsbänder | Lauf-Athletik 2×15min als Pflichtteil, Ganzkörper 1× optional · kein Maximalkraftprogramm · klar gesagt, dass Bänder die FTP kaum bewegen, KA auf der Rolle bleibt der Radkraftreiz |
| Infekt-Muster | keines erkennbar | keine Suche nach Einzelquelle · nur strukturelle Prävention · Vitamin-D-Messung bleibt Empfehlung, Wert unbekannt |
| Schuhe | zwei brauchbare Paare | Rotation läuft · Kilometerstand im Blick, bei 94 kg eher 500–700 km/Paar |
| Wade | zieht am 21.9. leicht nach dem Rennen | Unterscheidungsregel in `kw39.md`: diffuser Muskelkater = Lauf ok · punktueller Schienbeinkantenschmerz = kein Lauf, erst Fr, melden |
| Gewicht | „ggf. Richtung 90 kg, weniger nicht" | als **seine** Untergrenze notiert, kein Coach-Ziel, kein Ernährungsthema · Größenordnung einmal genannt (≈1–1,5 min auf 10 km) |
| Events | vorerst keine, auch kein Volkslauf | KW09-Benchmark läuft als eigener Zeitlauf auf Standardstrecke |
| Indoor | MyWhoosh + Tacx-App vorhanden, kein Laufband · **Nachtrag: ROAM ist abgegeben, ERG darüber lief schlecht — kommt nicht in Frage** | Steuerung/Aufzeichnung über MyWhoosh oder Tacx-App · welcher Weg strukturierte Workouts sauber abspielt, wird in KW41/42 getestet · Fallback: manuell nach Wattvorgabe |
| Indoor-Rad | **Canyon auf der Rolle hat keine Schaltung mehr** (ausgebaut) → ERG | **Korrektur am selben Tag:** Der Coach hatte daraus eigenmächtig eine Planregel gemacht (indoor nur 2–6-Minuten-Formate, 30/30 nur outdoor). Stefan: „Ich fahre schon ewig 30/30er auf der Rolle, das geht schon." → Regel zurückgenommen, Workout-Formate bleiben unverändert. Testaufbau (S-Works/Level vs. Canyon/ERG) ist **offen**, Stefans Entscheidung. Prozessregel in `COACH_MEMORY.md` ergänzt: keine Entscheidungen ohne vollständige Faktenlage. |
| Aufzeichnung Radleistung | **XCadey → COROS DURA · Rolle → Tacx-App** (Stefans Setup) | DURA-Datei ist maßgeblich, Tacx nur für den Offset-Faktor · eine der beiden Aufzeichnungen aus der Belastungsrechnung nehmen (sonst doppelte CTL/ATL) · **Test läuft nicht im ERG-Modus** (deckelt die Leistung) |

### Setup-Klärung (gleicher Tag, zweite Runde)

| Punkt | Stand |
|---|---|
| Workout-Zustellung | intervals.icu → Garmin Connect + COROS (automatisch) → **COROS Pace 3** (Lauf) und **COROS DURA** (Rad) · **Tacx-App am 21.9. verifiziert** (Stefan hat ein 5×5min-Workout dort geöffnet: Schritte, Balken, Startknopf da) |
| Befunde aus dem Zustelltest | 1) **Emojis** werden in der Tacx-App als `������` dargestellt → raus aus intervals.icu-Workoutnamen · 2) **nur die erste Description-Zeile** kommt an → Steueranweisung gehört in Zeile 1 · 3) **⚠️ Garmin Connect steht auf FTP 325**, intervals.icu auf 305 → ERG-Zielwatt ~7% zu hoch, nach dem KW40-Test überall angleichen |
| Indoor-App | bisher meist MyWhoosh, **Tacx-App bevorzugt** (einfacher) · Rolle max. **4h** |
| Outdoor im Winter | **selten**, nur Wochenende/Urlaub → Nov–Feb ist faktisch Rolle, auch die langen Einheiten |
| Uhr | **COROS Pace 3** (Modell stand vorher nicht im Repo — berechtigter Hinweis von Stefan) |
| Kadenz | **Stefan nutzt kein Metronom** — er läuft schneller und achtet nach Gefühl auf hohe Frequenz. Die „Metronom 160"-Vorgaben in KW37/38 waren eine Coach-Annahme. Heißt umgekehrt: die 160–163 im Training kamen **ohne Hilfsmittel** zustande. Rückmeldeweg für 165–170 ist offen, Stefan entscheidet |
| Schuhe | zwei Paar, je ~200 km — reichlich Reserve |
| Trainingstage | 5–6/Woche bestätigt |
| Vitamin D | keine Messung gewünscht → Thema geschlossen |
| Events | Formulierung korrigiert: **„aktuell keine geplant"** — es wird etwas kommen, steht nur noch nicht fest |

→ `langfristplan.md` (Kraft, Prävention, Gewicht), `periodisierung.md` (Rahmenbedingungen, Benchmark),
`profil.md` (Krafttraining, Gewichtsnotiz), `kw39.md` (Waden-Regel), `COACH_MEMORY.md` aktualisiert.

---


## 20. September 2026 – 🏁 Karlsfelder Seelauf: Zielrennen abgeschlossen

**Ergebnis:** 10-km-Split der Uhr **1:05:08 (6:31/km)** · gesamt 66:00 über 10,1 km Uhr-Distanz · Ø HF 183, max 196 · RPE 8 · 95 TSS. Offizielle Chip-Zeit noch nachzutragen.
**PR:** alte 10-km-Bestzeit 1:11:28 (18.3., Trainingslauf) → **−6:20 / 8,9% schneller**. Erster echter 10-km-Wettkampf.
**Ziel getroffen:** Korridor 6:30–6:40/km → ~66:00, gelaufen 6:31/km.

- **Stefans Zielzeit war richtig, meine Ableitung zu konservativ** (6:50/km aus dem 9.9.-Intervall = 20 sek/km daneben). Der Ableitungs-Datenpunkt war ein Intervalllauf mit Trabpausen bei ACWR 1,7 / TSB −15, zwei Tage nach 5,5h Rad — kein Renn-Setup. → in `COACH_MEMORY.md` übernommen.
- **HF-Gate war zu eng:** Regel "km 5 >182 bpm → auf 6:45 zurück" hätte das Rennen gebremst. Renn-Ø 183 über 66min, 41% der Zeit über 184 bpm, max 196 → Lauf-LTHR real eher **183–185** (gespeichert: 179), Lauf-HFmax deutlich über 196.
- **Schwellenpace 6:03/km ist zu schnell angesetzt** (Schätzwert vom Projektstart, nie durch Wettkampf belegt). Ein 10-km-Maximalwettkampf läuft ≈ auf Schwellenniveau → real ≈ **6:28/km**. Folgen: rTSS aller Läufe zu niedrig (Rennen 95 statt ~110), Lauf-CTL systematisch untertrieben, Laufzonen Z1–Z4 zu schnell. → **Vorschlag an Stefan: Schwellenpace 6:28, LTHR 183.** Ändert `athlete/profil.md`, `generate.py`, alle künftigen rTSS. Zustimmung steht aus.
- **KW38 Retro:** TSS 248 / Soll ~117 (212% — Artefakt: Renntag ohne TSS-Soll geplant + Di-Ausfahrt 2:16h statt 1h) · Polarisation 1 Rad-Einheit: LIT 80% / Grauzone 16% ⚠️ / HIT 4%, PI 96% · HRV 62 → 52 ↘ · Note 🟢. Do-Openers ausgefallen, T-1-Touch hat den Taper trotzdem getragen.
- **KW38 archiviert** → `planung/archiv/kw38.md` inkl. Renn-Analyse.
- **Status nach dem Rennen:** CTL 23,9 · ATL 40,6 · TSB −16,7 · Readiness 78 🟡 (Muster: Trainings-Ermüdung, keine Krank-Indikatoren) · subjektiv 100/100.
- **KW39 (Kroatien):** bleibt Recovery wie geplant — Mo/Di Pause, Mi erste lockere 25min, Fr/So Kadenz-Einheiten mit Metronom 160. Detailplanung auf Stefans Wunsch im Laufe der Woche.
- **Rahmenplanung KW40–42 angelegt** (Dashboard-Ausblick): KW40 = 🔬 FTP-Herbsttest Sentiero 3+10min, erster Test am Tarmac/XCadey · KW41–42 = Neuaufbau + Kadenz-Projekt (140 → 155–165). Testfenster in `athlete/fortschritt.md` von KW39 auf KW40 korrigiert.
- **Offen von Stefan:** offizielle Zeit · Wade/Nacken nach 66min Belastung · Kadenz-Gefühl im Rennen · ob der Verlauf dem Splitplan folgte (km 1–2 kontrolliert?).

**Nachtrag 20.9., Stefans Freigabe:** Schwellenpace **6:03 → 6:28/km** übernommen; LTHR auf **185** gesetzt — Quelle ist die TrainingPeaks-Auto-Erkennung nach dem Seelauf (Stefans Vorgabe), sie liegt 2 bpm über meiner Ableitung aus der Renn-Ø 183 und ist damit die konservativere, gut belegte Variante.
- Neue Laufzonen: Z1 Easy 7:25–8:40 (150–165 bpm) · Z2 6:55–7:25 (165–176) · Z3 Schwelle 6:10–6:40 (176–189) · Z4 VO2max 5:25–6:10 (189–200+)
- Geändert: `athlete/profil.md` (Zonen, Easy-Tempo, 5km-Prognose 29:11 → 31:15), `athlete/fortschritt.md`, `generate.py` (`get_zone_data`), `dashboard.template.html` (HF-Spalte jetzt bpm statt %HFmax), Coach-Skill (Pacebänder + `pace_pct`-Warnung), `COACH_MEMORY.md`, `CLAUDE.md`
- **Gegenprobe Easy-Runs:** belegte 7:10–7:35/km @ 155–163 bpm fallen jetzt an den schnellen Rand von Z1 bzw. in Z2 — passt zur alten Beobachtung, dass 7:00/km für Stefan kein Easy-Tempo ist. HF-Regel bleibt führend (≤165, nie unter 160 cappen).
- ✅ **In intervals.icu übernommen** (Stefan, 20.9.): Schwellentempo 6:28/km, Schwellen-HF 185, HFmax 205 → Repo und intervals.icu rechnen ab jetzt auf derselben Basis. Zonen-Mapping in `COACH_MEMORY.md` hinterlegt.

**Nachtrag Renn-Details (20.9., Stefans Rückmeldung + Aktivitätsdaten):**
- **Nacken beschwerdefrei** — erste Belastung über 60min seit der Halswirbelfraktur ohne Symptome. Keine Wadenbeschwerden gemeldet.
- **Kadenz im Rennen: Ø 154 spm** (77,0 rpm ×2), Schrittlänge **1,00 m**, über 66min bei 6:31/km. Vergleich: 4.9. ohne Fokus 141 spm · 6.9. 160 · 7.9. 163 · 9.9. 160 · 14.9. 159 · 19.9. 162.
  → **+13 spm gegenüber dem Gewohnheitswert**, aber ~6 spm unter den Metronom-Einheiten. Unter Wettkampfstress und über die doppelte gewohnte Dauer driftet die Kadenz zurück. Konsequenz fürs Kadenz-Projekt: Trainingsziel bewusst ~5 spm über dem Wettkampf-Sollwert ansetzen (Training 165–170 → Wettkampf ~160).
- **HF-Zeit im Rennen (neue Zonen, LTHR 185):** 32min in 175–184 (SubThreshold) · 18min in 185–189 · 9min in 190–195 · 0 über 195. **27min = 41% der Renndauer auf oder über der Schwelle** — bestätigt LTHR 185 als realistisch und den Renneinsatz als maximal.

---

## 20. September 2026 – Gewicht kommt ab jetzt automatisch aus intervals.icu

Stefans Wunsch: er trägt das Gewicht gelegentlich in intervals.icu ein, der Coach soll es von dort übernehmen statt nachzufragen.

- **MCP erweitert** (`intervals-mcp/server.js`): `get_current_fitness` liefert jetzt `Gewicht_kg`, `Gewicht_datum`, `Gewicht_schnitt_30d_kg`, `Gewicht_messungen_30d` (Suchfenster 120 Tage, Schnitt nur über 30 Tage); `get_wellness_range` hat pro Tag ein Feld `gewicht`. ⚠️ **MCP-Server muss einmal neu gestartet werden**, damit die Felder ankommen.
- **Skill-Schritt ergänzt** (Schritt 0, vor der Readiness-Logik): ab 0,5 kg Abweichung vom Wert in `profil.md` werden Gewicht + W/kg in `profil.md`, `fortschritt.md` und `CLAUDE.md` nachgezogen, mit einer Zeile im Output und einem Akte-Eintrag. Darunter stillschweigend. Immer 30-Tage-Schnitt, nie ein Tageswert. Ohne Messung in 30 Tagen bleibt der alte Wert stehen.
- **Erster automatischer Abgleich:** Messungen der letzten 30 Tage 93,5 · 93,7 · 93,3 · 94,0 → **Ø 93,6 kg** (vorher in den Dateien: 91 kg vom 1.6.). W/kg bei FTP 305: 3,35 → **3,26**.
- Regel in `COACH_MEMORY.md` hinterlegt: nie nach dem Gewicht fragen, nie einen Tageswert übernehmen.
- **Kommunikationsregel, von Stefan entschieden (Nachfrage am 20.9.):** Gewicht wird **sachlich erwähnt, wenn es für die Sache zählt** — Leistungsanalysen, Renn- und Pace-Prognosen, W/kg, deutlicher Trend über Wochen; als eine Variable unter mehreren, Größenordnung statt Wertung. Kein Bewerten, keine Ernährungstipps ohne Frage, kein Zielgewicht, keine Wiederholung in jeder Wochenplanung. Meine ursprüngliche Fassung („nur auf Nachfrage") hatte ich eigenmächtig gesetzt — sie hätte trainingsrelevante Information zurückgehalten.

---

## 20. September 2026 – Analyse: Warum sich der Radmotor nicht aufs Laufen überträgt

**Stefans Frage:** „Vom Radfahren müsste ich einen guten Motor haben, kriege das aber nicht aufs Laufen übertragen. Kann meine Laufökonomie so schlecht sein?"

**Kurzantwort:** Die Lücke ist real, aber Ökonomie ist nur der dritte von drei Gründen — und der kleinste.

**Transfer-Rechnung (Schätzwerte, klar als solche kennzeichnen):**
- Rad-VO2max aus FTP 305W / 91kg (ACSM: 10,8 × W/kg + 7 → 43,2 ml/kg/min bei FTP, FTP ≈ 87% VO2max) → **≈ 48–50 ml/kg/min**. Der Sentiero-Wert 59 ist optimistischer; das Argument gilt mit beiden.
- Renn-VO2 beim Seelauf: 9,21 km/h × Laufkosten 200–230 ml O2/kg/km → **≈ 31–35 ml/kg/min** = nur **62–73%** der Rad-VO2max — bei Ø HF 183 und 27min über der Schwelle, also maximaler Ausbelastung.
- „Wenn der Motor voll durchschlüge": 88% von 48 ml/kg/min bei normaler Ökonomie → 12,7 km/h = 4:43/km = **47 min auf 10km**. Bei schlechter Ökonomie (230 ml/kg/km) → 5:27/km = 54:30. Beides ist keine Prognose, sondern zeigt die Größe der Lücke.

**Die drei Ursachen, nach Gewicht:**
1. **Lauf-spezifisches Volumen (mit Abstand der größte Faktor).** 2026: **40 Läufe, ~250 km in 9 Monaten = 6,5 km/Woche**, 30h Laufen gegen 152h Rad (16% der Trainingszeit). Der längste Lauf seit März war 6,9 km — das Rennen war 46% länger als alles, was er seit einem halben Jahr gelaufen ist. Auf 6,5 km/Woche baut niemand Laufleistung auf, egal wie gut der Motor ist.
2. **Körpergewicht 91 kg.** Beim Laufen wird jedes Kilo bei jedem Schritt getragen (Kosten ~200 ml O2/kg/km, weitgehend unabhängig vom Tempo); auf dem flachen Rad zählen absolute Watt, da ist Masse kein reiner Nachteil. Deshalb fühlt sich der Transfer schlechter an, als er ist. −6 kg ≈ 4–5% schneller (66:00 → ~63:00) — Stefans Entscheidung, nicht vom Coach vorzugeben.
3. **Ökonomie / Mechanik.** 154 spm bei 1,00 m Schrittlänge und 91 kg = lange Bodenkontaktzeit, Bremskräfte. Real, aber über 6–8 Wochen Kadenzarbeit eher 3–6% wert — das ist das Kadenz-Projekt.

**Nicht vergessen:** Der „Radmotor" ist aktuell selbst nicht auf Stand — CTL 24, nur 7,7h Rad im September, 3,6h im August; FTP 305W stammt aus April vom alten 4iiii. Verglichen wird also mit einem Motor von Anfang 2026.

**Realistischer Zielkorridor:** Bei konsequent 25–40 km/Woche über 6–12 Monate sind **5:45–6:05/km = 57:30–61:00** erreichbar. Sub-60 ist kein Fantasieziel — es war nur auf 6,5 km/Woche nie erreichbar.

**Zur Kommunikation:** Stefan hört „schlechte Laufökonomie" als Selbstdiagnose Schwäche. Richtige Rahmung: er hat nie *gelaufen*, nur gelegentlich Läufe gemacht. Das Rennen zeigt, was mit fast keiner Laufbasis geht — nicht die Obergrenze.

---

## 18. September 2026 – Rennwoche Check-In (T-2)

- Mo Sharpening ✅ (38 TSS) · Di LIT-Rad ✅ aber 2:16h/85 TSS statt 1h/37 · Mi Ruhe ✅ · **Do Openers ❌ ausgefallen** · Fr kurz Indoor-Rad locker (Plan: Ruhe)
- Readiness 82 🟢 · HRV 55ms (+4,8) · Ruhepuls 53 · subjektiv 100/100 · TSB −10,6 (nach der langen Di-Fahrt; bei CTL 22 wenig aussagekräftig)
- Letzter Laufreiz: Mo 14.9. → bis Sa 5 Tage ohne Lauf-Intensität → **Aktivierung Sa (T-1) bleibt, leicht aufgestockt: 4×30s @ 6:30 statt 3×20s.** Kein Nachholen der Openers am Fr-Abend – T-1-Regel.
- Neues Rad-Setup dokumentiert (Tarmac SL8/XCadey outdoor, Aeroad auf Tacx indoor) → FTP-Test nach dem Rennen im Neuaufbau einplanen
- **Sa 19.9. Aktivierung ✅** 30min / 3,8km / Ø HF 158, max 173 · alle drei Touches gesetzt (Mo, Fr-Rad zählt nicht, Sa) → Mujika erfüllt · TSB Renntag ≈ −10 (CTL 22, ATL 32) – bei dieser CTL-Höhe kein Steuerungssignal
- Erste Web-Session (Claude-App) getestet: Skill + Repo laufen, Blocker: intervals.icu nicht auf Egress-Allowlist, GitHub-App ohne Repo-Zugriff → Anleitung `CLAUDE_CODE_WEB.md`
- Web-Session Push-Test OK
- **KW39: Stefan in Kroatien** · Mo/Di Arbeit, Mi–Fr Urlaub · Planung auf Stefans Wunsch erst im Laufe der Woche → bis dahin Recovery-Modus (Tage 1–4 nach dem Rennen locker/Pause)

---

## 14. September 2026 – Realitätscheck auf Stefans Wunsch (T-6)

**Anlass:** Sharpening-Lauf Mo 14.9. subjektiv ernüchternd, HF "wieder hoch". Stefan zweifelt an jeglichem Fortschritt der letzten Jahre und vergleicht sich mit seinem Umfeld. Aktivitätsdaten des Laufs waren zum Zeitpunkt der Analyse noch nicht in intervals.icu verarbeitet (0 min) → Einordnung ohne heutige HF/Pace.

**Objektiver Befund 2 Jahre (Rad):** FTP 271W (11/2023, 97kg, 2,8 W/kg) → 300 → 286 → 301 → 324W (5/2025) → 317W Coggan / 305W Sentiero (4/2026) bei 88–91kg = **3,35–3,6 W/kg, +20–29% relativ**. CTL-Peaks 82 (6/2025) und 78 (9/2025, Ötztaler). VO2max 59 (Sentiero). Seit Mai 2025 W/kg-Plateau, 2026 durch Krankheit KW16 + Unfall 28.6. nie zusammenhängend trainiert (CTL 48 → 16).

**Objektiver Befund Laufen:** schwacher Bereich, aber nie 8+ Wochen am Stück konsistent trainiert. Easy-Referenz 7:30/km @ 161–163 bpm (CTL 40) · 7:41 @ 159 (CTL 24, Aug) · 5km 30:46 · 10km 71:28 (Trainingsläufe). Kadenz ~140 + 91kg = Ökonomie-, kein Motorproblem.

**Kernaussagen an Stefan:** (1) Absolute HF ist hoch, weil HFmax hoch ist (Rad 202 beobachtet, Lauf vermutlich 210+) — Vergleich absoluter HF mit anderen ist bedeutungslos. (2) Rad: klarer Fortschritt, aktuell Plateau wegen Unterbrechungen. (3) Laufen: Fortschritt nicht messbar, weil kein einziger vergleichbarer Datenpunkt seit August — jede Einheit hatte Confounder (Kreta nüchtern, nach 25 Tagen Pause, 2 Tage nach 5,5h Rad). (4) Heutiger Lauf: Hauptconfounder ist die 328min/210-TSS-Ausfahrt vom 12.9. (ACWR 1,7, TSB −15), nicht das Frühstück; Ernährung ist ein Nebenfaktor von wenigen bpm.

**Konsequenz nach dem Rennen:** Fortschritt nur noch über standardisierten Monats-Check messen (gleiche Strecke, morgens, gefrühstückt, ≥48h nach harter Einheit, 30min @ HF 160 → Pace). Erst 3–4 vergleichbare Punkte bewerten. Rennplan KW38 unverändert.

## 06. September 2026 – Rückkehr nach Krankheit + Urlaub · Rennvorbereitung T-14

**Lücke:** Zwischen 10.8. und 4.9. **kein einziger Lauf** (25 Tage). Ursache: Krankheit, danach Urlaub. Ersatzweise Rad (23.8. 80min/245W · 28.8. 49min) und zwei Tabata-Einheiten (29.8., 3.9.).

**Stand:** CTL **15,8** (2.8.: 26,3 · vor Unfall 45,7) · TSB +4,7 · HRV 47 · Ruhepuls 57. Erholt, aber ohne Substanz.

**Einziger belastbarer Datenpunkt:** Lauf 4.9. — 4,4km in 30min = **6:49/km bei Ø178 bpm** (LTHR 179). Also 30min an der Schwelle für dieses Tempo.

### Zielzeit neu bewertet — sub-60 gestrichen

Das Ziel sub-60min stammt aus einer Zeit mit CTL 45 und regelmäßigem Lauftraining. Nicht mehr erreichbar. Daran festzuhalten würde nur zu zu schnellem Anlaufen und Einbruch bei km 6 führen.

| | Zeit | Pace |
|---|---|---|
| 10km-Bestzeit (alt) | 1:11:28 | 7:09/km |
| **Realistisch 20.9.** | **68–72min** | 6:50–7:12/km |
| Gut gelaufen | 66–68min | 6:36–6:48/km |

PR ist möglich — über **Pacing**, nicht über Form. Stefan gegenüber klar so kommuniziert.

### Strategie für die verbleibenden 14 Tage

Kein Fitnessaufbau mehr möglich (bräuchte 6–8 Wochen). Stattdessen vier Hebel:
1. **Renntempo-Gefühl** — größter Hebel. Schlüsseleinheit Mi 9.9.: 3×1km @ Renntempo als *Probe*, nicht als Test. Legt die Renntaktik fest.
2. Neuromuskuläre Schärfe (reagiert in Tagen)
3. **Pacing-Disziplin** — die Riegel-Lücke (5km→10km: 7:18) ist ein Taktik-, kein Fitnessproblem und in zwei Wochen lösbar
4. Renntag-Ausführung

**Gewebeschutz nach 25 Tagen Laufpause:** Einheiten bewusst kurz und eher zügig. Langes langsames Trotten (August-Auslöser der Schienbeinkante) kommt nicht mehr vor. Kadenz-Vorgabe 170–175 bleibt.

**Schweiz-Radwochenende 12./13.9. (T-8/T-7):** Als gesetzt akzeptiert. Null Impact = wadenfreundlich, aber ungünstig platziert. Vorgabe: Grundlagenbereich statt Vollgas, kein großer Alkoholabend (Referenzfall 1.8.: HRV −20). Bei >4h oder >1500hm melden → Rennwoche wird angepasst.

**Rennwoche KW38 nach Mujika:** T-5 Sharpening 4×2min · T-3 Openers 5×30s · T-1 Aktivierung 20min + 3 Strides. Gesamt <15min Belastung, hält die neuromuskuläre Schärfe ohne Ermüdungskosten. Renntaktik-Vorgabe: km 1–2 bewusst 10–15 sek/km zu langsam, negativer Split.

→ kw36.md, kw37.md, kw38.md angelegt · 7 Workouts in intervals.icu bis zum Renntag

---

## 09. August 2026 – KW32 Retro + KW33 Planung

🟡 **Mittel** · TSS 98/160 (**61%**) · HRV ↗ 34→50 · Ruhepuls 63→56 · 2 von 4 Läufen

**Qualität war exzellent, Umfang halbiert.** Mi Easy 7:41/km @ Ø159 bpm bei RPE 4 — **besser als die Mai-Referenz** (7:30 @ 163) und das bei CTL 24 statt 40. Do Tempo 4×6min mit Ø174 exakt im Zielfenster 172–180. Sa + So komplett ausgefallen (Hitze + privat).

**Muster erkannt und Struktur geändert:** KW31 und KW32 sind **beide am Wochenende gescheitert**. Werktags früh funktioniert zuverlässig. → Ab KW33 liegen die drei Kerneinheiten **Mo/Mi/Fr morgens**, Wochenende ist Bonus. Das kehrt die bisherige Regel um (`Ruhetag unter der Woche, Wochenende beide Tage Training`) — die stammt aus der Radsaison und passt nicht zum Sommer-Lauf-Block. Stefan informiert, Widerspruch möglich.

**2km-Check zum zweiten Mal ausgefallen** — größte offene Baustelle. Der Schwellenblock KW34–36 läuft ohne kalibrierte Renntempo-Pace. Dritter Anlauf: KW33 Mi, früh morgens.

### 🦵 Verletzungssignal: Wadenschmerz (neu)

**Symptom:** Schmerz unterhalb des Muskelbauchs, **teils direkt am Knochen**. Nur beim **langsamen** Laufen, nicht beim schnellen. 2 Tage spürbar, dann weg.

**Einordnung:** Schienbeinkantensyndrom (MTSS) am Soleus-Tibia-Übergang. Gegen Knochenstressreaktion spricht: klingt nach 2 Ruhetagen ab **und** wird bei höherem Impact besser statt schlechter. Selbsttests (Drucktest Schienbeinkante, einbeiniger Hüpftest) an Stefan gegeben, mit klarer Ansage zur ärztlichen Abklärung bei punktuellem Befund.

**Mechanische Ursache (Arbeitshypothese):** Zu niedrige Schrittfrequenz bei langsamem Tempo → Fuß setzt vor dem Körperschwerpunkt auf → höhere Bremskräfte und Biegemomente auf die Tibia. Bei schnellerem Laufen steigt die Kadenz automatisch — **das erklärt, warum schnell nicht wehtut.**

**Maßnahmen ab KW33:**
1. **Kadenz-Ziel 170–175 spm auch im langsamen Tempo** (aktuell vermutlich 155–165). +5–10% senkt die Tibia-Last messbar. Wichtigster Einzelhebel.
2. Easy-Läufe am **brisken Ende** des Bandes (7:30–7:50/km statt 8:15+) — langsames Trotten ist der Problemreiz.
3. **Längster Easy-Lauf zurück auf 35min** (von 40) bis die Kadenz sitzt.
4. **Waden-Protokoll 3×/Woche**, Kern: **Wadenheben mit gebeugtem Knie** (sitzend, 3×12, 3s/3s) — schaltet den Gastrocnemius aus und trifft gezielt den Soleus.

**Eingeräumt:** Stefans ursprüngliche Aussage („langsames Laufen ist für mich orthopädisch teuer") war richtig, meine Gegenargumentation (Spitzenkraft pro Schritt ist bei langsamem Tempo niedriger) zu grob. Spitzenkraft ist nicht die einzige Lastdimension — Bodenkontaktzeit und Soleus-Zeit-unter-Spannung steigen bei langsamem Tempo, bei 91kg relevant.

**KW33 geplant** (~154 TSS, Kern 124min): Mo Easy 30min Kadenz-Test · Mi 🔬 2km-Check · Fr Tempo 4×6min @ kalibrierter Pace · Sa Easy 35min Bonus.

→ kw32.md archiviert · kw33.md voll geplant

---

## 02. August 2026 – KW31 Retro + KW32 Planung

🟡 **Mittel** · TSS ~195/136 (**143%**, Überbelastung) · HRV ↘ 44→34 (−10) · Ruhepuls 57→63

**Was die Woche gekippt hat:** Ungeplante Rennrad-Ausfahrt am Sa 1.8. (geliehenes Rad, Gruppe, viele Sprints, erste Radfahrt seit dem Unfall am 28.6.). Nur die halbe Tour hochgeladen, trotzdem ATL-Sprung 14,8 → 28,0 = **~107 TSS**; real eher 150–200. Sie ersetzte den längsten Lauf und kostete zusätzlich den Sonntagslauf (Readiness 43).

**Was gut lief:** Erste Qualitätseinheit (Fr, Tempo 3×6min, von Stefan von Do verschoben) mit **RPE 7 gut kontrolliert** — exakt die Zieldosierung. Der vorgezogene Intensitätseinstieg war richtig. Mi Easy-Cap 165 eingehalten (Ø164).

**Readiness-Sonderfall 2.8.:** Score 43, Muster-Flag 🔴 „Krank-Risiko" (HRV 34 = −1SD, Ruhepuls 63 = +7, Schlaf 5,6h). **Als Fehlalarm eingestuft.**

→ **Ursache von Stefan nachgereicht: Alkohol** nach der Radausfahrt. Das ist die dominante Erklärung, nicht die Trainingslast. Präzedenzfall 17. Mai 2026 (JGA) — identisches Muster, damals ebenfalls korrekt als „kein Trainings-Signal" eingeordnet.

→ **Konsequenz für das Gate:** Alkoholsuppression klärt in 24–48h. Damit wird eine *anhaltend* niedrige HRV am Montag zu einem **stärkeren** Warnsignal als bei reiner Trainingsermüdung. Schwellen unverändert (HRV ≥45 & RP ≤58 = grün · 38–44 = gekürzt · <38 oder RP >60 = Ruhetag), aber die Lesart bei Rot ist schärfer: dann nicht mehr mit Alkohol erklärbar.

→ Sachlicher Hinweis an Stefan weitergegeben: Alkohol am Abend des größten Belastungstages seit fünf Wochen bremst Glykogen-Resynthese und Muskelproteinsynthese im Anpassungsfenster. Relevant vor allem rund um Qualitätseinheiten (Do/Sa), nicht als Generalverbot.

**Rad-Status geklärt (Stefan, 2.8.):** Ausfahrt war einmalig, kein Rad in Sicht → KW32 bleibt reiner Lauf-Block. Cross-Training-Empfehlung bleibt bestehen, aber ohne Zugang nicht planbar.

**KW32 geplant** (~160 TSS, 166 Laufminuten, 4 Läufe): Di Easy+6 Strides (HRV-gated) · Do **Tempo 4×6min** (+1 Intervall) · Sa **🔬 2km Tempo-Check** (kalibriert Renntempo für KW33–36) · So Easy 40min.

**Volumen-Entscheidung:** Laufvolumen verdoppelt sich ggü. KW31 (81→166min), aber nur weil KW31 durch die Radausfahrt auf zwei Läufe schrumpfte — ggü. dem *geplanten* Wert sind es +26%. Der eigentliche Nielsen-Risikofaktor, der längste **Easy**-Lauf, bleibt bewusst bei 40min (±0), weil die Laufanzahl von 2 auf 4 steigt. Ab KW33 wächst er wieder.

**Lernpunkt kommuniziert:** Spontane Gruppenausfahrten sind nicht das Problem, ihre Platzierung ist es. Künftig vorher Bescheid geben → Laufqualität wird weggelegt, statt den Longrun zu opfern.

→ kw30.md + kw31.md archiviert · kw32.md voll geplant · kw35.md Stub ergänzt

---

## 26. Juli 2026 – Wiedereinstieg nach Halswirbelfraktur · Lauf-Block KW31–38 gestartet

**Ausgangslage:** Radunfall 28.6.2026 beim Rosenheimer (nach 45,8km). Angebrochener Halswirbel. 4 Wochen komplette Pause (KW27–30). Ärztliche Freigabe für Laufen und Radfahren liegt vor. **Rad defekt → Trainingsfokus 100% Laufen.**

**Datenlage beim Wiedereinstieg:**
- CTL 45,7 (28.6.) → **24,1** (26.7.) = −21,6 Punkte / −47%
- Readiness 77 🟡 · TSB +20,4 · HRV 45ms · Ruhepuls 57 (+1,3) · Trend 7d fallend
- Referenzlauf Fr 24.7.: 29min / 3,7km / 7:50/km bei Ø166 bpm, max 181

### ⚠️ Korrektur am 26.7. (Einwand Stefan) – Laufzonen-HF war falsch

Erste Einschätzung war: „HF 166 bei 7:50/km = Detraining, Zonen-Soll wäre ~130 bpm, Cap 150." **Das war falsch.** Stefan hat widersprochen (HF <150 sei beim Laufen unerreichbar), die Aktivitätshistorie bestätigt ihn:

| Datum | Dauer | Pace | Ø HF | CTL |
|---|---|---|---|---|
| 05.03. | 64min | 7:32/km | 162 | 45,7 |
| 18.03. | 73min | 7:10/km | 156 | 46,1 |
| 29.04. | 35min | 7:27/km | 157 | 35,4 |
| 06.05. | 42min | 7:30/km | 163 | 40,2 |
| 20.05. | 45min | 7:30/km | 161 | 41,7 |
| 06.06. | 25min | 7:09/km | 155 | 46,5 |
| **24.07.** | **29min** | **7:50/km** | **166** | **25,3** |

Stefans Easy-Run-HF liegt saisonübergreifend bei **155–163 bpm** – auch bei voller Fitness (CTL 40–48). Der Lauf vom 24.7. liegt damit nur **3–5 bpm** über der Norm, bei 20 sek/km langsamerer Pace, in Julihitze, zweiter Lauf nach 4 Wochen Pause. **Kein Detraining-Signal.**

**Fehlerursache:** Die HF%-Spalte der Laufzonen in `profil.md` war von der **Rad**-HFmax (205) abgeleitet (Z1 = 60–72% = 123–148 bpm). Beim Laufen liegt Stefans HF systematisch 25–30 bpm höher als auf dem Rad bei gleicher Belastungsstufe. Derselbe Fehler wurde bereits in KW18 gemacht („HF 157 → leicht über Easy-Zone") und KW19 („Puls <148 bpm") – zweimal unkorrigiert geblieben.

**Behoben:** `profil.md` Laufzonen-Tabelle auf gemessene HF-Werte umgestellt + Warnhinweis + Belegtabelle hinterlegt. Regel: **nie einen Easy-Run-Cap unter 160 bpm vorgeben** – das erzwingt Gehen. Kein Detraining aus erhöhter Lauf-HF ableiten, ohne gegen die Belegtabelle zu prüfen.

**Was die Korrektur NICHT ändert:** CTL-Verlust 45,7 → 24,1 ist real (Volumen-/Gewebefrage). Blockdesign bleibt unverändert – es folgte aus der Riegel-Lücke (s.u.) und aus der Impact-Toleranz, nicht aus der HF-Zahl. Neuer Easy-Cap: **165 bpm**, Fortschrittsmesser „Pace bei HF 160" (Referenz 06.05.: 7:30/km @ 163).

**Pace-Kurven-Analyse (all-time, entscheidend für Blockdesign):**
| Distanz | Bestzeit | Pace |
|---|---|---|
| 1,5km | 8:10 | 5:27/km |
| 5km | 30:46 | 6:09/km |
| 10km | 1:11:28 | 7:09/km |

Riegel-Prognose 5km → 10km: **64:10**. Ist: 71:28. **Lücke 7:18.**
→ Limiter ist **aerobe Durability auf Renntempo**, nicht VO2max und nicht Grundschnelligkeit (1,5km→5km ist konsistent).
→ **Konsequenz für den Block:** Schwerpunkt Schwellen-/Renntempo-Volumen, nicht flache VO2max-Intervalle. Hügelläufe als VO2max-Ersatz (niedrigere Impact-Last bei 91kg, Gehpause bergab).

**Stefans Wünsche + Coach-Antwort:**
| Wunsch | Bewertung |
|---|---|
| "Viele Intervalle, schnell schneller werden" | ✅ Berechtigt (8 Wochen Vorlauf) – aber als Schwelle statt VO2max, weil das seine echte Lücke trifft. Strides ab Tag 1. |
| "Langsame Läufe orthopädisch teuer wegen geringer Pace" | ❌ Sachlich invers: Peak-Impact pro Schritt ist bei langsamem Tempo *niedriger*. Bei 91kg ist schnelles Laufen der teure Teil. Nielsen 2014: Risikotreiber ist Volumensprung, nicht Intensität. |
| "Grundlagenausdauer solide" | ⚠️ Teilweise: CTL-Verlust real (−47%), aber die HF-Antwort beim Laufen ist nahezu normal → aerob deutlich besser erhalten als zunächst angenommen |
| "Ersten Lauf nicht überinterpretieren" | ✅ **Richtig.** n=1, erste ungewohnte Belastung, Julihitze. Erst 3–4 Läufe abwarten, dann bewerten. |

**Blockstruktur (8 Wochen bis Karlsfelder Seelauf 20.9.):**
KW31 Reanimation (HF-Anker + Strides) · KW32 Tempo-Kalibrierung (2km-Check) · KW33–34 Schwellen-Block + Hügel · KW35 5km-TT + Peak 1 · KW36 Renntempo-Spezifik (3×2km) · KW37 Taper 1 (Volumen −40%, Intensität halten) · KW38 Rennwoche (Mujika 3 Touches)

**Steuerungsregel KW31–32:** Easy-Cap **165 bpm** (korrigiert, s.o.), Pace ergibt sich (erwartbar 7:45–8:15/km). Fortschrittsmesser: Pace bei HF 160. Die limitierende Größe in KW31 ist die Impact-Toleranz des Gewebes nach 4 Wochen ohne Laufbelastung, nicht die Herzfrequenz.

**Zielzeit:** sub-60min realistisch, sub-58 Stretch – **Neubewertung nach dem 2km-Tempo-Check in KW32**, vorher keine belastbare Prognose.

**Empfohlener Zusatzhebel:** 1–2×/Woche Cross-Training (Spinning-Bike / Crosstrainer / Aqua-Jogging, Z1–Z2). Baut CTL ohne Impact – der einzige Weg, Stefans Orthopädie-Bedenken und den Grundlagenbedarf gleichzeitig zu bedienen, solange das Rad defekt ist.

**Dateien:** kw30.md + kw31.md (voll) + kw32–34.md (Stubs) angelegt · kw26–29 archiviert (kw26 mit Unfall-Retro, kw27–29 ❌ Verletzungspause) · periodisierung.md **noch nicht ersetzt – Zustimmung ausstehend**

### 🐞 Workout-Anlage: zwei Fehler, beide von Stefan entdeckt (26.7.)

**Fehler 1 – Strides verschwanden lautlos.** `6×(20s @ 120% + 100s @ 55%)` als `workout_steps` gesendet. Der MCP-Server rendert Dauern nur in ganzen Minuten → `20s` wurde `0m` → intervals.icu verwarf die Schritte. Übrig blieben nur die auf 2min aufgerundeten Gehpausen bei 55% Pace = **11:00/km**. Ergebnis in der App: lauter identische langsame 2-Minuten-Stufen, null Intensität. Die MCP-Erfolgsmeldung „✅ Struktur: 15 Schritte" zählte die *gesendeten*, nicht die *gespeicherten* Schritte — deshalb unbemerkt geblieben.

**Fehler 2 – Name ≠ Dauer.** Ein-/Auslaufen (je 5min) wurde *zusätzlich* zur genannten Dauer angelegt: „Easy 28min" hatte 33min Gesamtzeit.

**Behoben:** Alle 5 Einheiten neu angelegt. Struktur jetzt 3 Schritte (Einlaufen / Easy / Auslaufen), Gesamtdauer = genannte Dauer. Strides als Klartext in der `description`. Pace-Bänder: Einlaufen 65–73% (9:18–8:17/km), Hauptteil 70–80% (8:38–7:33/km), Auslaufen 62–70% (9:45–8:38/km). Gegen `get_planned_events` verifiziert.

**Regeln in `planung/workout_index.md` dokumentiert:** Pace-Konvention (höherer % = schneller, `Pace = 363s / pct`), 1-Minuten-Mindestdauer, Pflicht zur Nachkontrolle via `get_planned_events`.

### Planänderung 26.7. – Intensität eine Woche vorgezogen (Stefans Einwand, angenommen)

Stefan: „So viele Easy Runs bringen mir gar nichts, wieso keine Intervalle?" — **berechtigt, Plan geändert.**

Begründung für die Änderung:
- 8 Wochen Vorlauf: zwei reine Easy-Wochen = 25% der verfügbaren Zeit
- Nielsen et al. 2014: Risikotreiber ist der **Volumensprung** (>30% über 2 Wochen), nicht die Intensität
- Die „erste 4 Wochen nur Easy"-Regel im Regelwerk gilt für **Laufeinstieg**, nicht für Rückkehr nach 4 Wochen Pause bei vorhandener Basis. Stefan lief 27.2. Schwellenintervalle (54min) und 1.4. 2×8min Schwelle (60min)
- Seine Lauf-HF-Antwort ist nahezu normal → aerob belastbar

**Geändert:** KW31 Do von „Easy 32min + Strides" auf **Tempo 3×6min** (HF 172–180, RPE 7, 18min Z3). Gesamter Block eine Woche nach vorn:

| KW | Qualität | Inhalt |
|---|---|---|
| 31 | 1× | Tempo 3×6min |
| 32 | 2× | Tempo 4×6min · 2km-Check (Kalibrierung) |
| 33 | 2× | Schwelle 2×10min · Hügel 6×90s |
| 34 | 2× | Schwelle 2×12min · Hügel 8×90s |
| 35 | 2× | 5km-TT · Qualität |
| 36 | 2× | 3×2km Renntempo · Qualität |
| 37–38 | Taper + Rennwoche | |

**Der Deal, explizit vereinbart:** Intensität ja — Volumen dafür streng nach Ramp (längster Lauf max. +10%/Woche, Gesamt max. +15%). Beides gleichzeitig zu steigern ist die Kombination, die zuverlässig verletzt.

**Warnstrukturen bei Tempoarbeit mit 91kg nach Impact-Pause:** Achillessehne, Schienbeinkante, Fußgewölbe. Stechender Schmerz → abbrechen, melden.

**Steuerung bis KW32-Check:** alle Qualitätseinheiten nach **HF (Z3 = 172–180 bpm) und RPE 7**, nicht nach Pace — die 6:03/km im Profil ist ein All-Time-Wert und aktuell nicht gültig.

---

## 21. Juni 2026 KW25 Retro
🟡 Mittel · TSS 179/95 (188% – ungeplante Sa-Fahrt) · HRV ↘ fallend (47→40ms) · Polarisation PI 97% ✅
→ Recovery-Woche: Mi LIT-1h perfekt (100% Z2), Fr LIT+Opener sauber (IF 0.63)
→ Sa ungeplante Fahrt 75 TSS (IF 0.76, 4min Z6/Z7) — Recovery-Plan gebrochen
→ kw25.md archiviert → planung/archiv/kw25.md

## 24. Juni 2026 – KW26 Taper-Korrektur (Mujika-Protokoll)
→ Do T-3 geändert: LIT-1h → LIT-1h + Openers (5×30s @ >120% FTP) · intervals.icu aktualisiert
→ Grund: Mujika & Padilla (2003/2004) — Intensitätserhalt im Taper ist kritischster Faktor. Bisheriger Plan hatte 5 Tage ohne Intensität bis T-1 Aktivierung → neuromuskuläre Stille
→ Protokoll-Update: coaching_science.md Sektion 6 + SKILL.md Rennwoche-Modus/Tapering/Taper-Checkliste — künftig 3 Intensity-Touches (T-5 Sharpening, T-3 Openers, T-1 Aktivierung) statt nur T-1

## 21. Juni 2026 – KW26 Rennwoche Rosenheimer
→ Rennwoche geplant: Mo Ruhe / Di LIT-1h / Mi Ruhe / Do LIT-1h+Openers / Fr Ruhe / Sa Aktivierun.zwo 1:30h / So 🏁 Rosenheimer · ~139 TSS
→ TSB-Prognose Renntag So 28.6.: ~+17 (Ziel: +10 bis +20) ✅
→ Carb-Loading: Mi 7g/kg (637g) → Do 8g/kg (728g) → Fr+Sa 10g/kg (910g)
→ Race Plan: Ø220W NP · IF 0.72 · 90–107g KH/h · Crux km118–167 (49km ohne Labe)

## 14. Juni 2026 – KW24 Retro + KW25 Planung (Sonderfall)

🟢 Gut (Rennwoche) · TSS 521 (Race-Vergleich n.a.) · HRV ↘ post-race (43→38ms) · TSB Peak +11.8 Do – Taper-Timing perfekt
→ 🏁 RR120 Prolog (Sa): Ø337W · ~342W NP · 20min · IF 1.12 · HF 192bpm (Max) · near All-Time 20min PR (341W, Apr 2025)
→ 🏁 Rad Race 120 (So): Ø248W · 272min · 129.2km · TSS 300 · RPE 9 · MaxHF 190bpm · vollständig finishiert
→ 💡 FTP-Signal: intervals.icu schätzt +17W → 322W (Basis: Prolog ~342W NP × 0.95 = 325W, konsistent). Kein formeller Sentiero-Test → kein Update. LTHR 192→188bpm angepasst.
→ Sonderfall aktiv: Rosenheimer (28.6.) ist 14 Tage weg → Mo–Di Pause · Mi–Sa LIT · So Easy Run · ~214 TSS geplant
→ kw24.md archiviert → planung/archiv/kw24.md

## 07. Juni 2026 – KW23 Retro + KW24 Rennwoche Planung
🔴 Schwach (Regelwerk) · TSS 214/207 (103%) · HRV ↘ stark fallend (61→28ms am letzten Tag) · Polarisation PI 95% ✅
→ Taper-Woche war perfekt: 6/6 Einheiten, LIT-Zonen exakt (IF 0.54–0.55), Aktivierung Do ideal dosiert (RPE 7)
→ 🚨 HRV-Alarm: 28ms (>2SD supprimiert) + Ruhepuls 66bpm (+11 über Basis) am letzten Tag → Krank-Risiko-Muster
→ KW24 geplant: Mo FULL REST (HRV-Alarm), Di HRV-abhängig LIT-1h, Mi LIT-1h, Do Pause/Packen, Fr Aktivierun.zwo+Anreise, Sa Zeitfahren, So Rennen
→ TSB-Prognose Zeitfahren Sa 13.6.: ~+5 (unter Idealziel +10–20) · Swing vs. TT-Sim 29.5.: +32.7 Pkt → ~+3.3% Leistungsbonus
→ Pacing TT: Ø 326–332W · Negativer Split 320→332→340W+ · W' 28.1kJ für Steilsektionen + Finish
→ kw23.md archiviert → planung/archiv/kw23.md

## 02. Juni 2026 – Neues Event: Karlsfelder Seelauf
→ Karlsfelder Seelauf 2026 eingetragen: 20.09.2026 (KW38) · 10km · Ziel: max. Pace / sub-60min
→ athlete/profil.md: Event-Kalender + Saisonziele aktualisiert (Taper-Start T-14 = 06.09.)
→ planung/langfristplan.md: Laufen-Abschnitt + Dual-Focus-Block Herbst beschrieben
→ FTP-Herbsttest verschoben: KW39 → KW40 (28. Sep–4. Okt) — KW39-Do wäre nur 4 Tage nach Rennen
→ Fokuspriorität bis Rosenheimer (28.6.): Rad bleibt Hauptfokus, Lauf wie bisher 2–4×/Woche

## 31. Mai 2026 – KW22 Retro + KW23 Planung
🟡 Mittel · TSS 602/499 (120,6%) · HRV → stabil (47→50ms) · Polarisation PI 57% ⚠️ Outdoor-LIT Mo zu intensiv
→ 3 starke Qualitätseinheiten (Over-Under 124 TSS, MIT_4x16 168 TSS, TT-Sim 1×25min 113 TSS)
→ Sa LIT ❌ ausgefallen · So Rad statt Lauf · TSB bei Taper-Start: −22.0
→ KW23 Tapering geplant: ~210 TSS · Do Taper-Aktivierung 3×4min@355W · 2× Easy Run Mo+Sa · TSB-Prognose Zeitfahren Sa 13.6.: ~0 bis +2
→ TSS-Ziel bewusst konservativ: Aus −22 sind +10 bis +20 in 13 Tagen unrealistisch ohne Fitness-Verlust. Subjektivwert 100/100 ist positives Signal.
→ kw22.md archiviert → planung/archiv/kw22.md

## 26. Mai 2026 – Ad-hoc KW22
→ Mi 27.5. Easy Run 35min gestrichen → Ruhetag/Spaziergang · TSS ~437 → ~412

---

## 25. Mai 2026 – KW21 Retro + KW22 Planung
🟡 Mittel · TSS 361/381 (94.8%) · HRV ↘ fallend (50→44ms, −6 Pkt) · Sa-Fahrt zu intensiv (Z3: 20% statt <15% für LIT)
→ KW22 TT-Spezifik geplant: Mo LIT-3h Outdoor (Feiertag, 90 TSS) / Di 6x4-4 Over-Under (90) / Mi Easy Run 35min / Do MIT_4x16 (95) / Fr MIT TT-Sim 1x22 (82) / Sa LIT-1h / So Easy Run 35min · ~437 TSS
→ 3 Qualitätseinheiten: Over-Under (Di), Schwellenausdauer (Do), TT-Rennsimulation (Fr als letzte Intensität vor Taper T-14)
→ Pfingstmontag = langer Outdoor-LIT, wichtig: <213W konsequent

---

## 17. Mai 2026 – KW20 Retro + KW21 Planung
🟢 Gut (geschätzt) · TSS ~304/304 (~100%) · intervals.icu MCP nicht verfügbar – Schätzung basiert auf Kontext (kein Hinweis auf ausgefallene Einheiten Mo–Do) · HRV-Suppression durch JGA (Alkohol Fr–So) — kein Trainings-Signal
→ KW21 geplant: Di HIT_EB_8x1 Glykolyse-Akt. (85 TSS, morgens) / Mi Easy Run 45min / Do HITdec_5x3 (105 TSS) / Sa LIT-3h outdoor (111 TSS) / So Easy Run optional · ~329 TSS
→ Dienstag-Constraint: nur morgens verfügbar → HIT_EB_8x1 (1:45h) passt ideal
→ Wochenende verlängert wegen schönem Wetter: Sa LIT-3h statt LIT-2h

---

## 10. Mai 2026 – KW19 Retro + KW20 Planung
🟡 Mittel · TSS 243/176 (138%, Überbelastung trotz Deload) · HRV ↘ stark fallend (51→35, −16 Pkt) · Polarisation PI 92% ✅
Läufe mit deutlich erhöhtem rTSS (46+53 statt 25+25): bei supprimierter HRV nach Österreich steigt Puls bei gleicher Pace → rTSS-Algorithmus rechnet das ein. LIT-Radeinheiten sauber gehalten.
→ KW20 als konservativer HIT-Einstieg: nur 4 Tage (Mo–Do), keine Läufe, Fr–So Ruhetag
→ KW20 Plan: Mo LIT-1h / Di HIT_EB 6×3 (88 TSS) / Mi LIT-2h / Do HIT_IE 3x10×30-30+SwSp (105 TSS) · ~304 TSS gesamt

---

## 07. Mai 2026 – Ad-hoc KW19
→ LIT-1h30 von Do auf Fr verschoben (war in intervals.icu bereits korrekt auf Fr, kw19.md angepasst)

---

## 06. Mai 2026 – Plankorrektur KW20/21
→ Sperrblock 15.–17.5. eingetragen (Fr–So, unterwegs, kein Rad/Lauf) → KW20 TSS-Vorschau ~412 → ~227
→ FTP-Test KW21 aus Stub entfernt (war bereits in langfristplan.md als gestrichen markiert 03.05.) → KW21 wird volle HIT-Woche ~329 TSS
→ KW21-Stub: Di HIT ~90, Do LC ~100, Sa/So LIT

---

## 03. Mai 2026 – KW18 Retro + KW19 Planung

🟡 Mittel · TSS 543/383 (142%) · HRV ↘ stark fallend (57→38, −19 Pkt) · Österreich-Woche mit Postalm Epic (274min, 231 TSS)
Grauzone-Problem: Z3 25% (Ziel <15%), PI 51%. Kein einziger echter LIT-Ride möglich im Berggelände.
→ KW19 als Deload-Woche geplant: ACWR 1.79 (>1.5), TSB −35.3 · nur LIT + Easy Runs · ~208 TSS (54% Soll)
→ FTP-Test KW21 gestrichen auf Stefan's Wunsch: Krankheitspause KW16 hat Basis reduziert, KW21 bleibt voller HIT-Block. Nächster Test: KW39 (Herbst).
→ HIT-Aufbaublock verschiebt sich effektiv auf KW20–21 als Kern-HIT-Wochen

---

## Änderungs- & Fehlen-Log

| Datum | Geplant | Durchgeführt | Grund | Auswirkung |
|---|---|---|---|---|
| KW14 | Normaler Trainingsstart | Konservative Woche | Erholung Mallorca + Lebensmittelvergiftung | FTP-Test auf Sa verschoben |
| KW15 | Grundlagenblock Start (~396 TSS Rad) | 2 Läufe (77 TSS) + So LIT-1h | Urlaub, nur 2 Läufe möglich (Do/Sa ausgefallen) | TSS Ist ~114, Grundlagenblock echter Start KW16 |
| KW16 | Grundlagenblock ~493 TSS | 0 TSS – komplett ausgefallen | Krank ab Mo 14. April | Grundlagenblock verschoben auf KW17. HIT-Aufbau KW18–21 bleibt vorerst unverändert. |

---

## Workout-Wunschliste

| Name | Beschreibung | Priorität | Status |
|---|---|---|---|
| FTP-Test 3+10min | ZWO für Outdoor-Test | – | ✅ Erstellt |

---

## Coach-Notizen

### 26. April 2026 – KW17 Retro + KW18 Planung

- KW17 Retro: 🟢 Gut · TSS 158/135 (117%) · HRV stabil (45→43) · Polarisation LIT 84% / Grauzone 17% / HIT 2%
- KW18 geplant: SwSp Di (indoor) · Easy Run Mi · LIT-1h Do · LIT-2h Fr outdoor AT · Berg-HIT 4×5min Sa · LIT-2h So · TSS ~389
- Austria-Urlaub Fr–So: Freiheit bei Sa-Extension, LIT konsequent <229W
- Zone-Mapping korrigiert: Sentiero Z0-Z6 = intervals.icu Z1-Z7 · LIT=icu Z1+Z2+Z3 · Grauzone=icu Z4 · HIT=icu Z5+Z6+Z7

### 24. April 2026 – KW17 Krankheitsverlängerung (Do + Fr)
- Krankheit dauert an – Do 23.4. und Fr 24.4. als ❌ Krank markiert
- Geplante intervals.icu-Workouts für Do/Fr gelöscht
- Sa/So bleiben im Plan – Entscheidung bei Rückkehr
- Dashboard-Logik verbessert: vergangene Tage ohne Aktivität werden automatisch als "Ausgefallen" angezeigt

### 21. April 2026 – KW17 Umplanung (Husten)
- Di 21.4. noch nicht fit: Husten, Plan um einen Tag verschoben
- Mi 22.4.: längerer Spaziergang · Do 23.4.: LIT-1h (+1) · Fr 24.4.: LIT-1h30 (+2)
- Sa/So bleiben unverändert: LIT-2h / LIT-2h30

### 20. April 2026 – KW17 Planung (Wiederanlauf)
- KW17 als konservative Rückkehrwoche geplant: Mo Ruhe · Di Spaziergang · Mi LIT-1h · Do LIT-1h30 · Fr Ruhe · Sa LIT-2h · So LIT-2h30
- TSS-Ziel: ~251 (kein Kompensations-TSS)
- Kein KA, kein SwSp, kein Laufen diese Woche – sauberer Neustart
- HIT-Aufbaublock KW18 bleibt wie geplant, Entscheidung über SwSp-Einstieg zu Beginn KW18

### 18. April 2026 – KW16 Krankheit

- KW16 komplett ausgefallen: krank ab Mo 14. April, 0 TSS
- Readiness-Verlauf KW16: Mo 86🟢 → Di 58🟡 → Mi 77🟡 → Do 90🟢 → Fr 86🟢
- Ruhepuls leicht erhöht (59 bpm, +0,5), TSB jetzt +27,7 (sehr frisch durch Trainingspause)
- Kein Krank-Risiko-Muster in intervals.icu – Erholung scheint in Gang
- Stefan meldet sich wenn Rückkehr möglich. Bis dahin: keine Workouts geplant.
- **Plan-Impact**: Grundlagenblock (ursprgl. KW16–17) reduziert auf 1 Woche (KW17). HIT-Aufbau KW18–21 vorerst unverändert – Entscheidung bei Rückkehr.
- **Rückkehrprotokoll**: Erster Tag nur LIT, kein Kompensations-TSS, Readiness ≥ 70 vor erster Belastung

### 12. April 2026 – KW15 Abschluss + KW16 Planung
- KW15 Ist: 2 Läufe (Mo 36 TSS + Mi 41 TSS) + So LIT-1h geplant = ~114 TSS
- CTL/ATL/TSB beim Planen: 45/31/+20 → sehr frisch, HRV normal, Schlaf exzellent
- RPE Schwellenlauf: 6–7 → gut, Luft nach oben
- KW16 geplant: volle Grundlagenwoche ~446 TSS, SwSp_3x10 + KA-Einstieg + Kraft A/B
- KW15 archiviert → planung/archiv/kw15.md

### 7. April 2026
- KW15 Urlaubswoche: nur Laufen, 3 Einheiten, ~165 TSS
- Lauf-Workouts neu erstellt (manuell in TP anlegen): Easy 45min, Easy 60min, Schwelle 2×8min
- FTP auf 305W (Sentiero) aktualisiert, alle Zonen neu gesetzt
- VO2max Sentiero: 59 ml/min/kg (COROS-Wert 44 unzuverlässig)
- Profil korrigiert: HIT/VO2max ist kein Neuland – Ötztaler 2025 absolviert
- System-Upgrade: CLAUDE.md, Split-Dateien, coaching_science.md, Briefing-Template

### 4. April 2026
- FTP-Test absolviert: 317W (Coggan) → 305W (Sentiero aktiv)
- Indoor-Setup bestätigt: Wahoo + Tacx Flux S via ANT+ FE-C
- Kraft-Programm A+B definiert (Start KW16)
- Lauf-Vorlage: 2×8min @ 97–100% Schwelle

### 29. März 2026
- Projektstart, 55 Workouts kategorisiert
- Starke Grundlagenbasis vom Winter
- KA und LC neu einführen ab KW16/18
