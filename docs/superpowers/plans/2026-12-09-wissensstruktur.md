# Wissensstruktur Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Jede Regel und Kennzahl des Coaching-Projekts steht an genau einer Stelle, und ein blockierender
Check verhindert, dass neue Widersprüche committet werden – ohne dass eine Regel verloren geht.

**Architecture:** Ein Inventar-Werkzeug (`tools/regelinventar.py`) erfasst vor dem Umbau jede Aussage der
Wissensdateien und weist danach nach, dass jede ein Ziel hat. Ein Offline-Check (`consistency_check.py`) prüft
Kennzahlen, abgeleitete Werte, abgelöste Begriffe und Verweise gegen eine einzige Quelle (Kennzahlen-Block in
`athlete/profil.md`, Begriffs-Tabelle in `CLAUDE.md`). Er wird erst **nach** der Migration scharf geschaltet:
in `validate_plans.py`, als Claude-Code-Hook vor `git commit` und als eigener GitHub-Actions-Workflow.

**Tech Stack:** Python 3.11 (Standardbibliothek, pytest), Markdown, Claude-Code-Hooks (`.claude/settings.json`),
GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-09-wissensstruktur-design.md`

## Global Constraints

- **Keine Regel geht verloren.** Gestrichen wird nur mit Stefans ausdrücklichem Okay; Duplikate sind keine Streichung.
- Stefan muss jede Regeldatei selbst lesen können – Markdown, keine generierten Texte.
- Nicht anfassen: `generate.py`, `dashboard.template.html`, `intervals-mcp/`, `Workout-Library/`,
  `coaching_science.md`, `COACHING_AKTE.md` (nur neue Einträge oben), `planung/archiv/`, `athlete/fortschritt.md`,
  `planung/checkins/kw*.md`.
- Python 3.11-kompatibel (CI läuft auf 3.11), keine neuen Abhängigkeiten. Meldungen auf Deutsch.
- Git: direkt auf `main`, vor dem Push `git pull --rebase` (CLAUDE.md). Vor Commits an `planung/kw*.md`
  `python3 validate_plans.py`.
- **Check erst scharf schalten (validate_plans, Hook, CI), wenn er auf dem bereinigten Repo grün ist** – sonst
  blockiert er die laufende Wochenplanung (KW51) mitten im Umbau.
- Die Datenpipeline (COROS-Commits `data/`, Check-in-Logs `planung/checkins/`) darf der Check nie anhalten.
- **Geprüfte Dateien enthalten nur aktuelle Werte** (Stefan, 9.12.: die Historie sieht man im Dashboard). Der Verlauf
  von Kennzahlen lebt in `athlete/fortschritt.md` (Quelle des FTP-Verlauf-Charts im Dashboard), Begründungen mit alten
  Werten in `COACH_MEMORY_HINTERGRUND.md`, Ereignisse in der Akte. Alte Werte in geprüften Dateien werden bei der
  Migration dorthin verschoben (Art `Duplikat`, falls dort schon vorhanden) – nicht markiert. Der Marker `🕓` in einer
  Zeile bleibt nur als seltener Notausgang (z.B. eine Regel, die ohne den alten Wert unverständlich wäre); der
  Nachweis in Task 11 zählt die `🕓`-Zeilen, Ziel 0.
- Kennzahlen-Startwerte (Stand 9.12.2026): `ftp_w 310` · `gewicht_kg 93,6` · `schwellenpace 6:28` · `lthr 185` ·
  `hfmax 205` · `easy_cap 165` · `offset_rolle 1,00` · `lit_rolle_pct 60` · `kraft_modell L+O` · `kadenz_ziel 165–170` ·
  `ftp_baseline_w 300` (KW40-Baseline, Bezug des Winterziels +8–12 % – eine Kennzahl, keine Historie).

## Review Focus

1. **Stagen und committen in einem Befehl** (`git add … && git commit …`): Beim PreToolUse-Hook ist noch nichts
   gestaged – der Hook muss geänderte geprüfte Dateien über `git status --porcelain` erkennen, nicht über
   `--cached`. Test in Task 7.
2. **Vergangene Tage der laufenden Woche** (KW50 Mo „LIT 1h – 180W“ ist gefahren): kein Alarm. Test in Task 5.
3. **Zahlen, die wie Kennzahlen aussehen, es aber nicht sind** („FTP-Test … 331W“, „FTP-Baseline KW40 ✅ 300W“,
   „±0,6 % (… 213,3W)“, „~48 % KH“): kein Alarm. Tests in Task 4/5.
4. **Routine-Commits bei rotem Repo** (COROS-Daten, Check-in-Log, während jemand eine geprüfte Datei kaputt
   gemacht hat): Commit läuft durch, solange keine geprüfte Datei geändert ist. Test in Task 7.
5. **Check stürzt ab** (z.B. Kennzahlen-Block fehlt oder ist unlesbar): klare Meldung, Commit mit geprüften
   Dateien wird blockiert (fail closed), Commits ohne geprüfte Dateien laufen durch. Test in Task 7.

---

### Task 1: Inventar-Werkzeug

**Files:**
- Create: `tools/__init__.py` (leer), `tools/regelinventar.py`
- Test: `tests/test_regelinventar.py`

**Interfaces:**
- Produces:
  - `QUELLEN: list[str]` = `CLAUDE.md`, `COACH_MEMORY.md`, `athlete/profil.md`, `.claude/skills/coach/SKILL.md`,
    alle `.claude/skills/coach/modules/*.md`, `planung/checkins/routine_alt.md` (Kopie des heutigen
    Routine-Prompts, Task 2)
  - `zerlege(pfad: str, text: str) -> list[Einheit]` – `Einheit(id: str, quelle: str, zeile: int, text: str)`;
    eine Einheit = ein Absatz, ein Listenpunkt (inkl. Folgezeilen) oder eine Tabellenzeile. Überschriften,
    Trennlinien, Tabellenköpfe, Leerzeilen sind keine Einheiten. IDs `I-0001…` fortlaufend über alle Quellen.
  - `schreibe_inventar(einheiten, ziel: Path) -> None` – Markdown-Tabelle
    `| ID | Quelle:Zeile | Text | Ziel | Art |`, Ziel/Art leer.
  - `lies_inventar(pfad: Path) -> list[dict]` (Schlüssel `id, quelle, text, ziel, art`)
  - `nachweis(inventar: list[dict], root: Path) -> list[str]` – Befunde: Zeile ohne Ziel; Art nicht in
    `{"Regel", "Hintergrund", "Kennzahl", "Skill", "Profil", "Routine", "Duplikat", "Gestrichen (Stefan)"}`;
    Ziel-Datei oder Ziel-ID existiert nicht; bei Art `Hintergrund` steht der Text nicht wörtlich
    (whitespace-normalisiert) in `COACH_MEMORY_HINTERGRUND.md`; bei `Duplikat` verweist Ziel nicht auf eine
    andere Inventar-ID mit gültigem Ziel.
  - CLI: `python3 -m tools.regelinventar erzeugen` / `python3 -m tools.regelinventar nachweis` (Exit 1 bei Befunden)

- [ ] **Step 1: Tests schreiben** – `test_zerlege_absatz_liste_tabelle` (ein Text mit Überschrift, Absatz über
  2 Zeilen, 2 Listenpunkten, Tabelle mit Kopf + 2 Zeilen → 5 Einheiten, Zeilennummern 3/5/6/9/10),
  `test_zerlege_ids_fortlaufend_ueber_quellen`, `test_nachweis_ohne_ziel`, `test_nachweis_unbekannte_art`,
  `test_nachweis_hintergrund_nicht_woertlich`, `test_nachweis_hintergrund_woertlich_mit_umbruch_ok`,
  `test_nachweis_duplikat_kette_ok`, `test_nachweis_regel_id_fehlt` (Ziel `R-9.9` existiert nicht in
  `COACH_MEMORY.md`), `test_roundtrip_schreibe_lies` – alles mit `tmp_path`.
- [ ] **Step 2:** `python3 -m pytest tests/test_regelinventar.py -q` → FAIL (ModuleNotFoundError)
- [ ] **Step 3:** `tools/regelinventar.py` implementieren. Regel-IDs werden als Überschrift-Präfix gefunden
  (`### R-1.3 …` im Katalog, `### H-1.3 …` im Hintergrund).
- [ ] **Step 4:** Tests grün.
- [ ] **Step 5: Commit** `tools: Regelinventar – erzeugen und Nachweis ohne Regelverlust`

### Task 2: Inventar erzeugen, Zuordnung entwerfen, Widersprüche an Stefan

**Files:**
- Create: `planung/checkins/routine_alt.md` (Routine-Prompt wörtlich, per `get_trigger trig_01WYE2k5kzzLMoJyzCwHDuUv`),
  `docs/superpowers/specs/2026-12-09-regelinventar.md` (erzeugt)

- [ ] **Step 1:** Routine-Prompt lesen und wörtlich nach `planung/checkins/routine_alt.md` schreiben
  (Kopf: „Kopie des Routine-Prompts vom 9.12.2026 – wird durch `ROUTINE.md` ersetzt“).
- [ ] **Step 2:** `python3 -m tools.regelinventar erzeugen` → Inventar mit allen Einheiten. Erwartung: einige hundert Zeilen.
- [ ] **Step 3:** Für jede Einheit Ziel + Art eintragen (Entwurf). Alte Werte in geprüften Dateien (z.B. CLAUDE.md
  „vorher 305W (4iiii)“) → Ziel `athlete/fortschritt.md`/Hintergrund, Art `Duplikat` bzw. `Hintergrund`. Trennlinie aus der Spec: Methodik → `Skill`,
  Stefan-Spezifisches → `Regel` (+ `Hintergrund` für Geschichten), Zahlen → `Kennzahl`, Athletendaten → `Profil`,
  Check-in-Ablauf → `Routine`. Doppelte Aussagen → `Duplikat` auf die führende Einheit.
- [ ] **Step 4:** Widerspruchsliste als Abschnitt unten im Inventar: je Fall beide Fundstellen, was gilt, warum.
  Bereits entschieden (nur dokumentieren): Kraft L/O statt A/B (29.11.), FTP 310 (29.11.), LIT 60 % FTP (9.12.),
  `KA_1x10` = dokumentierte Ausnahme. Neu gefundene, nicht per Datum entscheidbare Fälle → Frage an Stefan.
- [ ] **Step 5: Commit** `docs: Regelinventar + Widerspruchsliste (Entwurf)`
- [ ] **Step 6: STOPP – Stefan entscheidet** die offenen Widersprüche und bestätigt etwaige Streichungen, in
  einer Nachricht. Antworten ins Inventar übernehmen, committen. Erst dann Task 8 (Migration). Tasks 3–7 dürfen
  parallel laufen.

### Task 3: Kennzahlen-Block und Begriffs-Tabelle

**Files:**
- Modify: `athlete/profil.md` (neuer Abschnitt direkt unter dem Titel), `CLAUDE.md` (neuer Abschnitt
  „Abgelöste Begriffe“ in der künftigen Zuständigkeitskarte)

**Interfaces:**
- Produces (Format, das Task 4 parst):
  - In `athlete/profil.md`:
    ```
    ## Kennzahlen (einzige Quelle – alle anderen Dateien zitieren nur)

    | Schlüssel | Wert | gültig seit | Bedeutung |
    |---|---|---|---|
    | ftp_w | 310 | 2026-11-29 | FTP in Watt (Modellwert, Test KW05/27) |
    ```
    mit allen Schlüsseln aus den Global Constraints.
  - In `CLAUDE.md`:
    ```
    ### Abgelöste Begriffe (der Check blockiert sie außerhalb von 🕓-Zeilen)

    | Begriff | ersetzt durch | seit |
    |---|---|---|
    | Kraft A | Kraft O / Kraft L | 2026-11-29 |
    | Kraft B | Kraft O / Kraft L | 2026-11-29 |
    ```

- [ ] **Step 1:** Beide Abschnitte einfügen (Werte exakt wie in Global Constraints).
- [ ] **Step 2:** `python3 validate_plans.py` → unverändert grün (Parser unberührt).
- [ ] **Step 3: Commit** `profil/CLAUDE.md: Kennzahlen-Block und abgelöste Begriffe`

### Task 4: Check-Kern – Kennzahlen

**Files:**
- Create: `consistency_check.py`
- Test: `tests/test_consistency_check.py`

**Interfaces:**
- Produces:
  - `@dataclass(frozen=True) Befund(datei: str, zeile: int, text: str)`; `str(b)` = `"{datei}:{zeile} – {text}"`
  - `HISTORIE = "🕓"`
  - `lade_kennzahlen(profil_text: str) -> dict[str, str]` – wirft `ValueError("Kennzahlen-Block fehlt …")`, wenn
    Abschnitt oder ein Pflichtschlüssel fehlt.
  - `MUSTER: dict[str, re.Pattern]` – je Schlüssel ein Muster für **gekennzeichnete** Nennungen, Gruppe 1 = Wert
  - `pruefe_kennzahlen(dateien: dict[str, str], kz: dict[str, str]) -> list[Befund]`
    (Text pro Datei; Zeilen mit `HISTORIE` werden übersprungen; der Kennzahlen-Block selbst ist ausgenommen)

- [ ] **Step 1: Tests schreiben** (alle mit Inline-Texten):
  - `test_lade_kennzahlen` – Block aus Task 3 → `kz["ftp_w"] == "310"`, `kz["schwellenpace"] == "6:28"`
  - `test_lade_kennzahlen_fehlt` → `ValueError`
  - `test_ftp_abweichung` – `"Wattvorgabe: bis zum Baseline-Test alte Zonen FTP 305; danach neue FTP"` →
    1 Befund, Text enthält `"305"` und `"310"` (heutiger Fehler im Coach-Skill)
  - `test_ftp_passt` – `"→ **FTP 310W** gesetzt"` → 0
  - `test_ftp_keine_kennzahl` – `"FTP-Test So 29.11. ✅ (10min 331W"`, `"FTP + 5km **KW05/27**"` → 0
  - `test_ftp_baseline` – `"FTP-Baseline KW40 ✅ 300W"` → 0 (eigene Kennzahl `ftp_baseline_w`), `"FTP-Baseline KW40 305W"` → 1
  - `test_historie_marker` – `"🕓 vorher FTP 305W (4iiii)"` → 0
  - `test_schwellenpace_lthr_easycap` – `"Schwellenpace 6:30/km"`, `"LTHR 179"`, `"Easy-Cap **160 bpm**"` → 3 Befunde
  - `test_kraft_modell` – `"2× pro Woche Kraft A + B"` wird **nicht** hier, sondern in Task 6 gefunden (0 Befunde)
  - `test_gewicht` – `"**93,6 kg**"` → 0, `"**94,1 kg**"` → 1
- [ ] **Step 2:** `python3 -m pytest tests/test_consistency_check.py -q` → FAIL
- [ ] **Step 3:** Implementieren. Muster-Vorgabe für `ftp_w`:
  `\bFTP\b(?![-‑ ]?(?:Test|Baseline|\+))\s*(?:von\s*|=\s*|:\s*)?\**\s*(\d{3})(?!\d)` –
  die anderen Schlüssel analog (Bezeichner unmittelbar vor dem Wert).
- [ ] **Step 4:** Tests grün.
- [ ] **Step 5: Commit** `consistency_check: Kennzahlen gegen den Kennzahlen-Block`

### Task 5: Abgeleitete Werte

**Files:**
- Modify: `consistency_check.py`, `tests/test_consistency_check.py`

**Interfaces:**
- Consumes: `Befund`, `HISTORIE`, `lade_kennzahlen` (Task 4)
- Produces:
  - `pruefe_abgeleitet(dateien: dict[str, str], kz: dict[str, str]) -> list[Befund]` mit drei Regeln:
    1. **„X % FTP … Y W“** in einer Zeile (bis 25 Zeichen Abstand, kein `|` dazwischen) → `|Y − X·ftp/100| ≤ 2`.
       Tabellenzeilen mit einer %-Zelle direkt vor einer W-Zelle (Zielwatt-Tabelle in `profil.md`) ebenso;
       Bereiche `106–112%` / `329–347W` paarweise.
    2. **LIT-Watt**: Zeile enthält `LIT` und eine Wattangabe `(\d{3})\s?W` → muss `round(lit_rolle_pct·ftp/100)`
       ± 2 sein, außer die Zeile nennt `55 %`/`55%` (Bremse) oder `HISTORIE`.
    3. **Laufzonen**: `Z([1-4])\s*:?\s*(\d:\d\d)\s*[–-]\s*(\d:\d\d)` (nur in Zeilen mit `/km` oder in der
       Laufzonen-Tabelle) → Grenzen aus `schwellenpace` in Sekunden + Offsets
       Z1 +57…+132 · Z2 +27…+57 · Z3 −18…+12 · Z4 −63…−18 (aus `profil.md` „Herkunft“);
       außerdem `100\s?%\s?=\s?(\d:\d\d)` muss `schwellenpace` sein.
  - `kw_zeilen_ab(text: str, kw: int, today: date) -> str` – ersetzt in einem Wochenplan alle Wochenplan-
    Tabellenzeilen von Tagen vor `today` durch Leerzeilen (Zeilennummern bleiben) und leert alle Abschnitte
    außer `## Wochenplan`; Wochen-Montag über `fueling_check._week_monday`.

- [ ] **Step 1: Tests schreiben:**
  - `test_prozent_watt_passt` – `"LIT auf der Rolle mit **60 % FTP** (bei FTP 310 = **186W**)"` → 0
  - `test_prozent_watt_falsch` – `"mit **60% FTP = 180W** planen"` → 1 (heutiger Fehler im Memory)
  - `test_zielwatt_tabelle` – `"| SwSp (Sweetspot) | 89% | 276W | 85–95rpm |"` und
    `"| HIT_EB (VO2max Dauer) | 106–112% | 329–347W | 100–110rpm |"` → 0; `"| MIT (Schwelle) | 101% | 305W | frei |"` → 1
  - `test_lit_zeile` – `"| Do | 🚴 LIT 45min–2h – 186W (Rolle) | 72 |"` → 0; `"| Mo | 🚴 LIT 1h – 180W (Rolle) |"` → 1;
    `"Beine schwer: 55 % (170W)"` → 0
  - `test_keine_ftp_prozente` – `"Dateien innerhalb ±0,6 % (Gesamt-Ø 214,0 vs. 213,3W)"`, `"~48 % KH"` → 0
  - `test_laufzonen` – `"Z1 7:25–8:40 · Z2 6:55–7:25 · Z3 6:10–6:40 · Z4 5:25–6:10"` + `/km` → 0;
    `"Z4 5:20–6:10/km"` → 1; `"100% = 6:28/km"` → 0; `"100% = 6:03/km"` → 1
  - `test_kw_zeilen_ab_vergangene_tage` – KW50-Ausschnitt mit Mo-Zeile „LIT 1h – 180W“, `today = date(2026,12,9)`
    → Mo-Zeile leer, Do-Zeile erhalten, Zeilenzahl gleich; danach `pruefe_abgeleitet` → 0
- [ ] **Step 2:** Tests rot. **Step 3:** implementieren. **Step 4:** grün.
- [ ] **Step 5: Commit** `consistency_check: abgeleitete Werte (FTP-Prozent, LIT, Laufzonen)`

### Task 6: Abgelöste Begriffe, Verweise, Gesamtlauf, CLI

**Files:**
- Modify: `consistency_check.py`, `tests/test_consistency_check.py`

**Interfaces:**
- Consumes: Task 4 + 5
- Produces:
  - `lade_abgeloest(claude_md: str) -> list[tuple[str, str, str]]` (Begriff, ersetzt durch, seit)
  - `pruefe_abgeloest(dateien, begriffe) -> list[Befund]` – Wortgrenzen (`\bKraft A\b`), auch in `Kraft A/B`;
    die Begriffs-Tabelle selbst ist ausgenommen
  - `pruefe_verweise(dateien, root: Path) -> list[Befund]` – Backtick-Pfade mit Endung `.md .py .zwo .json .html`
    (ohne `[`, `*`, `<`) müssen relativ zu `root` existieren, `.zwo` alternativ unter `Workout-Library/`;
    jede genannte `R-x.y` muss als Überschrift `### R-x.y` in `COACH_MEMORY.md` stehen, jede `H-x.y` in
    `COACH_MEMORY_HINTERGRUND.md`; jede `### H-x.y` braucht eine `### R-x.y` (gilt erst, wenn die Dateien existieren)
  - `kw_hinweis(claude_md: str, today: date) -> str | None` – „Aktuelle KW“-Zeile nennt nicht die ISO-Woche von `today`
  - `GEPRUEFT: list[str]` (Glob-Muster) = `CLAUDE.md`, `COACH_MEMORY.md`, `.claude/skills/coach/SKILL.md`,
    `.claude/skills/coach/modules/*.md`, `planung/checkins/ROUTINE.md`, `athlete/profil.md`,
    `planung/periodisierung.md`, `planung/langfristplan.md`, `planung/workout_index.md`, `planung/kw*.md`
    (nur ab aktueller Woche, über `kw_zeilen_ab`)
  - `gepruefte_dateien(root: Path, today: date) -> dict[str, str]`
  - `pruefe_repo(root: Path, today: date) -> tuple[list[Befund], list[str]]` (Befunde, Hinweise)
  - `main(argv: list[str]) -> int` – ohne Argumente: Befunde je Zeile `[WIDERSPRUCH] datei:zeile – text`,
    Hinweise `[HINWEIS] …`, Exit 1 bei Befunden; `--hook` siehe Task 7

- [ ] **Step 1: Tests schreiben:**
  - `test_abgeloest_kraft` – `"2× pro Woche Kraft A + B"` → 1; `"| Mo | 🚴 LIT locker (Rolle) + 💪 Kraft A |"` → 1;
    `"Kraft O ohne Beine"` → 0; `"🕓 bis 28.11. Kraft A/B"` → 0
  - `test_verweise` (tmp_path) – `` `modules/retro.md` `` existiert → 0, `` `modules/fehlt.md` `` → 1,
    `` `planung/kw[N].md` `` → 0, `R-2.1` ohne Überschrift → 1, `### H-1.1` ohne `### R-1.1` → 1
  - `test_kw_hinweis` – „KW50 (7. – 13. Dezember 2026)“ mit `date(2026,12,9)` → None, mit `date(2026,12,14)` → Text
  - `test_pruefe_repo_heute_rot` – auf einer Kopie des echten Repos (`shutil.copytree` der GEPRUEFT-Dateien nach
    `tmp_path`) mit `today = date(2026,12,9)`: Befunde enthalten mindestens SKILL „FTP 305“, SKILL „Kraft A“,
    COACH_MEMORY §7 „Kraft A/B“, `kw51.md` „Kraft A“. (Dieser Test hält den Ausgangszustand fest; er wird in
    Task 9 durch `test_pruefe_repo_gruen` ersetzt.)
  - `test_main_exit_codes` – sauberes tmp-Repo → 0, mit Befund → 1
- [ ] **Step 2:** rot. **Step 3:** implementieren. **Step 4:** grün; `python3 consistency_check.py` auf dem
  echten Repo → Exit 1 mit den erwarteten Altbefunden (Liste ins Inventar, Abschnitt Widersprüche, ergänzen).
- [ ] **Step 5: Commit** `consistency_check: abgelöste Begriffe, Verweise, Gesamtlauf`

### Task 7: Hook-Modus

**Files:**
- Modify: `consistency_check.py`, `tests/test_consistency_check.py`

**Interfaces:**
- Produces: `hook(stdin_json: str, root: Path, today: date, status: Callable[[], list[str]]) -> tuple[int, str]`
  – `status()` liefert die Pfade aus `git status --porcelain` (geändert, gestaged, neu).
  Rückgabe `(0, "")` = durchlassen, `(2, meldung)` = blockieren (Claude-Code-PreToolUse: Exit 2, Meldung auf stderr).
  `main(["--hook"])` liest stdin, ruft `hook`, schreibt Meldung auf stderr, gibt den Code zurück.

- [ ] **Step 1: Tests schreiben:**
  - `test_hook_kein_commit` – `{"tool_input":{"command":"git status"}}` → 0
  - `test_hook_commit_ohne_gepruefte_dateien` – Befehl `git add data/coros_wellness.json && git commit -m x`,
    status `["data/coros_wellness.json"]`, Repo **rot** → 0
  - `test_hook_add_und_commit_in_einem_befehl` – Befehl `git add COACH_MEMORY.md && git commit -m x`,
    status `["COACH_MEMORY.md"]`, Repo rot → 2, Meldung enthält `"WIDERSPRUCH"` und Datei:Zeile
  - `test_hook_gruen` – geprüfte Datei geändert, Repo grün → 0
  - `test_hook_absturz_fail_closed` – Kennzahlen-Block fehlt, geprüfte Datei geändert → 2, Meldung beginnt mit
    `"Konsistenz-Check abgestürzt"`; dieselbe Lage ohne geänderte geprüfte Datei → 0
  - `test_hook_ungueltiges_json` → 0 (kein Commit erkennbar, nichts blockieren)
- [ ] **Step 2:** rot. **Step 3:** implementieren. **Step 4:** grün.
- [ ] **Step 5: Commit** `consistency_check: Hook-Modus für git commit`

### Task 8: Migration – Regelkatalog und Hintergrund

**Voraussetzung:** Task 2 Step 6 (Stefans Entscheidungen) erledigt.

**Files:**
- Modify: `COACH_MEMORY.md`
- Create: `COACH_MEMORY_HINTERGRUND.md`
- Modify: `docs/superpowers/specs/2026-12-09-regelinventar.md` (Ziel/Art final)

- [ ] **Step 1:** Kopf von `COACH_MEMORY.md` neu: Zweck, Pflegeregel (ersetzen statt ergänzen, Geschichte nach
  Hintergrund, Kennzahlen nur aus `profil.md` zitieren), Leseregel aus der Spec („Ist die Anwendung einer Regel
  nicht eindeutig – und bei jeder Korrektur durch Stefan – den Hintergrund lesen“).
- [ ] **Step 2:** Jeden Eintrag umbauen zu `### R-<Abschnitt>.<n> <Titel>` + `**Anwenden:**` (1–4 Zeilen) +
  `**Warum:**` (1 Satz) + `→ H-<…>` falls Geschichte vorhanden. Abschnitte 1–8 bleiben.
- [ ] **Step 3:** Geschichten, Belege, Zitate **wörtlich** nach `COACH_MEMORY_HINTERGRUND.md` unter
  `### H-<…> <Titel>`. Ausnahmen der Bibliothek (`KA_1x10_SwSp_3x12`, `IE_SwSp-FatMax-nüchtern`, `5x12LC`) als
  eigene Regel in Abschnitt 6.
- [ ] **Step 4:** Inventar-Zeilen dieser Quelle auf finale Ziele setzen;
  `python3 -m tools.regelinventar nachweis` → keine Befunde für `COACH_MEMORY.md`.
- [ ] **Step 5: Commit** `COACH_MEMORY: Regelkatalog mit IDs, Fallgeschichten wörtlich in den Hintergrund`

### Task 9: Migration – Skill, Module, CLAUDE.md, Profil, Routine

**Files:**
- Modify: `.claude/skills/coach/SKILL.md`, `.claude/skills/coach/modules/*.md`, `CLAUDE.md`, `athlete/profil.md`,
  `planung/kw51.md` („Kraft A“ → Kraft O), `tests/test_consistency_check.py`
- Create: `planung/checkins/ROUTINE.md` (Inhalt von `routine_alt.md`, Regeln als Verweise auf `R-…`)
- Delete: `planung/checkins/routine_alt.md` (erst nach Nachweis)

- [ ] **Step 1:** SKILL + Module: Kennzahlen nur zitieren oder auf `profil.md` → Kennzahlen verweisen; Memory-
  Duplikate durch `R-…`-Verweis ersetzen; Methodik bleibt an ihrem Schritt (Trennlinie der Spec); bekannte Altlasten
  korrigieren (Kraft L/O, FTP-305-Schritt, KA-Warmup-Ausnahme).
- [ ] **Step 2:** CLAUDE.md: „Dateistruktur“ wird **Zuständigkeitskarte** (Thema → führende Datei → Stellen, die
  verweisen und mitgezogen werden müssen), dazu die Begriffs-Tabelle aus Task 3; Regeln im Wortlaut, die anderswo
  führen, werden Verweise; Kopftabelle bleibt.
- [ ] **Step 3:** `ROUTINE.md` anlegen; `README.md` in `planung/checkins/` verweist darauf. Neu darin (Spec §3):
  „Blockiert der Konsistenz-Check einen Commit (z.B. Wochenplan nach Stefans Ok), nicht umgehen – nicht
  committen und den Befund in der Push-Nachricht nennen.“
- [ ] **Step 4:** `python3 consistency_check.py` → Exit 0 (null Befunde). Fehlalarm → Muster korrigieren **mit
  neuem Test**, nie die Datei verbiegen.
- [ ] **Step 5:** `test_pruefe_repo_heute_rot` ersetzen durch `test_pruefe_repo_gruen` (Kopie des Repos → 0 Befunde)
  plus `test_rot_gruen_probe`: in der Kopie `ftp_w` auf 320 setzen → Befunde in mindestens 3 Dateien.
- [ ] **Step 6:** `python3 -m tools.regelinventar nachweis` → Exit 0 über **alle** Quellen; dann `routine_alt.md` löschen
  und Inventar-Ziele `Routine` auf `planung/checkins/ROUTINE.md` zeigen lassen (Nachweis erneut 0).
- [ ] **Step 7:** `python3 -m pytest -q` (alle grün) und `python3 validate_plans.py` (grün).
- [ ] **Step 8: Commit** `Wissensstruktur: Skill/CLAUDE.md/Profil auf Verweise, Check-in-Ablauf im Repo`

### Task 10: Scharf schalten

**Files:**
- Modify: `validate_plans.py`, `.claude/settings.json`, `tests/test_validate_plans_consistency.py` (neu)
- Create: `.github/workflows/consistency.yml`

- [ ] **Step 1: Test schreiben** `test_validate_plans_meldet_widerspruch` – `validate_plans.consistency_problems(root,
  today)` liefert `[(datei, text)]`; mit tmp-Repo, das `FTP 305` enthält → 1 Eintrag. Rot.
- [ ] **Step 2:** `consistency_problems(root: Path, today: date) -> tuple[list[tuple[str, str]], list[str]]` in
  `validate_plans.py`, in `main()` nach dem Workout-Check wie die anderen Prüfungen ausgeben (`[FEHLER]`, `[HINWEIS]`).
  Docstring ergänzen. Grün.
- [ ] **Step 3:** Hook in `.claude/settings.json` unter `"PreToolUse"`: Matcher `"Bash"`, Befehl
  `cd "$CLAUDE_PROJECT_DIR" && python3 consistency_check.py --hook`. Bestehende Hooks unverändert lassen.
- [ ] **Step 4:** Probe in dieser Session: in einer geprüften Datei vorübergehend `FTP 305` eintragen, `git add … &&
  git commit …` → blockiert mit Meldung; zurücksetzen; Commit einer Datei unter `data/` → läuft (danach zurücknehmen
  oder echten Commit nutzen).
- [ ] **Step 5:** `.github/workflows/consistency.yml`: bei `push` auf `main` (alle Pfade), Python 3.11,
  `python consistency_check.py`; eigener Workflow, `build.yml` bleibt unverändert.
- [ ] **Step 6:** CLAUDE.md-Regelzeile zu `validate_plans.py` um den Konsistenz-Check ergänzen; Coach-Skill Schritt
  „Am Ende“: Regeländerung → Zuständigkeitskarte prüfen.
- [ ] **Step 7:** `python3 -m pytest -q`, `python3 validate_plans.py`, `python3 consistency_check.py` → grün.
- [ ] **Step 8: Commit + Push**, danach GitHub-Actions-Lauf von `consistency.yml` prüfen (grün).

### Task 11: Nachweis und Übergabe

- [ ] **Step 1:** Stefan wählt 10 Regeln aus dem Inventar → je alter Wortlaut gegen neuen, als Tabelle an Stefan.
- [ ] **Step 2:** Probe-Planung KW51 nach dem Coach-Skill **ohne Commit und ohne Kalender** gegen die bestehende
  KW51-Vorlage: gleiche Kern-Einheiten, Module-Zeile vollständig, angewendete Regeln per ID nachvollziehbar.
  Abweichungen erklären oder beheben.
- [ ] **Step 3:** `grep -c 🕓` über die geprüften Dateien berichten (Ziel 0; jede verbleibende Zeile begründen).
  Zeichenzahl „was der Coach vor einer Planung liest“ vorher/nachher berichten (Information, kein Ziel).
- [ ] **Step 4:** Routine-Prompt des Morgen-Check-ins auf „Repo vorbereiten (wie bisher Abschnitt 1), dann
  `planung/checkins/ROUTINE.md` lesen und befolgen“ kürzen – **erst nach Stefans Okay** zur Probe, per
  `update_trigger`; am nächsten Morgen den Lauf kontrollieren.
- [ ] **Step 5:** Akte-Eintrag oben, Commit + Push.
