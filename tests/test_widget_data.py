"""Tests für die Widget-Daten (docs/widget.json) – Spec docs/superpowers/specs/2026-12-17-iphone-widget-design.md."""
import json
from datetime import date, datetime, timezone

import pytest

from generate import build_widget_data, short_workout


@pytest.mark.parametrize("text, expected", [
    ("LIT 45min – 186W (Rolle) + 💪 Kraft O", "LIT 45min"),
    ("HIT_EB 4×6min – 341W (Rolle)", "HIT_EB 4×6min"),
    ("Lauf-VO2max 4×800m – 4:30–4:42 pro 800m", "Lauf 4×800m"),
    ("Lauf-Intervalle VO2max 4×3min", "Lauf 4×3min"),
    ("🤸 Plyo + 🏃 Longrun 54min progressiv + 💪 Kraft L", "Longrun 54min"),
    ("Longrun locker (optional, vor der Abfahrt)", "Longrun"),
    ("Ruhetag", "Ruhetag"),
    ("🏖️ Urlaub · 💪 optional: Kraft L (Band)", "Urlaub"),
    ("optional: Easy 30–50min", "Easy 30–50min"),
    ("💪", "Training"),
    ("", "Training"),
])
def test_short_workout(text, expected):
    assert short_workout(text) == expected


def test_short_workout_never_longer_than_15():
    assert len(short_workout("A" * 30)) == 15
    assert len(short_workout("Schwellenintervalle lang mit Kadenzwechsel")) <= 15
    assert short_workout("Schwellenintervalle lang mit Kadenzwechsel") == "Schwellenintervalle"[:15]


TAGS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def _ctx(**over):
    days = [{"tag": t, "workout": w, "tss_plan": tss, "kern": k, "done": d, "rest": r}
            for t, w, tss, k, d, r in [
                ("Mo", "LIT 45min – 186W (Rolle) + 💪 Kraft O", 33, False, True, False),
                ("Di", "HIT_EB 4×6min – 341W (Rolle)", 90, True, True, False),
                ("Mi", "Ruhetag", 0, False, False, True),
                ("Do", "Easy 30min – nach HF", 38, False, False, False),
                ("Fr", "Lauf-VO2max 4×800m – 4:30–4:42 pro 800m", 71, True, False, False),
                ("Sa", "LIT 2h45 – 186W (Rolle)", 99, True, False, False),
                ("So", "🤸 Plyo + 🏃 Longrun 54min progressiv + 💪 Kraft L", 83, False, False, False)]]
    pts = [{"c": 30 + i * 0.2, "p": 0} for i in range(50)] + [{"c": 40 + i * 0.1, "p": 1} for i in range(20)]
    ctx = {"kw": 51, "readiness_score": 75, "biometrics_pending": False, "ctl": 41.2, "atl": 49.0,
           "tss_ist": 123, "tss_plan": 414, "days": days, "fitness_chart": {"available": True, "pts": pts},
           "hrv_val": "46 ms", "sleep_val": "7.2h"}
    ctx.update(over)
    return ctx


NOW = datetime(2026, 12, 17, 7, 40, tzinfo=timezone.utc)


def test_widget_data_fields():
    w = build_widget_data(_ctx(), date(2026, 12, 14), NOW)
    assert w["at"] == "2026-12-17T07:40:00Z"
    assert w["kw"] == 51 and w["readiness"] == 75
    assert w["ctl"] == 41.2 and w["atl"] == 49.0 and w["tsb"] == -7.8
    assert w["tss_done"] == 123 and w["tss_plan"] == 414
    assert [d["date"] for d in w["days"]][3] == "2026-12-17"
    assert w["days"][4] == {"date": "2026-12-18", "name": "Lauf-VO2max 4×800m – 4:30–4:42 pro 800m",
                            "short": "Lauf 4×800m", "tss": 71, "kern": True, "done": False, "rest": False}
    assert all(len(d["short"]) <= 15 for d in w["days"])
    json.dumps(w)  # serialisierbar


def test_widget_data_has_no_private_biometrics():
    w = build_widget_data(_ctx(), date(2026, 12, 14), NOW)
    assert not {"hrv", "sleep_h", "hrv_val", "sleep_val", "weight", "restingHR"} & set(w)


def test_widget_data_curve():
    w = build_widget_data(_ctx(), date(2026, 12, 14), NOW)
    assert len(w["ctl_hist"]) == 42
    assert w["ctl_hist"][-1] == round(30 + 49 * 0.2, 1)
    assert w["ctl_fc"][0] == w["ctl_hist"][-1]
    assert len(w["ctl_fc"]) == 15


def test_widget_data_readiness_null_when_pending():
    assert build_widget_data(_ctx(biometrics_pending=True), date(2026, 12, 14), NOW)["readiness"] is None


def test_widget_data_empty_week():
    assert build_widget_data(_ctx(days=[]), date(2026, 12, 14), NOW)["days"] == []


def test_widget_data_without_chart():
    w = build_widget_data(_ctx(fitness_chart={"available": False}), date(2026, 12, 14), NOW)
    assert w["ctl_hist"] == [] and w["ctl_fc"] == []


def test_main_writes_widget_json(tmp_path, monkeypatch):
    import generate
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(generate, "build_context", lambda kw, monday, sunday: _ctx())
    monkeypatch.setattr(generate, "render", lambda ctx: "<html></html>")
    generate.main()
    assert (tmp_path / "docs" / "dashboard.html").read_text() == "<html></html>"
    data = json.loads((tmp_path / "docs" / "widget.json").read_text(encoding="utf-8"))
    assert len(data["days"]) == 7 and data["readiness"] == 75


def test_widget_data_week_without_plan_file_is_empty():
    from generate import _empty_days
    for d in (_empty_days()):
        d["done"] = False
    assert build_widget_data(_ctx(days=_empty_days()), date(2026, 12, 14), NOW)["days"] == []


def test_widget_data_drops_unplanned_day():
    ctx = _ctx()
    ctx["days"][3] = {"tag": "Do", "workout": "", "tss_plan": 0, "kern": False, "done": False, "rest": False}
    dates = [d["date"] for d in build_widget_data(ctx, date(2026, 12, 14), NOW)["days"]]
    assert "2026-12-17" not in dates and len(dates) == 6


def test_main_keeps_dashboard_when_widget_fails(tmp_path, monkeypatch, capsys):
    import generate
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(generate, "build_context", lambda kw, monday, sunday: _ctx())
    monkeypatch.setattr(generate, "render", lambda ctx: "<html></html>")
    def boom(*a, **k):
        raise ValueError("kaputt")
    monkeypatch.setattr(generate, "build_widget_data", boom)
    generate.main()  # darf nicht werfen, sonst committet der Workflow das Dashboard nicht
    assert (tmp_path / "docs" / "dashboard.html").exists()
    assert "widget.json" in capsys.readouterr().out
