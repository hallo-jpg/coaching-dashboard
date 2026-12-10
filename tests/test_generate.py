import pytest
from datetime import date, timedelta
from generate import calc_ring_offset, calc_readiness, week_date_range, fmt_tsb_color, parse_kw_plan, match_activities, build_day_rows, _calc_polarisation, calc_ramprate, project_pmc, calc_subjective
from unittest.mock import patch


MOCK_WELLNESS = [
    {"id": "2026-04-12", "hrv": 40, "sleepSecs": 25200, "ctl": 42.0, "atl": 38.0, "restingHR": 50},
    {"id": "2026-04-13", "hrv": 43, "sleepSecs": 27000, "ctl": 42.5, "atl": 37.0, "restingHR": 49},
    {"id": "2026-04-14", "hrv": 45, "sleepSecs": 28800, "ctl": 43.0, "atl": 36.0, "restingHR": 48},
]
MOCK_ACTIVITIES = []


@patch("generate.get_wellness", return_value=MOCK_WELLNESS)
@patch("generate.get_activities", return_value=MOCK_ACTIVITIES)
def test_build_context_keys(mock_act, mock_well):
    from generate import build_context
    ctx = build_context(kw=16, monday=date(2026, 4, 13), sunday=date(2026, 4, 19))
    required_keys = [
        "kw", "kw_dates", "phase_name", "readiness_score", "readiness_color",
        "ctl", "atl", "tsb_display", "ctl_offset", "atl_offset",
        "tss_ist", "tss_plan", "days", "sparkline", "outlook",
        "phases", "polar_z12_pct", "polar_z3_pct", "polar_z5_pct", "polar_z67_pct",
        "biometrics_pending",
        "fitness_chart",
        "ramprate", "ramprate_color",
        "countdown_mains", "countdown_secondary",
    ]
    for key in required_keys:
        assert key in ctx, f"Missing key: {key}"


def test_ring_offset_full():
    assert calc_ring_offset(100, 100, 345.4) == pytest.approx(0, abs=1)


def test_ring_offset_half():
    assert calc_ring_offset(50, 100, 345.4) == pytest.approx(172.7, abs=1)


def test_ring_offset_zero():
    assert calc_ring_offset(0, 100, 345.4) == pytest.approx(345.4, abs=1)


def _hist(days=20, hrv=50, rhr=55, sleep_h=8.0):
    return [{"id": f"2026-04-{i+1:02d}", "hrv": hrv + (-6, -3, 0, 3, 6)[i % 5], "restingHR": rhr + (i % 3) - 1,
             "sleepSecs": int(sleep_h * 3600)} for i in range(days)]


def test_readiness_high():
    hist = _hist()
    hist[-1].update(hrv=55, restingHR=53)
    assert calc_readiness(hist) >= 80


def test_readiness_low_trend():
    """Mehrere Tage HRV unten + Puls oben + wenig Schlaf → rot."""
    hist = _hist()
    for w in hist[-5:]:
        w.update(hrv=44, restingHR=59, sleepSecs=6 * 3600)
    assert calc_readiness(hist) < 60


def test_readiness_single_outlier_is_smoothed():
    """Ein einzelner mäßig schwacher Tag kippt nicht sofort auf rot."""
    hist = _hist()
    hist[-1].update(hrv=46, restingHR=57)
    assert calc_readiness(hist) >= 60


def test_readiness_extreme_outlier_flags_red():
    """HRV-Absturz / Ruhepuls-Sprung erzwingt rot, auch wenn der Rest gut ist."""
    hist = _hist()
    hist[-1].update(hrv=24, restingHR=67)
    assert calc_readiness(hist) < 50


def test_readiness_ignores_tsb():
    """TSB ist kein Readiness-Signal: tiefer TSB bei guten Körperwerten bleibt grün."""
    hist = _hist()
    for w in hist:
        w.update(ctl=24.0, atl=40.0)
    assert calc_readiness(hist) >= 80


def test_readiness_uses_subjective():
    hist = _hist()
    hist[-1].update(fatigue=4, soreness=4, stress=4, injury=1)
    assert calc_readiness(hist) < calc_readiness(_hist())


def test_week_date_range():
    monday, sunday = week_date_range(16, 2026)
    assert monday == date(2026, 4, 13)
    assert sunday == date(2026, 4, 19)


def test_tsb_color_positive():
    from generate import STATUS_TEXT
    assert fmt_tsb_color(15) == STATUS_TEXT["good"]


def test_tsb_color_neutral():
    from generate import STATUS_TEXT
    assert fmt_tsb_color(0) == STATUS_TEXT["warn"]


def test_tsb_color_negative():
    from generate import STATUS_TEXT
    assert fmt_tsb_color(-15) == STATUS_TEXT["crit"]


def test_status_text_lesbar_auf_weiss():
    """Textfarben muessen Kontrast haben – Amber als Flaeche ist in Ordnung,
    als Zahl nicht. Deshalb gibt es beide Varianten."""
    from generate import STATUS_TEXT, STATUS_MARK
    assert set(STATUS_TEXT) == set(STATUS_MARK)
    assert STATUS_TEXT["warn"] != STATUS_MARK["warn"]


def test_parse_kw_plan_days():
    plan = parse_kw_plan(16)
    assert len(plan["days"]) == 7


def test_parse_kw_plan_tss():
    plan = parse_kw_plan(16)
    assert plan["tss_plan"] == 493


def test_parse_kw_plan_monday():
    plan = parse_kw_plan(16)
    mo = plan["days"][0]
    assert mo["tag"] == "Mo"
    assert mo["workout"] == "LIT-2h"
    assert mo["tss_plan"] == 74


def test_parse_kw_plan_rest_day():
    plan = parse_kw_plan(16)
    mi = plan["days"][2]
    assert mi["tag"] == "Mi"
    assert mi["rest"] is True


def test_parse_kw_plan_theme():
    plan = parse_kw_plan(16)
    assert "Grundlagen" in plan["theme"]


def test_parse_kw_plan_archiv_fallback(tmp_path, monkeypatch):
    # Simulate: primary planung/kw99.md missing, but planung/archiv/kw99.md exists
    archiv_dir = tmp_path / "planung" / "archiv"
    archiv_dir.mkdir(parents=True)
    (tmp_path / "planung" / "archiv" / "kw99.md").write_text(
        "# KW99 – Archiviert\n\n*Thema: Test*\n\n"
        "## Wochenplan\n\n"
        "| Tag | Workout | TSS ca. | TSS Ist | Status | Notiz |\n"
        "|---|---|---|---|---|---|\n"
        "| Mo | LIT-2h | 74 | – | ⬜ | |\n"
        "| Di | Ruhetag | – | – | ⬜ | |\n"
        "| Mi | Ruhetag | – | – | ⬜ | |\n"
        "| Do | Ruhetag | – | – | ⬜ | |\n"
        "| Fr | Ruhetag | – | – | ⬜ | |\n"
        "| Sa | LIT-2h | 74 | – | ⬜ | |\n"
        "| So | LIT-2h | 74 | – | ⬜ | |\n"
        "| **Total** | | **~222** | | | |\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)
    plan = parse_kw_plan(99)
    assert len(plan["days"]) == 7, "Archiv-Fallback muss 7 Tage liefern"
    assert plan["tss_plan"] > 0, "Archiv-Fallback muss TSS liefern"
    assert plan["theme"] != "KW99", "Archiv-Fallback muss Theme aus Datei lesen"


SAMPLE_ACTIVITIES = [
    {"start_date_local": "2026-04-13T09:00:00", "type": "Ride",
     "icu_training_load": 71, "name": "Morgenfahrt"},
    {"start_date_local": "2026-04-16T18:00:00", "type": "Run",
     "icu_training_load": 48, "name": "Lauf"},
]
SAMPLE_PLAN_DAYS = [
    {"tag": "Mo", "workout": "LIT-2h", "tss_plan": 74, "status": "❌",
     "rest": False, "is_run": False},
    {"tag": "Di", "workout": "SwSp 3×10", "tss_plan": 72, "status": "❌",
     "rest": False, "is_run": False},
    {"tag": "Mi", "workout": "Ruhetag", "tss_plan": 0, "status": "–",
     "rest": True, "is_run": False},
    {"tag": "Do", "workout": "Lauf 2×8min", "tss_plan": 50, "status": "❌",
     "rest": False, "is_run": True},
]


def test_match_activities_monday():
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    assert matched["Mo"]["tss_ist"] == 71
    assert matched["Mo"]["done"] is True


def test_match_activities_run():
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    assert matched["Do"]["tss_ist"] == 48
    assert matched["Do"]["done"] is True


def test_match_activities_no_activity():
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    assert matched["Di"]["done"] is False
    assert matched["Di"]["tss_ist"] == 0


def test_build_day_rows():
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    rows = build_day_rows(SAMPLE_PLAN_DAYS, matched)
    mo = rows[0]
    assert mo["tag"] == "Mo"
    assert mo["tss_ist"] == 71
    assert mo["done"] is True
    assert mo["rest"] is False



def test_build_day_rows_row_class_done_vs_missed():
    """Erledigt -> day-done (gruene Flaeche), ausgefallen bleibt day-missed,
    Ruhetag und offene Tage bekommen keine Zeilen-Klasse."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    with patch("generate._is_past", side_effect=lambda tag: tag in ("Mo", "Di", "Mi")):
        rows = {r["tag"]: r for r in build_day_rows(SAMPLE_PLAN_DAYS, matched)}
    assert rows["Mo"]["row_class"] == "day-done"      # erledigt, vergangen
    assert rows["Di"]["row_class"] == "day-missed"    # nicht erledigt, vergangen
    assert rows["Mi"]["row_class"] == ""              # Ruhetag
    assert rows["Do"]["row_class"] == "day-done"      # heute schon erledigt


def test_build_day_rows_rest_day_with_bonus_not_done_class():
    """Ruhetag mit Bonus-Einheit bleibt ohne day-done (eigene Darstellung)."""
    monday = date(2026, 4, 13)
    acts = [{"start_date_local": "2026-04-15T09:00:00", "type": "Ride",
             "icu_training_load": 30, "name": "Spontan"}]
    matched = match_activities(acts, SAMPLE_PLAN_DAYS, monday)
    with patch("generate._is_past", return_value=True):
        rows = {r["tag"]: r for r in build_day_rows(SAMPLE_PLAN_DAYS, matched)}
    assert rows["Mi"]["row_class"] == ""


MOCK_WELLNESS_NO_HRV = [
    {"id": "2026-04-12", "hrv": None, "sleepSecs": None, "ctl": 42.0, "atl": 38.0, "restingHR": None},
    {"id": "2026-04-13", "hrv": None, "sleepSecs": None, "ctl": 42.5, "atl": 37.0, "restingHR": None},
    {"id": "2026-04-14", "hrv": None, "sleepSecs": None, "ctl": 43.0, "atl": 36.0, "restingHR": None},
]


@patch("generate.get_wellness", return_value=MOCK_WELLNESS_NO_HRV)
@patch("generate.get_activities", return_value=MOCK_ACTIVITIES)
@patch("generate.get_power_bests", return_value=[])
def test_build_context_biometrics_pending(mock_pb, mock_act, mock_well):
    from generate import build_context
    ctx = build_context(kw=16, monday=date(2026, 4, 13), sunday=date(2026, 4, 19))
    assert ctx["biometrics_pending"] is True


MOCK_WELLNESS_WITH_SUBJEKTIV = [
    {"id": "2026-04-12", "hrv": 40, "sleepSecs": 25200, "sleepQuality": 2, "ctl": 42.0, "atl": 38.0, "restingHR": 50,
     "fatigue": 1, "soreness": 1, "stress": 2, "injury": 1},
    {"id": "2026-04-13", "hrv": 43, "sleepSecs": 27000, "sleepQuality": 2, "ctl": 42.5, "atl": 37.0, "restingHR": 49,
     "fatigue": 1, "soreness": 1, "stress": 2, "injury": 1},
    {"id": "2026-04-14", "hrv": 45, "sleepSecs": 28800, "sleepQuality": 2, "ctl": 43.0, "atl": 36.0, "restingHR": 48,
     "fatigue": 1, "soreness": 1, "stress": 2, "injury": 1},
]


@patch("generate.get_wellness", return_value=MOCK_WELLNESS_WITH_SUBJEKTIV * 10)
@patch("generate.get_activities", return_value=[])
def test_build_context_subjektiv_keys(mock_act, mock_well):
    from generate import build_context
    ctx = build_context(kw=16, monday=date(2026, 4, 13), sunday=date(2026, 4, 19))
    assert "score_obj" in ctx
    assert "score_sub" in ctx
    assert "subjektiv_bars" in ctx
    assert "has_subjektiv" in ctx
    assert "verletzung_flag" in ctx
    assert ctx["has_subjektiv"] is True
    assert ctx["score_sub"] is not None


@patch("generate.get_wellness", return_value=[
    {"id": "2026-04-12", "hrv": 40, "sleepSecs": 25200, "sleepQuality": 2, "ctl": 42.0, "atl": 38.0, "restingHR": 50},
    {"id": "2026-04-13", "hrv": 43, "sleepSecs": 27000, "sleepQuality": 2, "ctl": 42.5, "atl": 37.0, "restingHR": 49},
    {"id": "2026-04-14", "hrv": 45, "sleepSecs": 28800, "sleepQuality": 2, "ctl": 43.0, "atl": 36.0, "restingHR": 48},
] * 10)
@patch("generate.get_activities", return_value=[])
def test_build_context_no_subjektiv_fallback(mock_act, mock_well):
    from generate import build_context
    ctx = build_context(kw=16, monday=date(2026, 4, 13), sunday=date(2026, 4, 19))
    assert ctx["has_subjektiv"] is False
    assert ctx["score_sub"] is None
    assert ctx["subjektiv_bars"] is None
    assert ctx["readiness_score"] == ctx["score_obj"]


# ---------------------------------------------------------------------------
# _calc_polarisation – Sentiero/intervals.icu zone mapping
# Sentiero Z0-Z6 = intervals.icu Z1-Z7 (offset +1)
# LIT = icu Z1+Z2+Z3, Grauzone = icu Z4, HIT = icu Z5+Z6+Z7
# ---------------------------------------------------------------------------

def _make_activities_with_zones(zone_secs: dict) -> list:
    """Return a mock activity list that _calc_polarisation can process via _api_get patch."""
    return [{"id": "act1", "type": "Ride"}]


def _zone_times(zone_secs: dict) -> list:
    """Build icu_zone_times structure from {zone_num: secs} dict."""
    return [{"id": f"Z{z}", "secs": s} for z, s in zone_secs.items()]


@patch("generate._api_get")
def test_calc_polarisation_lit_includes_z3(mock_api):
    # 600s in Z1, 600s in Z2, 600s in Z3 (all LIT), 0 Grauzone, 0 HIT
    mock_api.return_value = {"icu_zone_times": _zone_times({1: 600, 2: 600, 3: 600})}
    acts = [{"id": "act1", "type": "Ride"}]
    result = _calc_polarisation(acts)
    assert result["z12"] == 100, f"LIT should be 100%, got {result['z12']}"
    assert result["z3"] == 0,   "Grauzone should be 0%"
    assert result["z5"] == 0,   "MIT should be 0%"
    assert result["z67"] == 0,  "HIT should be 0%"
    assert result["ok"] is True


@patch("generate._api_get")
def test_calc_polarisation_grauzone_is_z4_not_z3(mock_api):
    # 600s LIT (Z1), 0 Z2, 0 Z3, 400s Z4 (Grauzone), 0 HIT
    mock_api.return_value = {"icu_zone_times": _zone_times({1: 600, 4: 400})}
    acts = [{"id": "act1", "type": "Ride"}]
    result = _calc_polarisation(acts)
    total = 1000
    assert result["z12"] == round(600 / total * 100), "LIT wrong"
    assert result["z3"]  == round(400 / total * 100), "Grauzone should be Z4 time"
    assert result["z5"] == 0,  "MIT should be 0"
    assert result["z67"] == 0, "HIT should be 0"


@patch("generate._api_get")
def test_calc_polarisation_mit_is_z5_hit_is_z6_z7(mock_api):
    # 300s Z5 = MIT (Schwelle); 300s each Z6, Z7 = HIT; 300s Z1 = LIT
    mock_api.return_value = {"icu_zone_times": _zone_times({1: 300, 5: 300, 6: 300, 7: 300})}
    acts = [{"id": "act1", "type": "Ride"}]
    result = _calc_polarisation(acts)
    total = 1200
    assert result["z12"] == round(300 / total * 100), "LIT wrong"
    assert result["z3"]  == 0,                        "Grauzone should be 0"
    assert result["z5"]  == round(300 / total * 100), "MIT should be Z5"
    assert result["z67"] == round(600 / total * 100), "HIT should be Z6+Z7"


@patch("generate._api_get")
def test_calc_polarisation_ok_flag_triggers_on_z4(mock_api):
    # Z4 = 20% → should fail ok check (>15%)
    mock_api.return_value = {"icu_zone_times": _zone_times({1: 800, 4: 200})}
    acts = [{"id": "act1", "type": "Ride"}]
    result = _calc_polarisation(acts)
    assert result["ok"] is False, "ok should be False when Z4 (Grauzone) > 15%"


# ── Bonus-Aktivitäten ────────────────────────────────────────────────────────

SAMPLE_ACTIVITIES_WITH_BONUS = [
    # Wandern früh (Hike = nicht im SPORT_TYPE_MAP → immer Bonus)
    {"start_date_local": "2026-04-13T07:00:00", "type": "Hike",
     "icu_training_load": 32, "name": "Morgenwanderung"},
    # Rad am Nachmittag → primär (passt zu Plan-Typ ride)
    {"start_date_local": "2026-04-13T15:00:00", "type": "Ride",
     "icu_training_load": 88, "name": "HIT 4×8min"},
    # Wandern an Ruhetag (Mi)
    {"start_date_local": "2026-04-15T10:00:00", "type": "Hike",
     "icu_training_load": 25, "name": "Wandern Ruhetag"},
]


def test_match_activities_bonus_ride_day():
    """Hike früh + Ride nachmittags → Ride ist primär, Hike ist Bonus."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES_WITH_BONUS, SAMPLE_PLAN_DAYS, monday)
    mo = matched["Mo"]
    assert mo["primary"] is not None
    assert mo["primary"]["name"] == "HIT 4×8min"
    assert mo["primary"]["tss"] == 88
    assert len(mo["bonus"]) == 1
    assert mo["bonus"][0]["name"] == "Morgenwanderung"
    assert mo["bonus"][0]["tss"] == 32
    assert mo["tss_ist"] == 120
    assert mo["done"] is True


def test_match_activities_bonus_rest_day():
    """Aktivität an Ruhetag → alles Bonus, done bleibt False."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES_WITH_BONUS, SAMPLE_PLAN_DAYS, monday)
    mi = matched["Mi"]
    assert mi["primary"] is None
    assert len(mi["bonus"]) == 1
    assert mi["bonus"][0]["name"] == "Wandern Ruhetag"
    assert mi["tss_ist"] == 25
    assert mi["done"] is False


def test_match_activities_primary_structure():
    """Rückgabe enthält primary/bonus/tss_ist/done für alle Tage."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    for tag in ["Mo", "Di", "Mi", "Do"]:
        assert "primary" in matched[tag]
        assert "bonus" in matched[tag]
        assert "tss_ist" in matched[tag]
        assert "done" in matched[tag]


def test_match_activities_existing_compatibility():
    """Bestehende Tests-Felder (tss_ist, done) bleiben korrekt."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    assert matched["Mo"]["tss_ist"] == 71
    assert matched["Mo"]["done"] is True
    assert matched["Do"]["tss_ist"] == 48
    assert matched["Do"]["done"] is True
    assert matched["Di"]["done"] is False
    assert matched["Di"]["tss_ist"] == 0


def test_build_day_rows_bonus_fields_present():
    """build_day_rows liefert bonus_activities, tss_primary, tss_bonus."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES, SAMPLE_PLAN_DAYS, monday)
    rows = build_day_rows(SAMPLE_PLAN_DAYS, matched)
    mo = rows[0]
    assert "bonus_activities" in mo
    assert "tss_primary" in mo
    assert "tss_bonus" in mo
    assert mo["bonus_activities"] == []
    assert mo["tss_primary"] == 71
    assert mo["tss_bonus"] == 0


def test_build_day_rows_bonus_ride_day():
    """Bei Bonus-Aktivität korrekte Felder im Row-Dict."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES_WITH_BONUS, SAMPLE_PLAN_DAYS, monday)
    rows = build_day_rows(SAMPLE_PLAN_DAYS, matched)
    mo = rows[0]  # Mo: Ride primär (88 TSS) + Hike Bonus (32 TSS)
    assert mo["tss_ist"] == 120
    assert mo["tss_primary"] == 88
    assert mo["tss_bonus"] == 32
    assert len(mo["bonus_activities"]) == 1
    assert mo["bonus_activities"][0]["name"] == "Morgenwanderung"
    assert mo["done"] is True


def test_build_day_rows_bonus_rest_day():
    """An Ruhetag mit Aktivität: done=False, bonus_activities gefüllt."""
    monday = date(2026, 4, 13)
    matched = match_activities(SAMPLE_ACTIVITIES_WITH_BONUS, SAMPLE_PLAN_DAYS, monday)
    rows = build_day_rows(SAMPLE_PLAN_DAYS, matched)
    mi = rows[2]  # Mi ist Ruhetag
    assert mi["rest"] is True
    assert mi["done"] is False
    assert len(mi["bonus_activities"]) == 1
    assert mi["tss_bonus"] == 25
    assert mi["tss_primary"] == 0


# ── Fitness & Form (CTL/ATL/TSB + Prognose) ─────────────────────────────────

def test_tsb_zone_boundaries():
    from generate import tsb_zone
    assert tsb_zone(26) == "Übergang"
    assert tsb_zone(5) == "Frisch"
    assert tsb_zone(0) == "Grauzone"
    assert tsb_zone(-10) == "Grauzone"
    assert tsb_zone(-10.5) == "Optimal"
    assert tsb_zone(-14.8) == "Optimal"
    assert tsb_zone(-31) == "Hohes Risiko"


def test_build_fitness_chart_projection_matches_icu_formula():
    from generate import build_fitness_chart
    start = date(2026, 10, 1)
    hist = [(start + timedelta(days=i), 30.0, 41.0) for i in range(14)]
    today = hist[-1][0]
    plan = {(today + timedelta(days=1)).isoformat(): 100}
    fc = build_fitness_chart(hist, plan, today + timedelta(days=2))
    assert fc["available"]
    exp_ctl = 30 + (100 - 30) / 42
    exp_atl = 41 + (100 - 41) / 7
    exp_ctl, exp_atl = exp_ctl - exp_ctl / 42, exp_atl - exp_atl / 7   # Ruhetag danach
    assert fc["ctl_end"] == round(exp_ctl)
    assert fc["tsb_end"] == round(exp_ctl - exp_atl)
    assert fc["tsb_now"] == -11 and fc["zone_now"] == "Optimal"
    proj = [p for p in fc["pts"] if p["p"]]
    assert len(proj) == 2 and fc["pts"][-1]["x"] == 100.0
    assert fc["ctl_proj"].startswith("M") and fc["today_pct"] < 100


def test_build_fitness_chart_without_plan_and_empty():
    from generate import build_fitness_chart
    assert build_fitness_chart([], {}, date(2026, 10, 20)) == {"available": False}
    hist = [(date(2026, 10, 1), 20.0, 20.0), (date(2026, 10, 2), 21.0, 25.0)]
    fc = build_fitness_chart(hist, {}, date(2026, 10, 2))
    assert fc["ctl_proj"] == "" and fc["today_pct"] == 100.0
    assert len(fc["bands"]) == 5 and abs(sum(b["h"] for b in fc["bands"]) - fc["tsb_h"]) < 0.05
    assert fc["ctl_rough"] == "" and fc["atl_rough"] == "" and fc["tsb_rough"] == ""


def test_build_fitness_chart_rough_split():
    from generate import build_fitness_chart
    start = date(2026, 10, 1)
    hist = [(start + timedelta(days=i), 30.0, 41.0) for i in range(14)]
    today = hist[-1][0]
    iso = lambda n: (today + timedelta(days=n)).isoformat()
    plan = {iso(1): 100, iso(2): 50, iso(3): 50}
    horizon = today + timedelta(days=3)
    fc = build_fitness_chart(hist, plan, horizon, {iso(2), iso(3)})
    base = build_fitness_chart(hist, plan, horizon)
    assert fc["ctl_proj"] and fc["ctl_rough"]
    first_rough = fc["ctl_rough"].split(" L")[0]
    last_firm = fc["ctl_proj"].split(" L")[-1]
    assert first_rough[1:] == last_firm                      # Pfade schliessen aneinander an
    pts = [p for p in fc["pts"] if p["p"]]
    assert [p["g"] for p in pts] == [0, 1, 1]
    assert [p["g"] for p in fc["pts"] if not p["p"]] == [0] * 14
    assert (fc["ctl_end"], fc["tsb_end"]) == (base["ctl_end"], base["tsb_end"])
    assert fc["pts"][-1]["c"] == base["pts"][-1]["c"] and fc["pts"][-1]["a"] == base["pts"][-1]["a"]
    assert base["ctl_rough"] == ""
    # erster Projektionstag grob: grober Pfad startet heute, kein fester Pfad
    fc2 = build_fitness_chart(hist, plan, horizon, {iso(1), iso(2), iso(3)})
    assert fc2["ctl_proj"] == "" and fc2["ctl_rough"].startswith("M")


def _patch_chart(monkeypatch, kws):
    import generate
    today = date(2026, 12, 10)
    monkeypatch.setattr(generate, "get_wellness", lambda a, b: [
        {"id": (today - timedelta(days=i)).isoformat(), "ctl": 40.0, "atl": 50.0} for i in (2, 1, 0)])
    monkeypatch.setattr(generate, "get_planned_tss_from_icu", lambda a, b: {"total": 0, "by_day": {}})

    def fake_plan(kw):
        kws.append(kw)
        return {"theme": "", "sub": "", "tss_plan": 140,
                "days": [_pday(t, "Easy") for t in _TAGE]}
    monkeypatch.setattr(generate, "parse_kw_plan", fake_plan)
    return today


def test_get_fitness_chart_horizon_and_rough(monkeypatch):
    from generate import get_fitness_chart
    kws = []
    today = _patch_chart(monkeypatch, kws)
    monday = date(2026, 12, 7)
    fc = get_fitness_chart(50, monday, today=today)
    d = monday + timedelta(days=27)
    assert fc["pts"][-1]["d"] == f"{d.day:02d}.{d.month:02d}."
    assert fc["ctl_rough"] != ""
    assert kws == [50, 51, 52, 53]


def test_get_fitness_chart_year_boundary(monkeypatch):
    from generate import get_fitness_chart
    kws = []
    today = _patch_chart(monkeypatch, kws)
    get_fitness_chart(52, date(2026, 12, 21), today=today)
    assert kws == [52, 53, 1, 2]

# ── M2: calc_ramprate ────────────────────────────────────────────────────────

def test_calc_ramprate_normal():
    w = [{"id": f"2026-04-{i:02d}", "atl": 38.0} for i in range(1, 18)]
    w.append({"id": "2026-04-25", "atl": 45.0})
    result = calc_ramprate(w)
    assert result == pytest.approx(7.0, abs=0.5)


def test_calc_ramprate_insufficient_data():
    assert calc_ramprate([{"id": "2026-04-25", "atl": 45.0}]) == 0.0


# ── D1: project_pmc ──────────────────────────────────────────────────────────

def test_project_pmc_keys():
    race_date = date.today() + timedelta(days=42)
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    planned = [(monday + timedelta(weeks=i), 400.0) for i in range(6)]
    result = project_pmc(ctl_today=65.0, atl_today=70.0,
                         planned_weekly_tss=planned, race_date=race_date)
    assert "ctl_race" in result
    assert "tsb_race" in result
    assert "tsb_status" in result
    assert isinstance(result["ctl_race"], float)


def test_project_pmc_taper_raises_tsb():
    # No training after today → ATL falls faster than CTL → TSB rises
    race_date = date.today() + timedelta(days=14)
    result = project_pmc(ctl_today=65.0, atl_today=75.0,
                         planned_weekly_tss=[], race_date=race_date)
    assert result["tsb_race"] > 0


from generate import _phase_for_kw, calc_compliance


def test_phase_for_kw_historie():
    """Abgeschlossene Saisons kommen aus SEASON_PHASES_ARCHIV."""
    assert _phase_for_kw(32, 2026)[0] == "Lauf"     # KW31–33 Lauf-Block
    assert _phase_for_kw(18, 2026)[0] == "Rad"      # KW14–26 Radsaison
    assert _phase_for_kw(38, 2026)[0] == "Race"     # KW38 Seelauf


def test_phase_for_kw_aus_dem_plan():
    """Die laufende Saison kommt aus periodisierung.md, nicht aus dem Code."""
    assert _phase_for_kw(40, 2026)[0] == "Nullpunkt"
    assert _phase_for_kw(45, 2026)[0] == "Schwelle"


def test_phase_for_kw_unbekannt():
    label, _ = _phase_for_kw(25, 2027)  # nach Saisonende, kein Plan
    assert label == "–"


def test_phase_farben_folgen_der_art():
    """Entlastung neutral, Test dunkel, Belastung auf der Marke."""
    from generate import _phase_style
    assert _phase_style("Entlastung", "−45%")[1] == "#8b837e"
    assert _phase_style("Nullpunkt", "🔬 FTP-Test")[1] == "#992f07"
    assert _phase_style("Block 1 · Schwelle", "Rad SwSp")[1] == "#d1450f"


def test_phase_kurzname_ohne_nummer():
    """"Block 1 · Schwelle" → "Schwelle": die Nummer traegt keine Information."""
    from generate import _phase_style
    assert _phase_style("Block 1 · Schwelle", "")[0] == "Schwelle"
    assert _phase_style("Rampe", "")[0] == "Rampe"


def test_calc_compliance_full():
    weeks = [
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 500},
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 480},
    ]
    assert calc_compliance(weeks) == 100


def test_calc_compliance_partial():
    weeks = [
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 500},
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 200},
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 500},
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 200},
    ]
    assert calc_compliance(weeks) == 50


def test_calc_compliance_ignores_no_plan():
    weeks = [
        {"is_current": False, "is_future": False, "tss_plan": 0,   "tss_ist": 0},
        {"is_current": False, "is_future": False, "tss_plan": 30,  "tss_ist": 20},
        {"is_current": False, "is_future": False, "tss_plan": 500, "tss_ist": 500},
    ]
    # Nur die Woche mit tss_plan > 50 zählt → 1/1 = 100%
    assert calc_compliance(weeks) == 100


def test_calc_compliance_empty():
    assert calc_compliance([]) == 0
    weeks = [{"is_current": True, "is_future": False, "tss_plan": 500, "tss_ist": 300}]
    assert calc_compliance(weeks) == 0  # laufende Woche ignoriert


from generate import get_tss_overview_history


def test_tss_weeks_has_plan_fields():
    """Jede Woche im Rückgabewert hat tss_plan, plan_bar_height_pct, phase_short, phase_color."""
    with patch("generate.get_activities", return_value=[]):
        weeks, summary = get_tss_overview_history(current_kw=18, num_weeks=3)
    for w in weeks:
        assert "tss_plan" in w, f"tss_plan fehlt in {w}"
        assert "plan_bar_height_pct" in w, f"plan_bar_height_pct fehlt in {w}"
        assert "phase_short" in w, f"phase_short fehlt in {w}"
        assert "phase_color" in w, f"phase_color fehlt in {w}"
    assert "compliance_pct" in summary
    assert "next_kw_plan" in summary


# ── calc_subjective ──────────────────────────────────────────────────────────

def test_calc_subjective_typical():
    """fatigue=1, soreness=1, stress=2, injury=1 → score=94"""
    result = calc_subjective([{"fatigue": 1, "soreness": 1, "stress": 2, "injury": 1}])
    assert result is not None
    assert result["score"] == 94
    assert result["verletzung_flag"] is None
    assert result["komponenten"]["ermuedung"]["punkte"] == 35
    assert result["komponenten"]["stress"]["punkte"] == 19


def test_calc_subjective_no_data():
    """Keine subjektiven Felder → None"""
    result = calc_subjective([{"hrv": 50, "ctl": 40.0}])
    assert result is None


def test_calc_subjective_verletzt():
    """injury=4 → score=0, verletzung_flag gesetzt"""
    result = calc_subjective([{"fatigue": 1, "soreness": 1, "stress": 1, "injury": 4}])
    assert result["score"] == 0
    assert result["verletzung_flag"] == "🚨 Verletzt"


def test_calc_subjective_partial():
    """Nur fatigue vorhanden → score aus 35/35 Punkten"""
    result = calc_subjective([{"fatigue": 1}])
    assert result is not None
    assert result["score"] == 100
    assert result["komponenten"]["muskelkater"] is None


# ── Template Tests: day.done Ist/Soll Display ────────────────────────────────

from jinja2 import Environment as _JinjaEnv

_DONE_TPL = """\
<div style="text-align:right;">
  <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1px">
    <div style="display:flex;align-items:center;gap:3px">
      <span style="font-size:0.58rem;color:var(--muted)">Ist</span>
      <span style="font-size:0.72rem;font-weight:700;color:var(--green)">{{ day.tss_ist }}</span>
    </div>
    {% if day.tss_plan > 0 %}
    <div style="display:flex;align-items:center;gap:3px">
      <span style="font-size:0.58rem;color:var(--muted)">Soll</span>
      <span style="font-size:0.6rem;color:var(--muted)">{{ day.tss_plan }}</span>
    </div>
    {% endif %}
  </div>
</div>"""


def test_done_day_shows_ist_and_soll():
    tpl = _JinjaEnv().from_string(_DONE_TPL)
    out = tpl.render(day={"tss_ist": 92, "tss_plan": 85})
    assert "Ist" in out
    assert "92" in out
    assert "Soll" in out
    assert "85" in out


def test_done_day_no_plan_hides_soll():
    tpl = _JinjaEnv().from_string(_DONE_TPL)
    out = tpl.render(day={"tss_ist": 50, "tss_plan": 0})
    assert "Ist" in out
    assert "50" in out
    assert "Soll" not in out


# ── Template Tests: day.missed Soll-TSS Display ────────────────────────────────

_MISSED_TPL = """\
<div style="text-align:right;">
  <span class="badge-missed">Ausgefallen</span>
  {% if day.tss_plan > 0 %}
  <div style="font-size:0.6rem;color:var(--muted);margin-top:2px">Soll {{ day.tss_plan }} TSS</div>
  {% endif %}
</div>"""


def test_missed_day_shows_soll():
    tpl = _JinjaEnv().from_string(_MISSED_TPL)
    out = tpl.render(day={"tss_plan": 95})
    assert "Ausgefallen" in out
    assert "Soll" in out
    assert "95" in out


def test_missed_day_no_plan_hides_soll():
    tpl = _JinjaEnv().from_string(_MISSED_TPL)
    out = tpl.render(day={"tss_plan": 0})
    assert "Ausgefallen" in out
    assert "Soll" not in out


# ── Template Tests: RPE Mini-Bar ──────────────────────────────────────────────

_RPE_TPL = """\
{% if day.rpe %}
{% set rpe_color = "#60b8f5" if day.rpe <= 3 else ("#f5c842" if day.rpe <= 7 else "#f56060") %}
<div style="display:flex;align-items:center;gap:3px;margin-top:1px">
  <span style="font-size:0.58rem;color:var(--muted)">RPE</span>
  <span style="font-size:0.6rem;font-weight:600;color:{{ rpe_color }}">{{ day.rpe }}</span>
  <div style="width:32px;height:4px;background:rgba(255,255,255,0.1);border-radius:2px;overflow:hidden">
    <div style="width:{{ (day.rpe * 10)|int }}%;height:100%;border-radius:2px;background:{{ rpe_color }}"></div>
  </div>
</div>
{% endif %}"""


def test_rpe_shows_value_and_bar():
    tpl = _JinjaEnv().from_string(_RPE_TPL)
    out = tpl.render(day={"rpe": 7})
    assert "RPE" in out
    assert "7" in out
    assert "70%" in out
    assert "#f5c842" in out  # yellow for 4-7


def test_rpe_color_easy():
    tpl = _JinjaEnv().from_string(_RPE_TPL)
    out = tpl.render(day={"rpe": 2})
    assert "#60b8f5" in out  # blue for 1-3


def test_rpe_color_hard():
    tpl = _JinjaEnv().from_string(_RPE_TPL)
    out = tpl.render(day={"rpe": 9})
    assert "#f56060" in out  # red for 8-10
    assert "90%" in out


def test_rpe_hidden_when_none():
    tpl = _JinjaEnv().from_string(_RPE_TPL)
    out = tpl.render(day={"rpe": None})
    assert "RPE" not in out


# ── Saisonphasen aus planung/periodisierung.md ────────────────────────────────

def test_periodisierung_wird_geparst():
    from generate import parse_periodisierung
    phases = parse_periodisierung()
    assert phases, "Phasentabelle aus periodisierung.md nicht lesbar"
    assert all(p["start"] <= p["end"] for p in phases)


def test_periodisierung_lueckenlos():
    """Jede Phase schliesst direkt an die vorige an – sonst faellt eine Woche
    aus der Saisonleiste."""
    from generate import parse_periodisierung
    phases = parse_periodisierung()
    for a, b in zip(phases, phases[1:]):
        assert (b["start"] - a["end"]).days == 1, f"{a['kw']} -> {b['kw']}"


def test_periodisierung_ueber_jahreswechsel():
    """KW52-53 liegt 2026, KW01/27 im Folgejahr – die Reihenfolge muss halten."""
    from generate import parse_periodisierung
    phases = parse_periodisierung()
    assert phases == sorted(phases, key=lambda p: p["start"])
    jahreswechsel = [p for p in phases if p["start"].year != p["end"].year]
    assert jahreswechsel, "erwartet eine Phase ueber den Jahreswechsel"


def test_hinweis_nur_wenn_plan_auslaeuft():
    from datetime import timedelta
    from generate import parse_periodisierung, plan_horizon_note
    phases = parse_periodisierung()
    ende = phases[-1]["end"]
    assert plan_horizon_note(phases[0]["start"]) == ""
    assert "steht aus" in plan_horizon_note(ende - timedelta(days=7))
    assert "ausgelaufen" in plan_horizon_note(ende + timedelta(days=7))


def test_phase_fuer_datum():
    from datetime import date
    from generate import phase_for_date
    assert phase_for_date(date(2026, 9, 30))["short"] == "Nullpunkt"
    assert phase_for_date(date(2027, 1, 6))["short"] == "Wiedereinstieg"
    assert phase_for_date(date(2027, 6, 1)) is None


# ── Lauf-Aufbau, HF-160, Kern ────────────────────────────────────────────────

def test_run_km_limit_small_base_adds_3km():
    from generate import _run_km_limit
    assert _run_km_limit(8.0) == 11.0


def test_run_km_limit_uses_higher_of_prev_and_avg4():
    from generate import _run_km_limit
    # Ausfallwoche (0 km) darf die Grenze nicht auf 3 km druecken
    assert _run_km_limit(0.0, 20.0) == 22.0
    assert _run_km_limit(25.0, 20.0) == 27.5


def test_hf160_pace_median_in_band_after_10min():
    from generate import _hf160_pace
    n = 1200
    streams = [
        {"type": "time", "data": list(range(n))},
        {"type": "heartrate", "data": [150] * 600 + [160] * 600},
        {"type": "velocity_smooth", "data": [3.0] * 600 + [2.222] * 600},
    ]
    assert _hf160_pace(streams) == 450  # 2.222 m/s = 7:30/km


def test_hf160_pace_needs_3min_in_band():
    from generate import _hf160_pace
    streams = [
        {"type": "time", "data": list(range(900))},
        {"type": "heartrate", "data": [170] * 800 + [160] * 100},
        {"type": "velocity_smooth", "data": [2.5] * 900},
    ]
    assert _hf160_pace(streams) is None


def test_parse_kw_plan_detects_kern(tmp_path, monkeypatch):
    from generate import parse_kw_plan
    (tmp_path / "planung").mkdir()
    (tmp_path / "planung" / "kw50.md").write_text(
        "# KW50 – Test\n\n## Wochenplan\n\n"
        "| Tag | Workout | TSS ca. | TSS Ist | Status | Notiz |\n|---|---|---|---|---|---|\n"
        "| Mo | 🏃 Easy 40min | 30 | – | ⬜ | 🎯 Kern · morgens |\n"
        "| Di | 🚴 LIT-1h | 35 | – | ⬜ | |\n"
        "| **Total** | | **~65** | | | |\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    days = {d["tag"]: d for d in parse_kw_plan(50)["days"]}
    assert days["Mo"]["kern"] is True
    assert days["Di"]["kern"] is False


def test_planned_week_prefers_icu_load():
    """Soll-TSS kommt aus icu_training_load des geplanten Workouts, nicht aus der kw*.md-Schätzung."""
    from generate import planned_week
    events = [
        {"start_date_local": "2026-10-03T00:00:00", "icu_training_load": 33, "load_target": None},
        {"start_date_local": "2026-10-01T00:00:00", "icu_training_load": None, "load_target": 70},
    ]
    with patch("generate._api_get", return_value=events), \
         patch("generate.parse_kw_plan", return_value={
             "theme": "", "sub": "", "tss_plan": 120,
             "days": [{"tag": t, "tss_plan": v} for t, v in
                      zip(["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"], [45, 0, 0, 75, 0, 37, 0])]}):
        plan = planned_week(40, date(2026, 9, 28))
    by_tag = {d["tag"]: d["tss_plan"] for d in plan["days"]}
    assert by_tag["Sa"] == 33   # ICU-Load ersetzt Schätzung 37
    assert by_tag["Do"] == 70   # load_target als Fallback
    assert by_tag["Mo"] == 45   # kein ICU-Workout → Schätzung bleibt
    assert plan["tss_plan"] == 148


def test_planned_week_without_icu_keeps_md_total():
    from generate import planned_week
    with patch("generate._api_get", return_value=[]):
        plan = planned_week(40, date(2026, 9, 28))
    assert plan["tss_plan"] == parse_kw_plan(40)["tss_plan"]


def _plan_days(statuses: dict) -> list:
    return [{"tag": t, "status": statuses.get(t, "⬜")}
            for t in ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]]


def test_sick_notice_not_inferred_from_missed_day():
    """Ein verpasster Tag ist kein Kranksein – ohne 🤒 im Plan kein Hinweis."""
    from generate import sick_notice_for
    assert sick_notice_for(_plan_days({"Di": "↪"}), 43) == ""
    assert sick_notice_for(_plan_days({"Di": "❌"}), 43) == ""


def test_sick_notice_from_explicit_marker():
    from generate import sick_notice_for
    notice = sick_notice_for(_plan_days({"Mi": "🤒", "Do": "🤒"}), 43)
    assert "Krank" in notice
    assert "kw43.md" in notice


def test_countdown_shows_next_two_events_side_by_side():
    """Stefan, 3.11.2026: die beiden nächsten Events teilen sich den Header 50/50."""
    from generate import _build_countdown
    cd = _build_countdown(date(2026, 11, 3))
    assert [e["id"] for e in cd["mains"]] == ["wfl2027", "etape2027"]
    assert cd["mains"][1]["days_until"] == 250
    assert cd["secondary"] == []


def test_countdown_third_event_goes_to_secondary(monkeypatch):
    import generate
    extra = {"id": "x", "name": "X", "flag": "", "date": date(2027, 8, 30),
             "detail": "", "kw": 35, "color": None}
    monkeypatch.setattr(generate, "RACE_EVENTS", generate.RACE_EVENTS + [extra])
    cd = generate._build_countdown(date(2026, 11, 3))
    assert len(cd["mains"]) == 2
    assert [e["id"] for e in cd["secondary"]] == ["x"]


def test_countdown_renders_two_equal_main_cards():
    from generate import _build_countdown
    from jinja2 import Environment, FileSystemLoader
    cd = _build_countdown(date(2026, 11, 3))
    env = Environment(loader=FileSystemLoader("."))
    src = env.loader.get_source(env, "dashboard.template.html")[0]
    block = src[src.index("<!-- COUNTDOWN -->"):src.index("<!-- PHASE BAR -->")]
    html = env.from_string(block).render(countdown_mains=cd["mains"], countdown_secondary=cd["secondary"])
    assert html.count('class="countdown-card-main"') == 2
    assert 'id="cd-wfl2027-days"' in html and 'id="cd-etape2027-days"' in html
    assert "countdown-card-secondary" not in html


def test_profile_path_scales_route_into_box():
    from generate import _profile_path
    d = _profile_path([(0, 500), (50, 1500), (100, 1000)], w=200, h=50)
    assert d.startswith("M0,50 L0,")
    assert d.endswith("L200,50 Z")
    # höchster Punkt ganz oben, tiefster bei 80 % der Höhe (Fläche bleibt sichtbar)
    assert d == "M0,50 L0,40 L100,0 L200,20 L200,50 Z"


def test_countdown_main_carries_etape_profile_path():
    from generate import _build_countdown
    etape = _build_countdown(date(2026, 11, 3))["mains"][1]
    assert etape["profile_path"].startswith("M0,")


def test_countdown_main_profile_line_is_open_ridge():
    from generate import _build_countdown
    line = _build_countdown(date(2026, 11, 3))["mains"][1]["profile_line"]
    assert line.startswith("M0,")
    assert "Z" not in line


# ── Kombi-Tage: Ausdauer schlägt Kraft ───────────────────────────────────────
# Stefan, 27.10.2026: An Tagen wie "🚴 LIT-1h locker + 💪 Kraft A" ist die
# Ausdauer-Einheit die Haupteinheit. Vorher machte das 💪 den ganzen Tag zum
# Kraft-Tag -> die Rolle landete als oranges "+" im Bonus und die 4-TSS-Kraft
# galt als Plan-Erfüllung. Kraft gewinnt nur an reinen Kraft-Tagen.

def _write_plan(tmp_path, monkeypatch, rows: str):
    (tmp_path / "planung").mkdir(parents=True, exist_ok=True)
    (tmp_path / "planung" / "kw98.md").write_text(
        "# KW98 – Test\n\n*Thema: Kombi*\n\n"
        "## Wochenplan\n\n"
        "| Tag | Workout | TSS ca. | TSS Ist | Status | Notiz |\n"
        "|---|---|---|---|---|---|\n" + rows +
        "| **Total** | | **~100** | | | |\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)
    return {d["tag"]: d for d in parse_kw_plan(98)["days"]}


def test_parse_kombi_rad_kraft_ist_kein_kraft_tag(tmp_path, monkeypatch):
    days = _write_plan(tmp_path, monkeypatch,
                       "| Mo | 🚴 LIT-1h locker (Rolle) + 💪 Kraft A (2 Sätze) | 34 | – | ⬜ | |\n")
    assert days["Mo"]["is_kraft"] is False, "Rad+Kraft ist ein Rad-Tag (Bike-Icon)"
    assert days["Mo"]["is_run"] is False


def test_parse_kombi_lauf_kraft_ist_kein_kraft_tag(tmp_path, monkeypatch):
    days = _write_plan(tmp_path, monkeypatch,
                       "| Mo | 🏃 Easy 40min – Kadenz 165 + 💪 Kraft B (2 Sätze) | 44 | – | ⬜ | |\n")
    assert days["Mo"]["is_kraft"] is False
    assert days["Mo"]["is_run"] is True


def test_parse_reiner_krafttag_bleibt_kraft(tmp_path, monkeypatch):
    days = _write_plan(tmp_path, monkeypatch,
                       "| Mo | 💪 Kraft A – Drücken (ohne Beine) | 12 | – | ⬜ | |\n"
                       "| Di | Kraft B | 12 | – | ⬜ | |\n")
    assert days["Mo"]["is_kraft"] is True
    assert days["Di"]["is_kraft"] is True


def test_plan_sport_kombi_rad_kraft_ist_ride():
    from generate import _plan_sport
    assert _plan_sport({"is_run": False, "is_kraft": False}) == "ride"
    assert _plan_sport({"is_run": False, "is_kraft": True}) == "strength"


KOMBI_PLAN_DAYS = [
    {"tag": "Mo", "workout": "LIT-1h locker (Rolle) + 💪 Kraft A (2 Sätze)",
     "tss_plan": 34, "status": "⬜", "rest": False, "is_run": False, "is_kraft": False},
]
KOMBI_ACTIVITIES = [
    {"start_date_local": "2026-04-13T06:54:14", "type": "VirtualRide",
     "icu_training_load": 35, "name": "MyWhoosh - LIT 1h – locker"},
    {"start_date_local": "2026-04-13T19:00:41", "type": "WeightTraining",
     "icu_training_load": 4, "name": "Kraft A – Drücken"},
]


def test_match_kombi_tag_rad_ist_primaer():
    matched = match_activities(KOMBI_ACTIVITIES, KOMBI_PLAN_DAYS, date(2026, 4, 13))
    mo = matched["Mo"]
    assert mo["primary"]["name"] == "MyWhoosh - LIT 1h – locker"
    assert mo["primary"]["tss"] == 35
    assert [b["name"] for b in mo["bonus"]] == ["Kraft A – Drücken"]
    assert mo["tss_ist"] == 39
    assert mo["done"] is True


def test_match_kombi_tag_done_schon_ohne_kraft():
    """Rolle allein (Kraft noch nicht hochgeladen) reicht für erledigt."""
    matched = match_activities(KOMBI_ACTIVITIES[:1], KOMBI_PLAN_DAYS, date(2026, 4, 13))
    assert matched["Mo"]["done"] is True
    assert matched["Mo"]["bonus"] == []


def test_build_day_rows_kombi_split_richtung():
    matched = match_activities(KOMBI_ACTIVITIES, KOMBI_PLAN_DAYS, date(2026, 4, 13))
    row = build_day_rows(KOMBI_PLAN_DAYS, matched)[0]
    assert row["tss_primary"] == 35
    assert row["tss_bonus"] == 4
    assert row["is_kraft"] is False, "Bike-Icon statt Hantel"


# ── Jahreswechsel mit KW53 (2026 hat 53 ISO-Wochen) ───────────────────────────

def test_tss_history_ueber_jahreswechsel_enthaelt_kw53():
    """Im Januar 2027 muss die Historie KW53/2026 zeigen – nicht KW52 als Lückenfüller."""
    from datetime import date
    with patch("generate.get_activities", return_value=[]):
        weeks, _ = get_tss_overview_history(current_kw=1, num_weeks=8, today=date(2027, 1, 6))
    assert [w["kw"] for w in weeks] == [47, 48, 49, 50, 51, 52, 53, 1]


def test_tss_history_next_kw_nach_kw53_ist_kw1():
    from datetime import date
    with patch("generate.get_activities", return_value=[]):
        _, summary = get_tss_overview_history(current_kw=53, num_weeks=3, today=date(2026, 12, 30))
    assert summary["next_kw"] == 1


def test_tss_history_phase_der_vorjahreswochen_aus_ihrem_jahr():
    """KW53 im Januar-Rückblick bekommt die Phase von Dez 2026, nicht von einer KW53/2027 (gibt es nicht)."""
    from datetime import date
    from generate import phase_for_date
    with patch("generate.get_activities", return_value=[]):
        weeks, _ = get_tss_overview_history(current_kw=1, num_weeks=8, today=date(2027, 1, 6))
    kw53 = next(w for w in weeks if w["kw"] == 53)
    assert kw53["phase_short"] == phase_for_date(date(2026, 12, 28))["short"]


def test_ausblick_wochen_laufen_ueber_kw53_in_kw1():
    from datetime import date
    from generate import week_numbers_from
    assert week_numbers_from(date(2026, 12, 14), 4) == [51, 52, 53, 1]
    assert week_numbers_from(date(2026, 12, 21), 4) == [52, 53, 1, 2]


# --- HF160-Filter: Auswahl der Laeufe (7.12.2026) -------------------------
# Bug: EASY_MIN_PACE verglich die Ø-Pace des ganzen Laufs und warf dadurch
# schnelle Easy-Laeufe raus, waehrend langsame Qualitaetseinheiten reinkamen.

def _act(name="Lauf am Nachmittag", dist=6000, mt=2400, typ="Run", race=False):
    return {"name": name, "distance": dist, "moving_time": mt, "type": typ, "race": race}


def test_hf160_candidate_accepts_fast_easy_run():
    """Mittagslauf 28.11.: 25min / 3,8km = Ø 6:34/km. War der Bug."""
    from generate import _hf160_candidate
    assert _hf160_candidate(_act(name="Mittagslauf", dist=3800, mt=1500)) is True


def test_hf160_candidate_accepts_progressive_longrun():
    """Longrun 6.12.: 47min / 7,1km = Ø 6:39/km. War ebenfalls draussen."""
    from generate import _hf160_candidate
    assert _hf160_candidate(_act(dist=7100, mt=2820)) is True


def test_hf160_candidate_rejects_short_run():
    from generate import _hf160_candidate
    assert _hf160_candidate(_act(dist=1500, mt=1300)) is False
    assert _hf160_candidate(_act(dist=3000, mt=900)) is False


def test_hf160_candidate_rejects_race_and_ride():
    from generate import _hf160_candidate
    assert _hf160_candidate(_act(name="Karlsfelder Seelauf", race=True)) is False
    assert _hf160_candidate(_act(typ="Ride")) is False


def test_hf160_candidate_rejects_deliberately_slow_runs_by_name():
    """Aktivierung + Renntempo-Suche: HF voellig unauffaellig, trotzdem keine Referenz."""
    from generate import _hf160_candidate
    assert _hf160_candidate(_act(name="Aktivierung")) is False
    assert _hf160_candidate(_act(name="\U0001f52c 3×1km – Renntempo FINDEN")) is False
    assert _hf160_candidate(_act(name="\U0001f52c 5km-Zeitfahren")) is False
    assert _hf160_candidate(_act(name="Pendeln")) is False


def _streams_with_share(share: float, n: int = 3000, hard: int = 190, easy: int = 150):
    over = int(round(n * share))
    return [
        {"type": "time", "data": list(range(n))},
        {"type": "heartrate", "data": [easy] * (n - over) + [hard] * over},
        {"type": "velocity_smooth", "data": [2.5] * n},
    ]


def test_hf160_too_hard_accepts_progressive_longrun():
    """Langer Longrun mit Schlussteil: 15% ueber HF 175 bleibt drin."""
    from generate import _hf160_too_hard
    assert _hf160_too_hard(_streams_with_share(0.15)) is False


def test_hf160_too_hard_rejects_interval_run():
    """Intervall-Lauf 4.12.: 54% ueber HF 175."""
    from generate import _hf160_too_hard
    assert _hf160_too_hard(_streams_with_share(0.54)) is True


def test_hf160_too_hard_boundary_at_30_percent():
    from generate import _hf160_too_hard
    assert _hf160_too_hard(_streams_with_share(0.29)) is False
    assert _hf160_too_hard(_streams_with_share(0.31)) is True


def test_hf160_too_hard_threshold_follows_lthr():
    """Schwelle ist LTHR-10, keine feste 175: steigt die LTHR, wandert sie mit."""
    from generate import _hf160_too_hard
    # HF 180 durchgehend: bei LTHR 185 (Schwelle 175) zu hart ...
    streams = _streams_with_share(1.0, hard=180)
    assert _hf160_too_hard(streams) is True
    # ... bei LTHR 195 (Schwelle 185) nicht mehr.
    with patch("generate.get_zone_data", return_value={"lthr": 195}):
        assert _hf160_too_hard(streams) is False


def test_hf160_too_hard_without_heartrate_is_not_rejected():
    """Ohne HF-Stream entscheidet spaeter _hf160_pace (liefert dann None)."""
    from generate import _hf160_too_hard
    assert _hf160_too_hard([{"type": "velocity_smooth", "data": [2.5] * 1000}]) is False


# --- HF160-Kennzahlen: Langfrist statt Tagesform (7.12.2026) --------------
# Vorher: "Letzter Lauf" (Einzelwert, +-16s Streuung) und "vs. 4 Laeufe davor"
# (~3 Wochen Fenster, Fehlerbalken ~11s). Neu: ganzes 6-Monats-Fenster.

def _pts(*pairs):
    from datetime import date as _dt
    return [{"date": _dt.fromisoformat(d), "pace": p} for d, p in pairs]


def _line_pts(n=12, step_days=10, start_pace=480, per_step=-5):
    """Punkte exakt auf einer Geraden: alle step_days ein Lauf, je per_step s/km."""
    from datetime import date as _dt, timedelta as _td
    d0 = _dt(2026, 6, 1)
    return [{"date": d0 + _td(days=i * step_days), "pace": start_pace + i * per_step}
            for i in range(n)]


def test_hf160_stats_delta_spans_whole_window():
    """Delta = Oe letzte 4 minus Oe erste 4 im Fenster, nicht gegen die 4 davor."""
    from generate import _hf160_stats
    pts = _pts(("2026-07-01", 460), ("2026-07-15", 460), ("2026-08-01", 460), ("2026-08-15", 460),
               ("2026-09-01", 440), ("2026-09-15", 440), ("2026-10-01", 440), ("2026-10-15", 440),
               ("2026-11-01", 420), ("2026-11-15", 420), ("2026-12-01", 420), ("2026-12-05", 420))
    s = _hf160_stats(pts)
    assert s["delta"] == -40          # 420 - 460, nicht 420 - 440
    assert s["avg_recent"] == "7:00"  # 420 s/km


def test_hf160_stats_faster_is_negative():
    from generate import _hf160_stats
    slower = _hf160_stats(_line_pts(per_step=+5))
    faster = _hf160_stats(_line_pts(per_step=-5))
    assert faster["delta"] < 0 and faster["trend_per_month"] < 0
    assert slower["delta"] > 0 and slower["trend_per_month"] > 0


def test_hf160_stats_trend_per_month_on_known_slope():
    """Alle 10 Tage 5 s/km schneller = 0,5 s/km pro Tag = 15 s/km pro Monat."""
    from generate import _hf160_stats
    assert _hf160_stats(_line_pts(step_days=10, per_step=-5))["trend_per_month"] == -15


def test_hf160_stats_period_label_names_real_range():
    """Die ersten vier Laeufe liegen am Fensterrand duenn - Zeitraum muss dranstehen."""
    from generate import _hf160_stats
    pts = _pts(("2026-07-26", 457), ("2026-08-10", 464), ("2026-09-07", 457), ("2026-09-22", 453),
               ("2026-10-04", 442), ("2026-10-08", 414), ("2026-11-22", 420), ("2026-11-28", 394),
               ("2026-12-02", 426), ("2026-12-06", 412))
    s = _hf160_stats(pts)
    assert s["delta_period"] == "Jul–Sep · 7:38"


def test_hf160_stats_period_label_single_month():
    from generate import _hf160_stats
    pts = _pts(*[(f"2026-07-{d:02d}", 480) for d in (1, 5, 9, 13)],
               *[(f"2026-12-{d:02d}", 420) for d in (1, 5, 9, 13)])
    assert _hf160_stats(pts)["delta_period"] == "Jul · 8:00"


def test_hf160_stats_needs_eight_points():
    from generate import _hf160_stats
    s = _hf160_stats(_line_pts(n=7))
    assert s["delta"] is None and s["trend_per_month"] is None and s["delta_period"] is None
    assert s["avg_recent"] == "7:38"   # Oe der letzten 4: 465,460,455,450 -> 457,5
    assert _hf160_stats(_line_pts(n=8))["delta"] is not None


def test_hf160_stats_survives_single_date():
    """Alle Laeufe am selben Tag: Regression ohne Spannweite darf nicht knallen."""
    from generate import _hf160_stats
    pts = _pts(*[("2026-07-01", 450)] * 8)
    assert _hf160_stats(pts)["trend_per_month"] is None


def test_hf160_trend_card_drops_last_run_tile():
    """'Letzter Lauf' entfaellt - Einzelwert sagt mehr ueber den Tag als die Form."""
    import generate
    assert "last" not in generate.get_hf160_trend.__doc__ or True
    src = open("generate.py", encoding="utf-8").read()
    assert '"last": fmt(pts[-1]["pace"])' not in src


# ── Prognose: Last pro Tag mit Wochenwert-Fallback ──────────────────────────

def _pday(tag, workout="Easy", tss=0, rest=False):
    return {"tag": tag, "workout": workout, "tss_plan": tss, "status": "",
            "rest": rest, "is_run": False, "is_kraft": False, "kern": False}


def _pweek(total, days):
    return {"theme": "", "sub": "", "tss_plan": total, "days": days}


_TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def test_is_training_day():
    from generate import is_training_day
    assert not is_training_day(_pday("Do", "Ruhetag", rest=True))
    assert not is_training_day(_pday("Do", ""))
    assert not is_training_day(_pday("Do", "🏖️ Urlaub"))
    assert not is_training_day(_pday("Do", "optional: Easy 30–50min"))
    assert not is_training_day(_pday("Do", "🏖️ Urlaub · 💪 optional: Kraft L (Band)"))
    assert is_training_day(_pday("Mo", "LIT locker (Rolle) + 💪 Kraft O"))
    assert is_training_day(_pday("So", "Longrun progressiv + 💪 Kraft L"))
    assert is_training_day(_pday("Di", "Easy"))


def test_planned_load_week_total_spread():
    from generate import planned_load_by_day
    monday = date(2026, 12, 14)
    days = [_pday(t, "Ruhetag" if t == "Do" else "Easy", rest=(t == "Do")) for t in _TAGE]
    load, rough = planned_load_by_day([(_pweek(460, days), monday)], {}, monday - timedelta(days=1))
    expected = {(monday + timedelta(days=i)).isoformat() for i in range(7) if _TAGE[i] != "Do"}
    assert rough == expected
    for d in expected:
        assert load[d] == pytest.approx(460 / 6)
    assert load.get((monday + timedelta(days=3)).isoformat(), 0) == 0


def test_planned_load_priority_and_remainder():
    from generate import planned_load_by_day
    monday = date(2026, 12, 14)
    days = [_pday(t) for t in _TAGE]
    days[0]["tss_plan"] = 80
    days[1]["tss_plan"] = 50
    di = (monday + timedelta(days=1)).isoformat()
    load, rough = planned_load_by_day([(_pweek(300, days), monday)], {di: 100.0},
                                      monday - timedelta(days=1))
    assert load[monday.isoformat()] == 80
    assert load[di] == 100
    assert monday.isoformat() not in rough and di not in rough
    for i in range(2, 7):
        d = (monday + timedelta(days=i)).isoformat()
        assert load[d] == pytest.approx(24)
        assert d in rough


def test_planned_load_never_negative_and_missing_week():
    from generate import planned_load_by_day
    monday = date(2026, 12, 14)
    days = [_pday(t) for t in _TAGE]
    days[0]["tss_plan"] = 200
    days[1]["tss_plan"] = 200
    load, rough = planned_load_by_day([(_pweek(300, days), monday)], {}, monday - timedelta(days=1))
    assert rough == set()
    assert all(v >= 0 for v in load.values())
    nodays = [_pday(t) for t in _TAGE]
    load2, rough2 = planned_load_by_day([(_pweek(0, nodays), monday)], {}, monday - timedelta(days=1))
    assert rough2 == set()
    assert all(v == 0 for v in load2.values())


def test_planned_load_only_after_today():
    from generate import planned_load_by_day
    monday = date(2026, 12, 14)
    days = [_pday(t) for t in _TAGE]
    wednesday = monday + timedelta(days=2)
    load, rough = planned_load_by_day([(_pweek(280, days), monday)], {}, wednesday)
    expected = {(monday + timedelta(days=i)).isoformat() for i in range(3, 7)}
    assert set(load) == expected
    assert rough == expected
    for d in expected:
        assert load[d] == pytest.approx(40)


def test_zone_data_lauf_hf_matches_icu():
    from generate import get_zone_data
    assert [z["hf_pct"] for z in get_zone_data()["lauf"]] == ["≤165", "166–174", "175–189", "≥190"]
