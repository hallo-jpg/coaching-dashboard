# Fitness & Form: Prognose 4 Wochen – Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The forecast in the Fitness & Form chart runs to the Sunday of KW+3. Days that are not yet planned in
detail take their share of the week's total instead of 0, and the rough part is drawn visibly lighter.

**Architecture:**
- New pure helpers in `generate.py` compute the planned load per day and the set of rough days.
- `build_fitness_chart` gets an optional set of rough days and returns separate paths for the rough part.
- `get_fitness_chart` extends the horizon and wires both together. The template draws the rough paths.

**Tech Stack:** Python 3, Jinja2 template, pytest (`python3 -B -m pytest`).

**Spec:** `docs/superpowers/specs/2026-12-10-prognose-4-wochen-design.md`

## Global Constraints
- **Load per day, in priority order:** ICU workout `icu_training_load` → day TSS from `planung/kw[N].md` → share of
  the week's `**Total**`.
- **The share:** (Total − sum of all day values of that week, ICU or kw file), minimum 0, split evenly over the
  open training days of that week.
- **Not a training day:** a rest day ("Ruhetag", `day["rest"]`), an empty row, or a row whose unit consists only of
  🏖️ Urlaub and/or "optional" units.
- **Horizon:** Sunday of KW+3 = `monday + timedelta(days=27)`, where `monday` is the Monday of the current week.
- **The rough part:** from the first rough day on, the projection is drawn lighter and dotted, for CTL, ATL and
  TSB. The tooltip there says "Prognose (grob)", and the legend has the entry "grob (Wochenwert)".
  - *Clarification of the spec:* from the first rough day on, everything is rough, because CTL and ATL carry the
    estimate forward.
- **Lauf-HF in `get_zone_data()["lauf"]`:** Z1 "≤165" · Z2 "166–174" · Z3 "175–189" · Z4 "≥190".
- Do not touch: Wochenplan, Ausblick, Readiness and Polarisation logic. No new data source; periodisierung.md is
  not read.
- CLAUDE.md, card list "Fitness & Form": the description must match the new horizon and the rough part.

## Review Focus
1. **Year boundary:** KW53/2026 → KW1/2027. The week numbers come from `isocalendar()` of each Monday, not from
   `kw + i`. Test: monday 2026-12-21 (KW52) gives the weeks 52, 53, 1, 2.
2. **Missing kw file** (e.g. KW2 does not exist yet): `parse_kw_plan` returns `tss_plan` 0 → the week counts 0 and
   nothing crashes. Covered in the Task 1 test.
3. **Today mid-week:** days before or equal to today never get load. A week's total minus the day values counts
   only values of that week, and the remainder goes only to open days after today. Test in Task 1.
4. **Day values already larger than the total** → remainder 0, never negative.
5. **No rough day at all** (e.g. all weeks have day values): rough paths are empty strings and the chart looks
   exactly as before.

---

### Task 1: Planned load per day with the week-total fallback

**Files:**
- Modify: `generate.py` (new functions near `get_fitness_chart`)
- Test: `tests/test_generate.py`

**Interfaces:**
- Produces:
  - `is_training_day(day: dict) -> bool`, where `day` is the dict shape from `parse_kw_plan(...)["days"]`.
  - `planned_load_by_day(weeks: list[tuple[dict, date]], icu_by_day: dict[str, float], after: date) -> tuple[dict[str, float], set[str]]`
    - `weeks`: pairs of (`parse_kw_plan` result, Monday);
    - returns ({iso_date: load} only for dates > `after`, {iso dates that got a share of the total}).

- [ ] **Step 1: Write failing tests**
  - `test_is_training_day`:
    - False for `{"workout":"Ruhetag","rest":True,...}`, `""`, `"🏖️ Urlaub"`, `"optional: Easy 30–50min"`,
      `"🏖️ Urlaub · 💪 optional: Kraft L (Band)"`;
    - True for `"LIT locker (Rolle) + 💪 Kraft O"`, `"Longrun progressiv + 💪 Kraft L"`, `"Easy"`.
    - Use the `workout` strings as `parse_kw_plan` produces them (leading 🚴/🏃/💪/🧘 stripped, 🏖️ kept).
  - `test_planned_load_week_total_spread`: a week like KW51 has Total 460, all `tss_plan` 0, Do rest, the others
    training. With `after` = the Sunday before → 6 days with 460/6 each (`pytest.approx`), Do absent or 0, all 6
    days in the rough set.
  - `test_planned_load_priority_and_remainder`:
    - Total 300; Mo has kw value 80; Di has ICU 100 (`icu_by_day`), and its kw value 50 is ignored.
    - Mi–So are training days without values.
    - Expect Mo 80 and Di 100 (not rough), and (300−180)/5 = 24 for Mi–So (rough).
  - `test_planned_load_never_negative_and_missing_week`: day values sum above the Total → no rough days and no
    negative loads. A week with `tss_plan` 0 and no day values → nothing.
  - `test_planned_load_only_after_today`:
    - `after` = Wednesday of the first week; Total 280; no day values; Mo–So training days.
    - Expect only Do–So, with 280/7 each. The share is computed over the whole week but only emitted for open
      days after `after`.
    - *Ruling: an evenly spread week keeps its daily rate; past days are history and are not re-counted.*
- [ ] **Step 2:** `python3 -B -m pytest tests/test_generate.py -k "training_day or planned_load" -q` → FAIL (not defined).
- [ ] **Step 3:** Implement both functions in `generate.py`.
  - Training-day check: split the unit at "·" and "+"; the day is a training day if any part is neither empty,
    nor Urlaub, nor contains "optional" (case-insensitive), and the day is not `rest`.
  - Share per open training day = max(0, Total − sum of the week's day values (ICU value if present, else kw
    `tss_plan`)) / number of the week's training days without a day value.
- [ ] **Step 4:** Run the same command → PASS. Then the full suite: `python3 -B -m pytest -q` → all pass.
- [ ] **Step 5:** Commit `generate.py` and `tests/test_generate.py`: "Prognose: Wochenwert verteilt auf offene Trainingstage".

### Task 2: Rough part in the chart, horizon KW+3, template, CLAUDE.md

**Files:**
- Modify: `generate.py` (`build_fitness_chart`, `get_fitness_chart`)
- Modify: `dashboard.template.html` (Fitness & Form card ~lines 987–1020, tooltip JS ~line 1496)
- Modify: `CLAUDE.md` (card list "Fitness & Form")
- Test: `tests/test_generate.py`

**Interfaces:**
- Consumes: `planned_load_by_day`, `is_training_day` (Task 1); `parse_kw_plan`, `get_planned_tss_from_icu`, `get_wellness`.
- Produces:
  - `build_fitness_chart(history, planned_by_day, horizon, rough_days: set[str] | frozenset = frozenset()) -> dict`
    - new keys: `ctl_rough`, `atl_rough`, `tsb_rough` (path strings, "" if there are no rough days);
    - the existing `*_proj` paths now end at the first rough day;
    - each point in `pts` gains `"g": 1|0` (1 from the first rough day on).

- [ ] **Step 1: Write failing tests**
  - `test_build_fitness_chart_rough_split`:
    - history of 14 days; plan with day+1 = 100 (firm) and day+2, day+3 = 50 (rough, in `rough_days`); horizon day+3.
    - Assert that `ctl_proj` and `ctl_rough` are both non-empty.
    - Assert that `ctl_rough` starts at the x of day+1, so the paths join.
    - Assert that `[p["g"] for p in pts if p["p"]] == [0, 1, 1]`.
    - Assert that CTL/ATL end values are unchanged versus the same plan without `rough_days`.
  - Extend `test_build_fitness_chart_without_plan_and_empty`: `fc["ctl_rough"] == ""`.
  - `test_get_fitness_chart_horizon_and_rough`, with monkeypatches:
    - `get_wellness` returns 3 days ending today;
    - `get_planned_tss_from_icu` returns `{"total":0,"by_day":{}}`;
    - `parse_kw_plan` returns, per kw, Total 140, 7 training days, no day values.
    - Call `get_fitness_chart(kw, monday)` with monday = Monday of the current week.
    - Assert that the last point date equals `monday + 27 days`, formatted as "%d.%m.".
    - Assert that `fc["ctl_rough"] != ""`.
  - `test_get_fitness_chart_year_boundary`: same setup with monday = date(2026, 12, 21). Record the kws
    `parse_kw_plan` is called with → `[52, 53, 1, 2]`. The `today` dependency: patch `generate.date` or pass via
    the existing structure; the implementer may add `today: date | None = None` to `get_fitness_chart` for
    testability.
- [ ] **Step 2:** `python3 -B -m pytest tests/test_generate.py -k fitness_chart -q` → new tests FAIL.
- [ ] **Step 3:** Implement.
  - `get_fitness_chart`:
    - horizon = `monday + timedelta(days=27)`;
    - weeks = for i in 0..3: `m = monday + 7*i`, `(parse_kw_plan(m.isocalendar()[1]), m)`;
    - ICU from today+1 to the horizon;
    - `planned, rough = planned_load_by_day(weeks, icu["by_day"], today)`;
    - `build_fitness_chart(history, planned, horizon, rough)`.
  - `build_fitness_chart`: split `proj` at the first day whose iso date is in `rough_days`. The firm path is the
    joined points up to the day before; the rough path starts from the last firm point (or today) through the
    end.
  - Template:
    - draw `ctl_rough`, `atl_rough`, `tsb_rough` in the same colours with lower opacity (≈0.45) and a dotted
      dasharray (e.g. "1,3");
    - legend entry `grob (Wochenwert)` with a dotted swatch;
    - tooltip prefix `p.g ? 'Prognose (grob) · ' : (p.p ? 'Prognose · ' : '')`.
  - CLAUDE.md "Fitness & Form" bullet: replace "gestrichelte Prognose bis Ende nächster Woche aus dem Plan
    (ICU-Workouts, sonst `kw*.md`-Schätzung)" with "gestrichelte Prognose bis Ende KW+3 aus dem Plan (ICU-Workout
    → Tages-TSS aus `kw*.md` → Wochenwert verteilt auf offene Trainingstage; der grobe Teil gepunktet)".
- [ ] **Step 4:** `python3 -B -m pytest -q` → all pass. `python3 consistency_check.py` → exit 0.
- [ ] **Step 5:** Commit: "Prognose bis Ende KW+3, grober Teil gepunktet".

### Task 3: Lauf-HF in the zone tile + visual check

**Files:**
- Modify: `generate.py` (`get_zone_data`, "lauf" `hf_pct` values)
- Test: `tests/test_generate.py`

- [ ] **Step 1:** Test `test_zone_data_lauf_hf_matches_icu`: `[z["hf_pct"] for z in get_zone_data()["lauf"]] == ["≤165", "166–174", "175–189", "≥190"]`.
- [ ] **Step 2:** Run → FAIL. **Step 3:** Change the four strings. **Step 4:** Full suite → PASS.
- [ ] **Step 5: Visual check.**
  - Render the dashboard locally with the real API, as the GitHub Action does, or with the test fixtures if no
    API key is available.
  - Screenshot the Fitness & Form card with Playwright (deviceScaleFactor 1).
  - Confirm three things: the forecast no longer dips over KW51 without plan changes; the dotted part starts at
    the first rough day; the legend and tooltip read "grob".
  - Attach the screenshot path to the report. Do not commit `docs/dashboard.html`; CI regenerates it.
- [ ] **Step 6:** Commit: "Zonen-Kachel: Lauf-HF wie intervals.icu".
