# iPhone-Widget „Coach Heute“ Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Der Generator schreibt bei jedem Rebuild `docs/widget.json`, das Widget liest sie und wird als privates Claude-Artefakt veröffentlicht.

**Architecture:** Zwei reine Funktionen in `generate.py` (`short_workout`, `build_widget_data`) aus dem bereits gebauten Dashboard-Kontext; `main()` schreibt die Datei neben `dashboard.html`. Der Workflow committet `docs/` schon – keine Workflow-Änderung. Widget-Code in `widget-ios/` liest die Datei per fetch.

**Tech Stack:** Python 3.11, pytest; Widget: JavaScript (Claude-Widget-Runtime), Prüfung mit `check.mjs` des Widget-Skills.

**Spec:** `docs/superpowers/specs/2026-12-17-iphone-widget-design.md`

## Global Constraints
- `short` höchstens 15 Zeichen.
- Keine HRV, kein Schlaf, kein Gewicht, keine Ruhepuls-Werte in `docs/widget.json`.
- `readiness` = `null`, wenn `biometrics_pending`.
- Werte identisch zum Dashboard (gleiche Kontext-Felder, keine neue Berechnung).
- Widget-Host: `hallo-jpg.github.io`, Pfad `/coaching-dashboard/widget.json`.

## Review Focus
- Woche ohne Plan-Datei (leere `days`) → `days: []`, Widget zeigt „Kein Plan“ – Test in Task 1.
- Fitness-Chart nicht verfügbar (`{"available": False}`) → `ctl_hist: []`, `ctl_fc: []` – Test in Task 1.
- Einheitsname nur aus Emojis/leer → `short` = „Training“ statt leerer String – Test in Task 1.
- Sehr langer Name ohne Leerzeichen → hart auf 15 Zeichen – Test in Task 1.
- Generator-Fehler beim Schreiben der Widget-Datei darf `dashboard.html` nicht verhindern – Reihenfolge in Task 2 (Dashboard zuerst schreiben).

---

### Task 1: Widget-Daten im Generator

**Files:**
- Modify: `generate.py` (neue Funktionen vor `# ── Renderer + entry point`)
- Test: `tests/test_widget_data.py`

**Interfaces:**
- Produces: `short_workout(text: str) -> str`; `build_widget_data(ctx: dict, monday: date, now: datetime) -> dict` mit den Schlüsseln der Spec.

- [ ] **Step 1: Failing tests** – `short_workout`:
  `"LIT 45min – 186W (Rolle) + 💪 Kraft O"` → `"LIT 45min"`; `"HIT_EB 4×6min – 341W (Rolle)"` → `"HIT_EB 4×6min"`; `"Lauf-VO2max 4×800m – 4:30–4:42 pro 800m"` → `"Lauf 4×800m"`; `"Lauf-Intervalle VO2max 4×3min"` → `"Lauf 4×3min"`; `"🤸 Plyo + 🏃 Longrun 54min progressiv + 💪 Kraft L"` → `"Longrun 54min"`; `"Longrun locker (optional, vor der Abfahrt)"` → `"Longrun"`; `"Ruhetag"` → `"Ruhetag"`; `"💪"` → `"Training"`; `"A"*30` → 15 Zeichen; alle Fälle `len <= 15`.
  `build_widget_data`: Kontext mit 7 Tagen (tag Mo…So, workout, tss_plan, kern, done, rest), readiness_score 75, ctl 41.2, atl 49.0, tss_ist 123, tss_plan 414, kw 51, fitness_chart mit `pts` (50 Ist-Punkte `p=0`, 20 Prognose `p=1`) → `days[3]["date"] == "2026-12-17"` bei monday 14.12., `tsb == -7.8`, `len(ctl_hist) == 42`, `ctl_fc[0] == ctl_hist[-1]`, `len(ctl_fc) == 15`, kein Schlüssel `hrv`/`sleep_h`; `biometrics_pending=True` → `readiness is None`; leere Tage → `days == []`; `fitness_chart={"available": False}` → leere Listen.
- [ ] **Step 2:** `pytest tests/test_widget_data.py -v` → FAIL (ImportError).
- [ ] **Step 3:** Implementieren. `short_workout`: Emojis/Symbole entfernen; vor „ – “ schneiden; an „ + “ teilen, Teile „Plyo“/„Kraft …“ verwerfen, ersten verbleibenden nehmen; Klammern weg; „progressiv“, „locker“, „lang“ bleibt; `Lauf-…` mit `\d+×\S+` → „Lauf “ + Treffer; > 15 → an letzter Wortgrenze ≤ 15, sonst hart.
- [ ] **Step 4:** Tests PASS, dazu `pytest -q` komplett grün.
- [ ] **Step 5:** Commit.

### Task 2: Datei schreiben

**Files:** Modify `generate.py` → `main()`; Test `tests/test_widget_data.py`

- [ ] **Step 1: Failing test** `test_main_writes_widget_json` (build_context + render gemockt, tmp-Arbeitsverzeichnis): nach `main()` existieren `docs/dashboard.html` und `docs/widget.json`, JSON parsbar mit `days`.
- [ ] **Step 2:** FAIL. **Step 3:** `main()` schreibt nach dem Dashboard `docs/widget.json` (`ensure_ascii=False`). **Step 4:** PASS + `pytest -q`. **Step 5:** Commit + Push auf `main` (`git pull --rebase` vorher, R-5.5).

### Task 3: Widget live schalten

- [ ] **Step 1:** Workflow-Lauf abwarten bzw. manuell starten; `curl https://hallo-jpg.github.io/coaching-dashboard/widget.json` liefert die echte Woche.
- [ ] **Step 2:** `widget-ios/replies.json` mit der echten Antwort ersetzen, `check.mjs` → „Passed“.
- [ ] **Step 3:** `check.mjs --page` → `index.html`/`preview.json`, als privates Artefakt veröffentlichen.
- [ ] **Step 4:** CLAUDE.md „Live Dashboard“ um Zeile Widget ergänzen, Commit.
