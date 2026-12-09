# Wissensstruktur: jede Regel an einer Stelle, Widersprüche werden blockiert

*Design · 9.12.2026 · Weg B (Stefan: „Weg B klingt am sinnvollsten“)*

## Warum

Stefan: „Du machst häufiger Fehler, ich habe Angst dass es zu viel ist und du dadurch Dinge übersiehst und
vergisst.“ – „Mir ist wichtig, dass die Qualität nicht leidet und das Projekt gut strukturiert ist, damit du
immer Bescheid weißt und Fehler nicht mehr passieren. Änderungen sollten auch immer an allen relevanten Stellen
nachgezogen werden. Nicht dass Widersprüche entstehen, wie aktuell oft der Fall.“

Befund vom 9.12.2026 (Recherche im Repo):

1. **Menge:** Vor einer Wochenplanung liest der Coach ~130.000 Zeichen, davon 60.000 `COACH_MEMORY.md`
   (50 Einträge). Regel und Fallgeschichte sind gemischt, die eigentliche Anweisung steht oft im dritten Absatz.
2. **Widersprüche durch Kopien.** Dieselbe Regel steht an bis zu drei Stellen, nicht alle werden nachgezogen.
   Belegte Fälle:
   - `SKILL.md` Kraft: „2× pro Woche Kraft A + B“ – gilt seit 29.11. nicht mehr (Hybrid L + O)
   - `COACH_MEMORY.md` §7 „Kraft: 2× Kraft A/B“ – widerspricht §2 derselben Datei
   - `SKILL.md` Rad-Workouts Schritt 4: „bis zum Baseline-Test alte Zonen FTP 305“ – überholt
   - Check-in-Routine (Prompt liegt in der Routine, **nicht im Repo**): Beispiel „Kraft A“, eigene Kopie
     von LTHR 185 und Bewertungsregeln
   - `KA_1x10_SwSp_3x12.zwo` widerspricht der KA-Warmup-Regel im Skill (Befund vom Warmup-Check)
   - Kennzahlen (FTP 310, Schwellenpace 6:28, LTHR 185, Easy-Cap 165, Gewicht) stehen in 4–9 Dateien
   - LIT auf der Rolle: `COACH_MEMORY.md` §6 „60% FTP = 180W“, `profil.md` „58% = 180W, empirischer Wert, kein
     FTP-Prozentsatz“ – gleicher Wattwert, widersprüchliche Begründung (gefunden bei der Prüfung des Designs)
3. **Was nachweislich hält:** automatische Prüfungen. Ein Memory-Eintrag allein hat am 3.11./7.11. nicht
   gereicht (gleicher Fehlertyp vier Tage später wieder); `validate_plans.py` mit Fueling-Check (8.11.) und
   Warmup-Check (9.12.) haben gehalten.
4. **Was die Größe nicht erklärt:** Ein Teil der Fehler kam aus Urteilen vor dem Blick in die Daten
   (Laufzonen-HF 26.7., Étape-Zeitschätzung 23.10., Lauf-Pace-Diagnose 6.12.). Dagegen hilft Kürzen nicht,
   sondern festgeschriebene Prüfschritte – die bleiben, wo sie sind, und werden im Regelkatalog sichtbarer.

## Ziele

- **Jede Regel und jede Kennzahl hat genau eine führende Stelle.** Andere Dateien verweisen dorthin oder
  zitieren sie – und dann prüft eine Maschine, dass das Zitat stimmt.
- **Widersprüche werden beim Commit blockiert**, egal welche Datei geändert wurde und egal ob Coach,
  Check-in-Routine oder Stefan lokal committet.
- **Was der Coach immer liest, ist kurz und vollständig:** jede gültige Regel als knappe Anweisung mit einem
  Satz Begründung; die Geschichte dahinter ist einen Klick entfernt.
- **Beim Ändern einer Regel ist klar, welche Stellen betroffen sind** (Zuständigkeitskarte).
- Die heute bekannten Widersprüche sind aufgelöst.

## Nicht-Ziele

- Dashboard-Code (`generate.py`, Template, Tests), `intervals-mcp/`, Workout-Bibliothek, `coaching_science.md`.
- `COACHING_AKTE.md` umschreiben. Sie ist Historie, der Coach liest nur die obersten Einträge – sie bleibt
  wie sie ist. Sie ist **nie** Quelle einer Regel.
- Archiv-, Fortschritts- und Check-in-Dateien (`planung/archiv/`, `athlete/fortschritt.md`,
  `planung/checkins/kw*.md`): Historie, alte Werte sind dort richtig.
- Der intervals.icu-Konnektor (verworfen, 9.12.).
- Eine Zeichenzahl als Ziel. Kürzer wird es als Folge, nicht als Maßstab.

## Anti-Ziele (wäre gescheitert, auch wenn es technisch läuft)

- **Eine Regel geht verloren** oder wird beim Kürzen sinnverändert.
- **Begründungen fehlen**, sodass der Coach Regeln mechanisch statt verständig anwendet.
- Stefan kann seine Regeln nicht mehr selbst lesen (keine generierten Texte, keine Datenbank).
- Der Check meldet so viel Unsinn (Fehlalarme bei historischen Werten), dass er umgangen wird.
- Ein Coaching-Ergebnis wird schlechter, weil Wissen hinter einem Verweis liegt, den der Coach nicht öffnet.

## Ansätze (besprochen am 9.12.)

| | Was | Abwägung |
|---|---|---|
| A | Einmal aufräumen: führende Stellen, Widersprüche raus, Memory teilen | ohne Wache driftet es wieder auseinander |
| **B ✅** | **A + Kennzahlen an einer Quelle + automatischer Widerspruchs-Check + Zuständigkeitskarte** | etwas mehr Aufwand; die Karte für nicht-zahlenförmige Regeln bleibt Disziplin |
| C | Alles in eine strukturierte Datei, Texte daraus erzeugen | größtes Verlustrisiko beim Übertragen, für Stefan schwer lesbar |

Stefan hat B gewählt.

## Design

### 1. Führende Stellen (wer besitzt was)

| Wissen | Führende Datei | Andere dürfen … |
|---|---|---|
| Kennzahlen (FTP, Gewicht, Schwellenpace, LTHR, HFmax, Easy-Cap, Offset, Kraft-Modell, Kadenz-Ziel) | `athlete/profil.md` → neuer Block **„Kennzahlen“** | zitieren – wird geprüft |
| Athlet: Zonen, Geräte, Events, Kraftprogramm | `athlete/profil.md` | verweisen |
| Gelernte, **Stefan-spezifische** Regeln und Korrekturen (was nicht aus Daten oder allgemeiner Methodik folgt) | `COACH_MEMORY.md` (Regelkatalog) | verweisen per Regel-ID |
| Fallgeschichten zu den Regeln | `COACH_MEMORY_HINTERGRUND.md` (neu) | – |
| Ablauf des Coachings (Schritte, Formate, Tools) **und Trainingsmethodik**, die an einem Schritt angewendet wird (Readiness-Tabelle, Lauf-Budget +10 %, Concurrent-Check, KA-Parameter, …) | `.claude/skills/coach/SKILL.md` + `modules/` | verweisen; Kennzahlen nur zitieren (geprüft) |
| Ablauf des Morgen-Check-ins | `planung/checkins/ROUTINE.md` (neu, ins Repo gezogen) | – |
| Saison, Blöcke | `planung/periodisierung.md` | verweisen |
| Aktueller Wochenstand | `planung/kw[N].md` | CLAUDE.md-Kopftabelle zitiert (s. 4) |
| Wissenschaft | `coaching_science.md` | verweisen |
| Historie | `COACHING_AKTE.md`, Archiv, Fortschritt, Check-in-Logs | – |

**Trennlinie Skill ↔ Memory:** Methodik bleibt im Skill an dem Schritt, an dem sie gebraucht wird – der Skill
wird nicht ausgehöhlt, Wissen liegt nicht hinter einem Verweis. Ins Memory gehört, was über Stefan gelernt oder von
ihm korrigiert wurde. Steht eine Regel heute in beiden, bleibt sie dort, wo sie angewendet wird, und die andere
Stelle verweist. Im Zweifel: dort, wo der Coach sie im Ablauf zwingend liest.

### 2. `COACH_MEMORY.md` wird Regelkatalog

- Abschnitte 1–8 bleiben (Stefan kennt sie). Jede Regel bekommt eine **stabile ID** (`R-1.3`, …).
- Pro Regel: Überschrift, **Anwenden:** 1–4 Zeilen Anweisung, **Warum:** ein Satz,
  `→ Hintergrund H-1.3` wenn es eine Geschichte gibt.
- Fallgeschichten, Belege, Zitate, Vorher-Nachher wandern **wörtlich** nach `COACH_MEMORY_HINTERGRUND.md`
  unter derselben ID.
- Regel für den Coach (steht oben im Katalog): **Betrifft die aktuelle Aufgabe eine Regel, deren Anwendung
  nicht eindeutig ist, den Hintergrund lesen.** Bei Korrekturen durch Stefan immer.
- Abschnitt 7 (Rahmenentscheidungen) wird ebenfalls auf Widersprüche zu den Regeln geprüft und bereinigt.

### 3. Widerspruchs-Check `consistency_check.py` (blockierend)

Drei Prüfungen, alle offline (kein Netz, < 1 s):

**a) Kennzahlen.** Der Kennzahlen-Block in `profil.md` ist eine Markdown-Tabelle mit festen Schlüsseln
(`ftp_w`, `gewicht_kg`, `schwellenpace`, `lthr`, `hfmax_lauf`, `easy_cap`, `offset_rolle`, `kraft_modell`, …).
Für jeden Schlüssel gibt es ein Erkennungsmuster für **gekennzeichnete** Nennungen (z.B. „FTP **310W**“,
„FTP 310 W“, „Schwellenpace 6:28“, „LTHR 185“). Gefunden in einer geprüften Datei mit anderem Wert → Fehler mit
Datei, Zeile, Ist, Soll. Nennungen mit Historienmarker in derselben Zeile („vorher“, „alt“, „bis“, „seit … war“,
ein Datum vor dem `gültig_seit` der Kennzahl …) sind erlaubt – genaue Regel siehe „Dem Builder überlassen“.

**a2) Abgeleitete Werte.** Zahlen, die aus einer Kennzahl gerechnet sind, werden mitgeprüft, damit das nächste
FTP-Update (Test KW05/27) keine Altlasten hinterlässt:
- „X% FTP … Y W“ in einer Zeile → Y muss X % × `ftp_w` sein (Toleranz ±2 W bzw. Rundung auf 5 W).
- Laufzonen-Paces und „100% = m:ss/km“ → aus `schwellenpace` gerechnet (Zonengrenzen aus `profil.md`).
- LIT auf der Rolle ist **60 % FTP** (Stefan, 9.12.2026 – vorher widersprüchlich „60 % = 180 W“ / „58 %, 180 W
  fest“). Kennzahl `lit_rolle_pct = 60`; jede LIT-Wattangabe in geprüften Dateien wird daraus nachgerechnet.
- Die Tabelle „Workout-Zielwattwerte“ in `profil.md` wird ebenfalls nachgerechnet.

**b) Abgelöste Begriffe.** Eine Liste in der Zuständigkeitskarte: Begriff → ersetzt durch → seit.
Startbestand: „Kraft A“, „Kraft B“, „Kraft A/B“ → Kraft L/O seit 29.11.2026. Kommt ein abgelöster Begriff in einer
geprüften Datei vor (außerhalb einer als Historie markierten Zeile) → Fehler.

**c) Verweise.** Jede im Coach-Skill, in `ROUTINE.md`, CLAUDE.md und im Regelkatalog genannte Datei,
jedes Modul und jede Regel-/Hintergrund-ID existiert. Jede Hintergrund-ID hat eine Regel.

**Geprüfte Dateien:** CLAUDE.md, `COACH_MEMORY.md`, Coach-Skill + Module, `planung/checkins/ROUTINE.md`,
`athlete/profil.md` (außer dem Kennzahlen-Block selbst), `planung/periodisierung.md`, `planung/langfristplan.md`,
`planung/workout_index.md`, offene Wochenpläne (`planung/kw*.md` ab aktueller Woche).
**Nicht geprüft:** Historie (s. Nicht-Ziele), `COACH_MEMORY_HINTERGRUND.md` (Geschichten enthalten alte Werte).

**Wann er läuft – dreifach:**
- in `validate_plans.py` (wie Fueling- und Warmup-Check), damit die bestehende Pflicht ihn mitnimmt;
- als **Claude-Code-Hook vor jedem `git commit`** (`.claude/settings.json`, PreToolUse auf Bash mit
  `git commit`) – **blockierend nur, wenn der Commit eine geprüfte Datei enthält**. Die stündlichen
  COROS-Daten-Commits und die Check-in-Log-Commits berühren keine geprüfte Datei und laufen immer durch; die
  Datenpipeline des Dashboards kann der Check nicht anhalten. Blockiert er einen Commit der Check-in-Routine
  (z.B. Wochenplan-Änderung nach Stefans Ok), meldet die Routine das in der Push-Nachricht und committet nicht.
- in GitHub Actions als eigener Schritt bei jedem Push: **sichtbar rot, aber ohne den Dashboard-Build zu
  stoppen**. Er fängt Commits ab, die nicht aus einer Claude-Session kommen (Stefan lokal ohne Claude, Bot).

Tests nach dem Muster von `fueling_check`/`workout_check`: jede Prüfung mit echtem Fehlerfall aus dem heutigen
Repo (die belegten Widersprüche oben) als Testfall, plus Gegenprobe ohne Fehlalarm auf dem bereinigten Repo,
plus Rot-Grün-Probe (Regel abschalten → Tests fallen).

### 4. CLAUDE.md wird Wegweiser

- Kopftabelle bleibt (Stefan und die Check-in-Routine nutzen sie), aber Kennzahlen darin werden vom Check gegen
  `profil.md` geprüft.
- Die Zeile „Aktuelle KW“: Check meldet, wenn die KW in CLAUDE.md nicht der laufenden ISO-Woche entspricht –
  **als Hinweis, nicht blockierend** (Montag vor der Planung ist sie legitim alt).
- Neu: **Zuständigkeitskarte** („Wo steht was / Was ziehe ich mit“): Thema → führende Datei → Stellen, die
  darauf verweisen, + Liste abgelöster Begriffe. Ersetzt die bisherige Dateistruktur-Tabelle (Inhalt geht
  darin auf).
- Regeln im Wortlaut, die heute in CLAUDE.md stehen und auch im Memory/Skill stehen, werden zu Verweisen.

### 5. Check-in-Routine zieht ins Repo

Der Routine-Prompt ist eine geplante Aufgabe in Stefans claude.ai-Konto („Morgen-Check-in Coach“, stündlich
8:10–13:10). Der Coach kann ihn mit den Routine-Tools lesen (`list_triggers`/`get_trigger`) und ändern
(`update_trigger`). Er (heute nur in der Routine gespeichert, ~9.000 Zeichen) wird nach
`planung/checkins/ROUTINE.md` verschoben; der Prompt der Routine wird auf „Repo vorbereiten, dann
`planung/checkins/ROUTINE.md` lesen und befolgen“ gekürzt. Damit ist er versioniert, wird vom Check geprüft und
bei Regeländerungen mitgezogen. Die Bewertungsregeln (SwSp/VO2max/Lauf-Intervalle) bekommen Regel-IDs im
Katalog statt eigener Kopie.

### 6. Migration ohne Regelverlust

1. **Inventar vorher:** Jede Anweisung aus CLAUDE.md, Coach-Skill + Modulen, `COACH_MEMORY.md`, `profil.md`
   und Routine-Prompt wird als Zeile erfasst (Quelle, Zeile, Wortlaut) →
   `docs/superpowers/specs/2026-12-09-regelinventar.md`.
2. **Zuordnung:** Jede Zeile bekommt ihr Ziel (Regel-ID / Kennzahl / Skill-Schritt / Hintergrund) oder
   „Duplikat von …“ oder „Widerspruch – Entscheidung nötig“.
3. **Widersprüche:** Wo das Datum eindeutig sagt, was gilt (z.B. Kraft L/O seit 29.11.), gilt das Neuere und es
   wird im Inventar so markiert. Wo nicht eindeutig: **Stefan entscheidet**, gesammelt in einer Nachricht.
4. **Streichungen:** keine ohne Stefans Okay. Duplikate sind keine Streichung (die Regel lebt an der
   führenden Stelle weiter).
5. **Nachweis:** Skript prüft, dass jede Inventarzeile ein existierendes Ziel hat; Stichprobe von 10 Regeln,
   die Stefan aussuchen darf, Wortlaut alt gegen neu.
6. **Funktionsprobe:** Nach dem Umbau eine Probe-Planung KW51 (ohne Commit, ohne Kalender) gegen die
   echte KW51 halten – gleiche Kern-Einheiten, gleiche Regeln angewendet, Module-Zeile vollständig.

### 7. Reihenfolge

1. Inventar + Zuordnung → Widerspruchsliste an Stefan.
2. Kennzahlen-Block in `profil.md`, Zuständigkeitskarte in CLAUDE.md.
3. `consistency_check.py` testgetrieben, mit den heutigen Widersprüchen als rote Fälle.
4. Umbau Memory → Katalog + Hintergrund; Skill/Module/CLAUDE.md auf Verweise; `ROUTINE.md`.
5. Check grün auf dem bereinigten Repo, Hook aktiv, Inventarnachweis, Probe-Planung.
6. Routine-Prompt kürzen (sichtbare Änderung an Stefans Routine – erst nach grünem Repo).

### 8. Bibliotheks-Ausnahme `KA_1x10_SwSp_3x12.zwo`

Die Bibliothek bleibt unangetastet (Nicht-Ziel). Die Abweichung wird als Ausnahme im Regelkatalog geführt
(„KA_1x10 hat keine Treppe – vor Einsatz Warmup per `workout_steps` ergänzen“), gemeinsam mit den beiden anderen
Warmup-Ausnahmen aus dem Warmup-Check. Damit ist es kein Widerspruch mehr, sondern eine dokumentierte Ausnahme.

## Was Stefan entschieden hat

- Konnektor nicht verfolgen.
- LIT auf der Rolle = 60 % FTP, skaliert mit der FTP (9.12., bereits umgesetzt).
- Weg B.
- Qualität vor Kürze; Änderungen müssen überall nachgezogen werden.

## Calls des Coaches (zur Prüfung beim Lesen)

- Memory-Teilung in Katalog + Hintergrund mit stabilen IDs.
- Check zusätzlich als Commit-Hook (nicht nur in `validate_plans.py`).
- Check-in-Routine-Prompt ins Repo.
- CLAUDE.md-KW-Abweichung nur als Hinweis.
- Akte, Archiv, Fortschritt bleiben unangetastet.
- Trennlinie: Methodik bleibt im Skill, Stefan-Spezifisches ins Memory.
- Abgeleitete Werte (Watt aus %FTP, Laufzonen aus Schwellenpace) werden mitgeprüft.
- Hook blockiert nur Commits mit geprüften Dateien; GitHub-Actions-Schritt als sichtbares Warnsignal ohne
  Build-Stopp.
- `KA_1x10` bleibt in der Bibliothek, wird dokumentierte Ausnahme.

## Dem Builder überlassen

- Genaue Muster pro Kennzahl und die Historienmarker-Regel – Maßstab: auf dem bereinigten Repo null
  Fehlalarme, alle belegten Widersprüche oben werden gefunden.
- Format der Regel-IDs und des Kennzahlen-Blocks, solange Stefan es lesen kann.
- Hook-Umsetzung im Detail (Matcher, Ausgabe), solange ein fehlgeschlagener Check den Commit verhindert und
  die Meldung sagt, was wo zu ändern ist.
