#!/usr/bin/env python3
from __future__ import annotations
import os
import base64
import html
import math
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import requests
from jinja2 import Environment, FileSystemLoader

# ── Config ──────────────────────────────────────────────────────────────────
API_KEY = os.environ.get("INTERVALS_API_KEY", "")
ATHLETE_ID = os.environ.get("INTERVALS_ATHLETE_ID", "")
BASE_URL = f"https://intervals.icu/api/v1/athlete/{ATHLETE_ID}"
AUTH = "Basic " + base64.b64encode(f"API_KEY:{API_KEY}".encode()).decode()
CIRC_OUTER = 2 * math.pi * 55   # ≈ 345.4 (r=55 ring)
CIRC_INNER = 2 * math.pi * 41   # ≈ 257.6 (r=41 ring)

# ── Pure utilities ────────────────────────────────────────────────────────────


def calc_ring_offset(value: float, max_value: float, circumference: float) -> float:
    """SVG stroke-dashoffset for a ring at value/max_value fill."""
    pct = min(max(value / max_value, 0), 1)
    return round(circumference * (1 - pct), 1)


def _avg(values: list) -> float:
    return sum(values) / len(values) if values else 0.0


def _std_dev(values: list) -> float:
    if len(values) < 2:
        return 1.0
    mean = _avg(values)
    return (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5


def calc_ramprate(wellness_history: list[dict]) -> float:
    """ATL change over last 7 days. >7 = elevated, >10 = too fast (injury risk)."""
    atl_entries = [(w["id"][:10], w["atl"]) for w in wellness_history if w.get("atl") and w.get("id")]
    if len(atl_entries) < 8:
        return 0.0
    atl_today = atl_entries[-1][1]
    atl_7d_ago = atl_entries[-8][1]
    return round(atl_today - atl_7d_ago, 1)


def project_pmc(ctl_today: float, atl_today: float,
                planned_weekly_tss: list[tuple],
                race_date: date) -> dict:
    """Project CTL/ATL/TSB forward to race_date using planned weekly TSS.
    Banister decay: CTL τ=42d, ATL τ=7d. Starts from tomorrow (today already in ctl_today)."""
    # Build day→daily_tss map (weekly TSS distributed evenly)
    daily_map: dict[str, float] = {}
    for week_start, total_tss in planned_weekly_tss:
        daily_avg = total_tss / 7
        for d in range(7):
            day = (week_start + timedelta(days=d)) if isinstance(week_start, date) else date.fromisoformat(week_start) + timedelta(days=d)
            daily_map[day.isoformat()] = daily_avg

    ctl, atl = ctl_today, atl_today
    current = date.today() + timedelta(days=1)
    while current <= race_date:
        daily_tss = daily_map.get(current.isoformat(), 0.0)
        ctl = ctl * (1 - 1/42) + daily_tss / 42
        atl = atl * (1 - 1/7) + daily_tss / 7
        current += timedelta(days=1)

    tsb_race = round(ctl - atl, 1)
    if 5 <= tsb_race <= 25:
        status = "on_track"
    elif tsb_race > 25:
        status = "too_fresh"
    else:
        status = "too_tired"
    return {"ctl_race": round(ctl, 1), "atl_race": round(atl, 1),
            "tsb_race": tsb_race, "tsb_status": status}


def parse_planned_tss_from_kw_files(from_kw: int, to_kw: int, year: int) -> list[tuple]:
    """Read planned weekly TSS from kw-plan files for PMC projection.
    Returns list of (monday_date, tss_float) for each KW with a parseable tss_plan."""
    result = []
    for kw in range(from_kw, to_kw + 1):
        plan = parse_kw_plan(kw)
        tss = plan.get("tss_plan", 0)
        if tss > 0:
            monday, _ = week_date_range(kw, year)
            result.append((monday, float(tss)))
    return result


def calc_subjective(wellness_window: list) -> dict | None:
    """Subjektiver Sub-Score aus Ermüdung/Muskelkater/Stress/Verletzung.
    Felder: fatigue, soreness, stress, injury — 1–4-Skala, 1=best.
    Gibt None zurück wenn keine subjektiven Daten vorhanden.
    """
    if not wellness_window:
        return None
    latest = wellness_window[-1]
    fatigue  = latest.get("fatigue")
    soreness = latest.get("soreness")
    stress   = latest.get("stress")
    injury   = latest.get("injury")

    if all(v is None for v in [fatigue, soreness, stress, injury]):
        return None

    FATIGUE_LABELS = ["Niedrig", "Durchschn.", "Hoch", "Extrem"]
    MUSCLE_LABELS  = ["Niedrig", "Durchschn.", "Hoch", "Extrem"]
    STRESS_LABELS  = ["Niedrig", "Durchschn.", "Hoch", "Extrem"]
    INJURY_LABELS  = ["Keine ✅", "Niggle", "Schlecht", "Verletzt"]

    def sub_pts(value, max_pts):
        if value is None:
            return None
        return round(((5 - value) / 4) * max_pts)

    verletzung_flag = None
    if injury == 4:
        verletzung_flag = "🚨 Verletzt"
    elif injury == 3:
        verletzung_flag = "⚠️ Schlecht"
    elif injury == 2:
        verletzung_flag = "Niggle"

    fatigue_pts  = sub_pts(fatigue,  35)
    soreness_pts = sub_pts(soreness, 25)
    stress_pts   = sub_pts(stress,   25)
    injury_pts   = sub_pts(injury,   15)
    if injury == 3 and injury_pts is not None:
        injury_pts = round(injury_pts / 2)
    if injury == 4:
        injury_pts = 0

    fields = [
        (fatigue_pts, 35), (soreness_pts, 25), (stress_pts, 25), (injury_pts, 15)
    ]
    available = [(p, m) for p, m in fields if p is not None]
    total_pts = sum(p for p, _ in available)
    total_max = sum(m for _, m in available)

    score = 0 if injury == 4 else (round(total_pts / total_max * 100) if total_max else None)

    def comp(value, max_pts, labels, pts):
        if value is None:
            return None
        return {"punkte": pts, "max": max_pts, "detail": f"{labels[value-1]} ({value}/4)"}

    return {
        "score": score,
        "verletzung_flag": verletzung_flag,
        "komponenten": {
            "ermuedung":   comp(fatigue,  35, FATIGUE_LABELS, fatigue_pts),
            "muskelkater": comp(soreness, 25, MUSCLE_LABELS,  soreness_pts),
            "stress":      comp(stress,   25, STRESS_LABELS,  stress_pts),
            "verletzung":  comp(injury,   15, INJURY_LABELS,  injury_pts),
        },
    }


# ── Readiness ─────────────────────────────────────────────────────────────────
# Morgendlicher Erholungszustand aus Körpersignalen + Gefühl. TSB zählt bewusst
# NICHT mit: er ist ein Lastmodell, keine Messung, und steht im Trainingsform-Ring.
# HRV und Ruhepuls schwanken von Tag zu Tag stark → 70 % 7-Tage-Schnitt gegen den
# 30-Tage-Normalbereich (Plews/Buchheit), 30 % der heutige Wert. Nur echte
# Ausreißer (HRV < −2,5 SD, Ruhepuls > +7 bpm) erzwingen sofort Rot.
# Gleiche Logik im Coach: intervals-mcp/server.js → computeReadiness().

READINESS_WEIGHTS = {"hrv": 35, "ruhepuls": 20, "schlaf": 20, "gefuehl": 25}
READINESS_BASELINE_DAYS = 30
READINESS_FLAG_CAP = 45


def _round(x: float) -> int:
    """Kaufmännisch runden wie Math.round im Coach (Python rundet .5 zur geraden Zahl)."""
    return math.floor(x + 0.5)


def _tier_hrv(z: float) -> int:
    """HRV-Abweichung in SD-Einheiten → 0–100."""
    if z >= 0.5:  return 100
    if z >= 0:    return 90
    if z >= -0.5: return 75
    if z >= -1:   return 60
    if z >= -2:   return 30
    return 0


def _tier_rhr(diff: float) -> int:
    """Ruhepuls-Abweichung in bpm (positiv = höher) → 0–100."""
    if diff <= -2: return 100
    if diff <= 0:  return 85
    if diff <= 2:  return 65
    if diff <= 4:  return 35
    return 0


def _tier_sleep(hours: float) -> int:
    if hours >= 8:   return 100
    if hours >= 7.5: return 85
    if hours >= 7:   return 70
    if hours >= 6.5: return 50
    if hours >= 5.5: return 25
    return 0


def readiness_breakdown(history: list[dict]) -> dict:
    """Readiness für den letzten Eintrag in history (chronologisch).

    Baseline = bis zu 30 Einträge VOR dem Tag, Trend = letzte 7 Einträge inkl. Tag,
    Schlaf = Tag + Schnitt der letzten 3 Nächte. Fehlende Signale werden nicht
    neutral aufgefüllt, sondern die übrigen anteilig hochgerechnet.
    """
    if not history:
        return {"score": 0, "score_obj": None, "score_sub": None, "flag": None, "parts": {}}
    today    = history[-1]
    baseline = history[-READINESS_BASELINE_DAYS - 1:-1]
    last7    = history[-7:]
    parts: dict[str, int] = {}
    flag = None

    # HRV
    hrv_base = [w["hrv"] for w in baseline if w.get("hrv")]
    hrv_7    = [w["hrv"] for w in last7 if w.get("hrv")]
    if len(hrv_base) >= 5 and hrv_7:
        mean, sd = _avg(hrv_base), max(_std_dev(hrv_base), 1)
        # 7-Tage-Schnitt gegen den vollen Normalbereich (wie COROS) – ein auf SD/2
        # geschärfter Trend machte Werte im COROS-Normalbereich zu 30 Punkten
        trend = _tier_hrv((_avg(hrv_7) - mean) / sd)
        if today.get("hrv"):
            z_today = (today["hrv"] - mean) / sd
            parts["hrv"] = _round(0.7 * trend + 0.3 * _tier_hrv(z_today))
            if z_today < -2.5:
                flag = "HRV stark unter Normalbereich"
        else:
            parts["hrv"] = trend

    # Ruhepuls
    rhr_base = [w["restingHR"] for w in baseline if w.get("restingHR")]
    rhr_7    = [w["restingHR"] for w in last7 if w.get("restingHR")]
    if len(rhr_base) >= 5 and rhr_7:
        mean  = _avg(rhr_base)
        trend = _tier_rhr(_avg(rhr_7) - mean)
        if today.get("restingHR"):
            d_today = today["restingHR"] - mean
            parts["ruhepuls"] = _round(0.7 * trend + 0.3 * _tier_rhr(d_today))
            if d_today > 7:
                flag = flag or "Ruhepuls deutlich erhöht"
        else:
            parts["ruhepuls"] = trend

    # Schlaf
    sleep_3 = [w["sleepSecs"] / 3600 for w in history[-3:] if w.get("sleepSecs")]
    if sleep_3:
        hours = (0.5 * today["sleepSecs"] / 3600 + 0.5 * _avg(sleep_3)
                 if today.get("sleepSecs") else _avg(sleep_3))
        pts = _tier_sleep(hours)
        if today.get("sleepQuality") is not None:
            pts = _round(0.6 * pts + 0.4 * (5 - today["sleepQuality"]) / 4 * 100)
        parts["schlaf"] = pts

    def weighted(keys):
        avail = [(parts[k], READINESS_WEIGHTS[k]) for k in keys if k in parts]
        if not avail:
            return None
        return _round(sum(p * w for p, w in avail) / sum(w for _, w in avail))

    score_obj = weighted(["hrv", "ruhepuls", "schlaf"])
    sub       = calc_subjective([today])
    score_sub = sub["score"] if sub else None
    if score_sub is not None:
        parts["gefuehl"] = score_sub
    score = weighted(["hrv", "ruhepuls", "schlaf", "gefuehl"]) or 0

    if flag:
        score = min(score, READINESS_FLAG_CAP)
        if score_obj is not None:
            score_obj = min(score_obj, READINESS_FLAG_CAP)
    if sub and sub["verletzung_flag"] == "🚨 Verletzt":
        score = 0
    return {"score": score, "score_obj": score_obj, "score_sub": score_sub,
            "flag": flag, "parts": parts}


def calc_readiness(history: list[dict]) -> int:
    """Readiness-Score 0–100 für den letzten Tag in history."""
    return readiness_breakdown(history)["score"]


def hrv_status_label(hrv: float, hrv_mean: float, hrv_std: float) -> tuple[str, str]:
    """Returns (label, color) for HRV status per Coros 4-level classification."""
    if hrv_std == 0 or hrv_mean == 0:
        return "Normal", "var(--accent)"
    dev = (hrv - hrv_mean) / hrv_std
    if dev > 1.0:
        return "Erhöht", "var(--yellow)"
    if dev >= -1.0:
        return "Normal", "var(--green)"
    if dev >= -2.0:
        return "Reduziert", "var(--orange)"
    return "Niedrig", "var(--red)"


def week_date_range(kw: int, year: int) -> tuple[date, date]:
    """Returns (monday, sunday) for ISO week kw in year."""
    monday = date.fromisocalendar(year, kw, 1)
    return monday, monday + timedelta(days=6)


# Status als Markierung (Balken, Ringe) vs. als Text (Zahlen, Labels):
# Amber #fab219 hat auf Weiss 1,8:1 – als Flaeche in Ordnung, als Text nicht.
STATUS_MARK = {"good": "#5b8f3a", "warn": "#fab219", "crit": "#d03b3b"}
STATUS_TEXT = {"good": "#46702c", "warn": "#a4540b", "crit": "#c2321a"}


def _status_key(value: float, good_at: float, warn_at: float) -> str:
    """Schwellenvergleich → 'good' | 'warn' | 'crit'."""
    if value >= good_at:
        return "good"
    if value >= warn_at:
        return "warn"
    return "crit"


# ── Icon-Set ──────────────────────────────────────────────────────────────────
# Form aus dem Favicon abgeleitet: runde Enden, Strichstärke rund 9 % der
# Kantenlänge, kein Detail darunter – auf dem 24er Raster 2 px. Die Icons erben
# currentColor, tragen also die Farbe der Stelle, an der sie stehen.
ICON_PATHS: dict[str, str] = {
    "heart":    '<path d="M12 20C7 16.5 4 13.7 4 10.3A4.3 4.3 0 0 1 12 7.8 4.3 4.3 0 0 1 20 10.3C20 13.7 17 16.5 12 20Z"/>',
    "calendar": '<rect x="3.5" y="5.5" width="17" height="15" rx="4"/><path d="M8.5 3v4M15.5 3v4M3.5 10.5h17"/><circle cx="12" cy="15.5" r="1.6" class="solid"/>',
    "bolt":     '<path d="M14.2 2.6 5.4 13.8h5.4L9.8 21.4 18.6 10.2h-5.4Z"/>',
    "bike":     '<circle cx="6" cy="16.5" r="3.5"/><circle cx="18" cy="16.5" r="3.5"/><path d="M6 16.5 10.5 8h4.2l3.3 8.5M9.5 8h4"/>',
    "run":      '<circle cx="16" cy="4.8" r="2"/><path d="M14.4 8.8 11.4 13.2"/><path d="M14.4 8.8 17.8 10.4 18.6 13.6"/><path d="M14.4 8.8 11 9.8 9.2 7.6"/><path d="M11.4 13.2 13.8 16.4 12.6 20.6"/><path d="M11.4 13.2 8.2 15.2 5.8 19.4"/>',
    "dumbbell": '<path d="M4 9.5v5M7 7v10M17 7v10M20 9.5v5M7 12h10"/>',
    "moon":     '<path d="M20 14.3A8 8 0 1 1 9.7 4a6.4 6.4 0 0 0 10.3 10.3Z"/>',
    "bars":     '<path d="M4 19.5V10M10 19.5V5M16 19.5v-6.5M3 19.5h18"/>',
    "trend":    '<path d="M3.5 16.5 9 10.5l3.5 3L20.5 6"/><path d="M15.5 6h5v5"/>',
    "scale":    '<path d="M12 4.5v15M5 8.5h14M5 8.5 2.8 14a3.2 3.2 0 0 0 4.4 0L5 8.5ZM19 8.5 16.8 14a3.2 3.2 0 0 0 4.4 0L19 8.5Z"/>',
    "flask":    '<path d="M9.5 3v6.4L5 17.2a2 2 0 0 0 1.7 3.1h10.6a2 2 0 0 0 1.7-3.1L14.5 9.4V3"/><path d="M8 3h8M7.6 14.6h8.8"/>',
    "steps":    '<path d="M7.5 3.5c1.9 0 2.8 2.2 2.6 4.7-.2 2.1-1 3.6-1 5.3H5.6C5.3 11.6 4.8 10 4.8 8c0-2.6 1-4.5 2.7-4.5ZM5.8 16.5h3.4v1.2a1.7 1.7 0 0 1-3.4 0ZM16.5 7.5c1.7 0 2.7 1.9 2.7 4.5 0 2-.5 3.6-.8 5.5h-3.5c0-1.7-.8-3.2-1-5.3-.2-2.5.7-4.7 2.6-4.7ZM14.8 20.5h3.4v1.2a1.7 1.7 0 0 1-3.4 0Z"/>',
    "flag":     '<path d="M5.5 21V4"/><path d="M5.5 4.8h11l-2.2 3.6 2.2 3.6h-11"/>',
}

# Emojis, die in Plantexten stehen, auf Icons abbilden
TEXT_EMOJI_ICONS: dict[str, str] = {
    "🏃": "run", "🚴": "bike", "💪": "dumbbell",
    "🔬": "flask", "🏁": "flag",
}


def icon_svg(name: str) -> str:
    """Inline-SVG für ein Icon aus ICON_PATHS."""
    return (f'<svg viewBox="0 0 24 24" class="ico" aria-hidden="true">'
            f'{ICON_PATHS[name]}</svg>')


def plan_text(text: str) -> str:
    """Freitext aus den Wochenplänen für die Anzeige aufbereiten.

    Reihenfolge ist wichtig: erst escapen (die Dateien sind Markdown, kein
    HTML), dann **fett** auswerten, zuletzt die Emojis durch Icons ersetzen –
    sonst würde das eingefügte SVG gleich wieder escaped.
    """
    out = html.escape(str(text), quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    for emoji, name in TEXT_EMOJI_ICONS.items():
        out = out.replace(emoji, icon_svg(name))
    return out


def fmt_tsb_color(tsb: float) -> str:
    """Returns hex color for TSB value."""
    return STATUS_TEXT[_status_key(tsb, 5, -5)]


def readiness_label(score: int) -> str:
    """Returns emoji + label for readiness score."""
    if score >= 80:
        return "🟢 Voll trainieren"
    if score >= 60:
        return "🟡 Normal trainieren"
    if score >= 40:
        return "🟠 Reduziert trainieren"
    return "🔴 Ruhetag empfohlen"


def readiness_color(score: int) -> str:
    """Textfarbe für den Readiness-Score (Zahlen, Labels)."""
    return STATUS_TEXT[_status_key(score, 80, 60)]


def readiness_mark_color(score: int) -> str:
    """Flächenfarbe für den Readiness-Score (Sparkline-Balken)."""
    return STATUS_MARK[_status_key(score, 80, 60)]


# ── API client ────────────────────────────────────────────────────────────────


def _api_get(path: str) -> list | dict:
    """Generic GET request to intervals.icu API."""
    r = requests.get(
        f"{BASE_URL}{path}",
        headers={"Authorization": AUTH},
        timeout=15
    )
    r.raise_for_status()
    return r.json()


def _api_get_activity(path: str) -> list | dict:
    """GET auf den aktivitaetsbezogenen Pfad (/api/v1/activity/...), nicht unter /athlete."""
    r = requests.get(f"https://intervals.icu/api/v1/activity{path}",
                     headers={"Authorization": AUTH}, timeout=15)
    r.raise_for_status()
    return r.json()


COROS_FILE = Path(__file__).parent / "data" / "coros_wellness.json"


def load_coros() -> dict:
    """Tage aus data/coros_wellness.json (tägliche Claude-Routine via COROS-MCP), Schlüssel = Aufwach-Tag."""
    try:
        return json.loads(COROS_FILE.read_text(encoding="utf-8")).get("days", {})
    except (OSError, ValueError):
        return {}


def apply_coros(wellness: list[dict], days: dict) -> list[dict]:
    """Uhrdaten von COROS über die intervals.icu-Wellness legen.

    COROS ist Quelle für alles, was die Uhr misst: HRV, Ruhepuls, Schlaf (echte Schlafzeit –
    icu `sleepSecs` ist Zeit im Bett), Schritte. intervals.icu bleibt Quelle für Gefühl, Gewicht,
    CTL/ATL. Fehlt ein COROS-Wert, bleibt der icu-Wert (Fallback, wenn die Routine ausfällt).
    Schritte: der höhere Wert – der heutige Tag ist morgens bei COROS erst angezählt.
    """
    for w in wellness:
        day = days.get(w.get("id", "")[:10])
        if not day:
            continue
        if day.get("asleep_min"):
            w["sleepSecs"] = day["asleep_min"] * 60
        if day.get("hrv"):
            w["hrv"] = day["hrv"]
        if day.get("rhr"):
            w["restingHR"] = day["rhr"]
        if day.get("steps"):
            w["steps"] = max(day["steps"], w.get("steps") or 0)
        w["coros"] = day
    return wellness


def coros_sleep_summary(night: dict | None) -> dict | None:
    """Detailzeile + Vorabend-Hinweis für die Schlaf-Karte (nur mit COROS-Nacht)."""
    if not night:
        return None
    bits = []
    if night.get("score"):
        bits.append(f"Score {night['score']}")
    if night.get("deep_pct") is not None:
        bits.append(f"Tief {night['deep_pct']} %")
    if night.get("rem_pct") is not None:
        bits.append(f"REM {night['rem_pct']} %")
    if night.get("awake_min") is not None:
        bits.append(f"{night['awake_min']} min wach")
    hint = None
    early, late = night.get("hrv_early"), night.get("hrv_late")
    if early and late and late - early >= 8:
        hint = f"HRV erste 2h {early} ms, danach {late} ms – Vorabend-Muster (spät, Essen, Alkohol?)"
    return {"detail": " · ".join(bits), "hint": hint, "in_bed_h": round(night.get("in_bed_min", 0) / 60, 1)}


def sync_status(today_row: dict | None) -> dict:
    """Haben COROS (Uhrdaten) bzw. intervals.icu (Gefühl) für heute schon geliefert?

    intervals zählt nur mit eingetragenem Gefühl – Uhrdaten synct COROS automatisch nach icu,
    die sagen nichts darüber, ob Stefan seine Werte schon eingetragen hat.
    """
    row = today_row or {}
    gefuehl = any(row.get(k) is not None for k in ("fatigue", "soreness", "stress", "injury"))
    return {"coros": bool((row.get("coros") or {}).get("hrv")),
            "icu": gefuehl}


def get_wellness(oldest: str, newest: str) -> list[dict]:
    """Fetch wellness data for date range."""
    return apply_coros(_api_get(f"/wellness?oldest={oldest}&newest={newest}"), load_coros())


def get_activities(oldest: str, newest: str) -> list[dict]:
    """Fetch activities for date range."""
    return _api_get(f"/activities?oldest={oldest}&newest={newest}")


def get_planned_tss_from_icu(week_start: str, week_end: str) -> dict:
    """Fetch planned TSS per day from intervals.icu planned events.

    Uses intervals.icu /events endpoint (category=WORKOUT) and reads
    icu_training_load – the load ICU calculates from the workout structure
    (NP-based for rides, pace-based for runs). load_target is only a manually
    set target and usually empty, so it is just the fallback.

    Returns {"total": int, "by_day": {"2026-05-25": 90, ...}}
    Falls back to {"total": 0, "by_day": {}} on error or no planned events.
    """
    try:
        events = _api_get(f"/events?oldest={week_start}&newest={week_end}&category=WORKOUT")
        if not isinstance(events, list):
            return {"total": 0, "by_day": {}}
        by_day: dict[str, int] = {}
        for ev in events:
            day = (ev.get("start_date_local") or "")[:10]
            if not day:
                continue
            tss = round(ev.get("icu_training_load") or ev.get("load_target") or 0)
            if tss > 0:
                by_day[day] = by_day.get(day, 0) + tss
        return {"total": sum(by_day.values()), "by_day": by_day}
    except Exception:
        return {"total": 0, "by_day": {}}


POWER_TARGETS = [
    (5, "5s"), (15, "15s"), (60, "1 min"), (180, "3 min"),
    (360, "6 min"), (600, "10 min"),
    (1200, "20 min"), (3600, "60 min"), (5400, "90 min"),
]

PACE_TARGETS = [
    (400,   "400 m"),
    (800,   "800 m"),
    (1500,  "1,5 km"),
    (1609,  "1 Meile"),
    (3000,  "3 km"),
    (5000,  "5 km"),
    (10000, "10 km"),
    (21097, "Halbmarathon"),
    (42195, "Marathon"),
]


def _fmt_time(secs: int) -> str:
    h, rem = divmod(int(secs), 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def _fmt_pace(secs: int, meters: int) -> str:
    pace_secs_km = secs / (meters / 1000)
    m, s = divmod(round(pace_secs_km), 60)
    return f"{m}:{s:02d}/km"


_MONTHS_DE = ["Jan","Feb","Mär","Apr","Mai","Jun","Jul","Aug","Sep","Okt","Nov","Dez"]

def _fmt_date(iso: str) -> str:
    try:
        d = date.fromisoformat(iso[:10])
        return f"{d.day}. {_MONTHS_DE[d.month - 1]} {str(d.year)[2:]}"
    except Exception:
        return ""


_activity_date_cache: dict[str, str] = {}

def _activity_date(activity_id: str) -> str:
    if not activity_id:
        return ""
    if activity_id not in _activity_date_cache:
        try:
            data = _api_get(f"/activities/{activity_id}")
            if isinstance(data, list):
                data = data[0] if data else {}
            _activity_date_cache[activity_id] = data.get("start_date_local", "")[:10]
        except Exception:
            _activity_date_cache[activity_id] = ""
    return _fmt_date(_activity_date_cache[activity_id])


def get_power_bests() -> list[dict]:
    """Fetch all-time power best efforts for target durations."""
    try:
        data = _api_get("/power-curves?type=Ride&curves=all")
        entries = data.get("list", [])
        curve = next((c for c in entries if c.get("id") == "all"), None)
        if not curve:
            curve = next((c for c in entries if c.get("id") == "1y"), None)
        if not curve:
            return []
        secs       = curve.get("secs", [])
        watts      = curve.get("watts", [])
        wkg        = curve.get("watts_per_kg", [])
        act_ids    = curve.get("activity_id", [])
        results = []
        for target_s, label in POWER_TARGETS:
            if target_s in secs:
                idx  = secs.index(target_s)
                w    = watts[idx] if idx < len(watts) else None
                w_kg = round(wkg[idx], 2) if wkg and idx < len(wkg) else None
                aid  = act_ids[idx] if idx < len(act_ids) else ""
                results.append({"label": label, "watts": w, "wkg": w_kg, "date": _activity_date(aid)})
            else:
                results.append({"label": label, "watts": None, "wkg": None, "date": ""})
        return results
    except Exception:
        return []


def get_zone_data() -> dict:
    """Static training zones for dashboard tiles. Values from athlete/profil.md (Sentiero FTP 310W seit 29.11.2026 · Lauf: Schwellenpace 6:28/km, LTHR 185 seit 20.09.2026)."""
    return {
        "ftp": 310,
        "schwelle_pace": "6:28/km",
        "lthr": 185,
        "rad": [
            {"label": "Z0 Recovery", "range": "0–160W",   "pct": "<52%",     "color": "#b6afa9", "text_class": "muted"},
            {"label": "Z1 Base",     "range": "161–192W", "pct": "52–62%",   "color": "#ff9366", "text_class": "normal"},
            {"label": "Z2 FatMax",   "range": "193–217W", "pct": "62–70%",   "color": "#f9752f", "text_class": "normal"},
            {"label": "Z3 Tempo",    "range": "218–288W", "pct": "70–93%",   "color": "#e05613", "text_class": "warm"},
            {"label": "Z4 FTP",      "range": "289–319W", "pct": "93–103%",  "color": "#bd400a", "text_class": "warm"},
            {"label": "Z5 VO2max",   "range": "320–428W", "pct": "103–138%", "color": "#992f07", "text_class": "hot"},
            {"label": "Z6 Anaerob",  "range": "429W+",    "pct": ">138%",    "color": "#742305", "text_class": "hot"},
        ],
        "lauf": [
            {"label": "Z1 Easy",     "pace": "7:25–8:40", "hf_pct": "≤165", "color": "#ff9366", "text_class": "normal"},
            {"label": "Z2 Aerob",    "pace": "6:55–7:25", "hf_pct": "166–174", "color": "#f9752f", "text_class": "normal"},
            {"label": "Z3 Schwelle", "pace": "6:10–6:40", "hf_pct": "175–189", "color": "#bd400a", "text_class": "warm"},
            {"label": "Z4 VO2max",   "pace": "5:25–6:10", "hf_pct": "≥190", "color": "#992f07", "text_class": "hot"},
        ],
    }


def get_pace_bests() -> list[dict]:
    """Fetch running pace best efforts for target distances. Returns [] on failure."""
    try:
        dist_param = ",".join(str(m) for m, _ in PACE_TARGETS)
        data = _api_get(f"/pace-curves?type=Run&curves=all&distances={dist_param}")
        curves = data.get("list", data if isinstance(data, list) else [])
        curve = (next((c for c in curves if c.get("id") == "all"), None)
                 or next((c for c in curves if c.get("id") == "1y"), None)
                 or (curves[0] if curves else None))
        if not curve:
            return []
        dist_list = curve.get("distance", curve.get("distances", curve.get("m", [])))
        secs_list = curve.get("values", curve.get("secs", []))
        act_ids   = curve.get("activity_id", [])
        results = []
        for target_m, label in PACE_TARGETS:
            idx = next((i for i, d in enumerate(dist_list) if abs(float(d) - target_m) < 1.0), None)
            if idx is not None and idx < len(secs_list):
                t   = secs_list[idx]
                aid = act_ids[idx] if idx < len(act_ids) else ""
                results.append({
                    "label": label,
                    "time":  _fmt_time(t) if t else None,
                    "pace":  _fmt_pace(t, target_m) if t else None,
                    "date":  _activity_date(aid),
                })
            else:
                results.append({"label": label, "time": None, "pace": None, "date": ""})
        if not any(r["time"] for r in results):
            return []
        return results
    except Exception:
        return []


DAY_ORDER = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def parse_kw_plan(kw: int) -> dict:
    """Parse planung/kw{kw}.md → {theme, sub, tss_plan, days: list[dict]}"""
    path = Path(f"planung/kw{kw}.md")
    if not path.exists():
        path = Path(f"planung/archiv/kw{kw}.md")  # fallback: bereits archiviert aber KW läuft noch
    if not path.exists():
        return {"theme": f"KW{kw}", "sub": "", "tss_plan": 0, "days": _empty_days()}

    text = path.read_text(encoding="utf-8")

    # Theme from heading: "# KW16 – Grundlagenblock Start" → "Grundlagenblock Start"
    m = re.search(r"^#\s+KW\d+\s+[-–]\s+(.+)$", text, re.MULTILINE)
    theme = m.group(1).strip() if m else f"KW{kw}"

    # Sub from "*Thema: ...*" line
    m_sub = re.search(r"^\*Thema:\s*(.+?)\*$", text, re.MULTILINE)
    sub = m_sub.group(1).strip() if m_sub else ""

    # Nur den ## Wochenplan Abschnitt parsen – Retro/Feedback-Sektionen ignorieren
    m_section = re.search(r"^##\s+Wochenplan\b", text, re.MULTILINE)
    section_text = text[m_section.start():] if m_section else text
    next_section = re.search(r"^##\s+\w", section_text[3:], re.MULTILINE)
    if next_section:
        section_text = section_text[: next_section.start() + 3]

    # Parse markdown table rows
    table_rows = re.findall(
        r"^\|\s*(Mo|Di|Mi|Do|Fr|Sa|So|\*\*Total\*\*)\s*\|(.+)$",
        section_text, re.MULTILINE
    )

    days = []
    tss_plan_total = 0

    for tag, rest in table_rows:
        if tag == "**Total**":
            m = re.search(r"\*\*~?(\d+)\*\*", rest)
            if m:
                tss_plan_total = int(m.group(1))
            continue

        cols = [c.strip() for c in rest.split("|")]
        workout = cols[0] if len(cols) > 0 else ""
        # Detect column layout: new format has TSS at cols[1] ("~37", "85", "–"),
        # old format had an extra Datei column (e.g. "LIT-2h.zwo") at cols[1].
        _c1 = cols[1] if len(cols) > 1 else "–"
        _new_fmt = bool(re.match(r'^~?\d+$|^[–-]$', _c1))
        tss_soll_raw = _c1 if _new_fmt else (cols[2] if len(cols) > 2 else "–")
        status = (cols[3] if len(cols) > 3 else "–") if _new_fmt else (cols[4] if len(cols) > 4 else "–")

        tss_plan = 0
        m = re.search(r"(\d+)", tss_soll_raw)
        if m:
            tss_plan = int(m.group(1))

        is_run   = "🏃" in workout or "lauf" in workout.lower()
        # Kombi-Tage ("🚴 LIT-1h + 💪 Kraft A") sind Ausdauer-Tage: die Rolle bzw.
        # der Lauf ist die Haupteinheit, die Kraft läuft nebenher. Nur ein reiner
        # Kraft-Tag zählt als Kraft-Tag (Hantel-Icon + Kraft-Matching).
        _has_ausdauer = "🚴" in workout or is_run
        is_kraft = ("💪" in workout or workout.strip().lower().startswith("kraft")) and not _has_ausdauer
        # "Ruhetag / Heimfahrt", "🚶 Ruhetag / Spaziergang", "Ruhetag (JGA)" … are rest days too
        is_rest  = workout.strip() in ("–", "") or bool(re.match(r"^\W*ruhetag", workout.strip(), re.I))

        # Strip emoji prefix
        workout_clean = re.sub(r"^[🚴🏃💪🧘]\s*", "", workout).strip()

        days.append({
            "tag":      tag,
            "workout":  workout_clean,
            "tss_plan": tss_plan,
            "status":   status,
            "rest":     is_rest,
            "is_run":   is_run,
            "is_kraft": is_kraft,
            "kern":     "🎯 Kern" in rest,
        })

    # Ensure all 7 days present
    present = {d["tag"] for d in days}
    for t in DAY_ORDER:
        if t not in present:
            days.append({"tag": t, "workout": "", "tss_plan": 0, "status": "–", "rest": False,
                         "is_run": False, "is_kraft": False, "kern": False})
    days.sort(key=lambda d: DAY_ORDER.index(d["tag"]))

    return {"theme": theme, "sub": sub, "tss_plan": tss_plan_total, "days": days}


def planned_week(kw: int, monday: date) -> dict:
    """parse_kw_plan + Soll-TSS aus intervals.icu.

    Sobald ein Tag ein geplantes Workout in intervals.icu hat, gilt dessen
    berechnete Load als Soll – die TSS-Spalte in kw*.md ist beim Planen nur
    geschätzt. Tage ohne ICU-Workout (Kraft, Stubs) behalten die Schätzung.
    Das Wochen-Soll ist dann die Summe der Tage; ohne ICU-Workouts bleibt
    es beim Total aus kw*.md.
    """
    plan = parse_kw_plan(kw)
    sunday = monday + timedelta(days=6)
    icu_plan = get_planned_tss_from_icu(monday.isoformat(), sunday.isoformat())
    if icu_plan["total"] > 0:
        for d in plan["days"]:
            day_date = (monday + timedelta(days=DAY_ORDER.index(d["tag"]))).isoformat()
            icu_tss = icu_plan["by_day"].get(day_date, 0)
            if icu_tss > 0:
                d["tss_plan"] = icu_tss
        plan["tss_plan"] = sum(d["tss_plan"] for d in plan["days"])
    return plan


def _empty_days() -> list:
    return [{"tag": t, "workout": "", "tss_plan": 0, "status": "–",
             "rest": t == "Mi", "is_run": False, "is_kraft": False, "kern": False} for t in DAY_ORDER]


# ── Activity Matching & Data Building ────────────────────────────────────────

SPORT_TYPE_MAP = {
    "Ride": "ride", "VirtualRide": "ride", "GravelRide": "ride",
    "Run":  "run",  "TrailRun": "run",
    "WeightTraining": "strength", "Workout": "strength",
}


def _plan_sport(day: dict) -> str:
    """Return expected sport type string for a plan day."""
    if day.get("is_run"):
        return "run"
    if day.get("is_kraft"):
        return "strength"
    return "ride"


def match_activities(activities: list, plan_days: list, monday: date) -> dict:
    """Match activities to plan days by date and sport type.

    Returns {tag: {primary, bonus, tss_ist, done}} where:
      primary: {name, tss} of the activity matching the plan sport, or None
      bonus:   [{name, tss}, ...] for all other activities on that day
      tss_ist: total TSS (primary + all bonus)
      done:    True when primary activity was completed
    """
    date_to_tag = {
        (monday + timedelta(days=i)).isoformat(): DAY_ORDER[i]
        for i in range(7)
    }
    plan_by_tag = {d["tag"]: d for d in plan_days}

    matched = {
        d["tag"]: {"primary": None, "bonus": [], "tss_ist": 0, "done": False}
        for d in plan_days
    }

    for act in sorted(activities, key=lambda a: a.get("start_date_local", "")):
        act_date = act.get("start_date_local", "")[:10]
        tag = date_to_tag.get(act_date)
        if not tag:
            continue
        tss = act.get("icu_training_load") or 0
        matched[tag]["tss_ist"] += tss

        plan_day = plan_by_tag[tag]
        act_sport = SPORT_TYPE_MAP.get(act.get("type", ""))

        act_name = act.get("name") or ""
        act_type = act.get("type")

        if (
            not plan_day["rest"]
            and act_sport == _plan_sport(plan_day)
            and matched[tag]["primary"] is None
        ):
            matched[tag]["primary"] = {"name": act_name, "tss": tss, "rpe": act.get("icu_rpe")}
            matched[tag]["done"] = True
        elif not act_type and not act_name and not plan_day["rest"] and matched[tag]["primary"] is None:
            # Ghost entry: intervals.icu returns a date-only placeholder (type=None,
            # name="") for activities that synced via TP Virtual or similar platforms.
            # The actual data exists in intervals.icu but not in this API field.
            # Mark day as done and use tss_plan as displayed TSS.
            plan_tss = plan_day.get("tss_plan", 0)
            matched[tag]["primary"] = {"name": plan_day["workout"], "tss": plan_tss, "rpe": None}
            matched[tag]["tss_ist"] = plan_tss
            matched[tag]["done"] = True
        elif act_type:
            matched[tag]["bonus"].append({"name": act_name, "tss": tss, "sport": act_sport})

    # Fallback: promote highest-TSS bonus to primary on non-rest days with no match.
    # Only promote when sports match — sport mismatch stays in bonus so the
    # template renders it as an orange "+" entry below the (missed) plan workout.
    for tag, m in matched.items():
        plan_day = plan_by_tag[tag]
        if not plan_day["rest"] and m["primary"] is None and m["bonus"]:
            best = max(m["bonus"], key=lambda b: b["tss"])
            if best.get("sport") == _plan_sport(plan_day):
                m["primary"] = best
                m["bonus"] = [b for b in m["bonus"] if b is not best]
                m["done"] = True

    return matched


def build_day_rows(plan_days: list, matched: dict) -> list:
    """Merge plan + matched activity data into display rows."""
    rows = []
    for day in plan_days:
        tag = day["tag"]
        m = matched.get(tag, {"primary": None, "bonus": [], "tss_ist": 0, "done": False})
        done = m["done"]
        rest = day["rest"]

        if rest:
            dot = "dot-rest"
        elif day["is_run"]:
            dot = "dot-run"
        elif day.get("is_kraft"):
            dot = "dot-planned"
        elif "KA" in day["workout"] or "55rpm" in day["workout"].lower():
            dot = "dot-ka"
        elif any(k in day["workout"] for k in ["SwSp", "HIT", "EB", "Schlüssel"]):
            dot = "dot-key"
        else:
            dot = "dot-planned"

        missed = not rest and not done and _is_past(tag)
        if missed:
            row_class = "day-missed"
        elif done and not rest:
            row_class = "day-done"
        else:
            row_class = ""

        primary = m.get("primary")
        bonus   = m.get("bonus", [])
        tss_primary = primary["tss"] if primary else 0
        tss_bonus   = sum(b["tss"] for b in bonus)

        rows.append({
            "tag":              tag,
            "workout":          day["workout"],
            "tss_plan":         day["tss_plan"],
            "tss_ist":          m["tss_ist"],
            "tss_primary":      tss_primary,
            "tss_bonus":        tss_bonus,
            "done":             done,
            "rest":             rest,
            "missed":           missed,
            "is_run":           day["is_run"],
            "is_kraft":         day.get("is_kraft", False),
            "kern":             day.get("kern", False),
            "dot_class":        dot,
            "row_class":        row_class,
            "activity_name":    primary["name"] if primary else "",
            "bonus_activities": bonus,
            "rpe":              primary.get("rpe") if primary else None,
        })
    return rows


def sick_notice_for(plan_days: list, kw: int) -> str:
    """Krank-Hinweis nur, wenn kw*.md einen Tag ausdrücklich mit 🤒 markiert.

    Verpasste Einheiten allein heißen nicht krank – das wird nicht geraten.
    """
    if any("🤒" in d.get("status", "") for d in plan_days):
        return f"Krank – Details in kw{kw}.md"
    return ""


def _is_past(tag: str) -> bool:
    today_tag = DAY_ORDER[date.today().weekday()]
    return DAY_ORDER.index(tag) < DAY_ORDER.index(today_tag)


# ── Saisonphasen ──────────────────────────────────────────────────────────────
# Die laufende Saison wird aus planung/periodisierung.md gelesen, damit Plan und
# Dashboard nicht auseinanderlaufen – genau das war der Grund, warum der Hinweis
# "Langfristplanung steht aus" vier Wochen zu lang stehenblieb.
#
# Abgeschlossene Saisons stehen als eingefrorene Historie hier: sie aendern sich
# nicht mehr, und die Rueckschau (TSS-Chart, Saisonleiste) braucht ihre Labels.

PERIODISIERUNG_PATH = Path("planung/periodisierung.md")

SEASON_PHASES_ARCHIV: list[dict] = [
    {"name": "🚴 Radsaison",   "year": 2026, "start_kw": 14, "end_kw": 26},
    {"name": "Verletzung",     "year": 2026, "start_kw": 27, "end_kw": 29},
    {"name": "Wiedereinstieg", "year": 2026, "start_kw": 30, "end_kw": 30},
    {"name": "Lauf-Block",     "year": 2026, "start_kw": 31, "end_kw": 33},
    {"name": "Zwangspause",    "year": 2026, "start_kw": 34, "end_kw": 35},
    {"name": "Wiederaufbau",   "year": 2026, "start_kw": 36, "end_kw": 36},
    {"name": "Renntempo",      "year": 2026, "start_kw": 37, "end_kw": 37},
    {"name": "🏁 Seelauf",     "year": 2026, "start_kw": 38, "end_kw": 38},
    {"name": "Erholung",       "year": 2026, "start_kw": 39, "end_kw": 39},
]

# Kuerzel + Farbe fuer die Historie; die laufende Saison leitet beides aus dem
# Plan ab (siehe _phase_style).
PHASE_ABBREV: dict[str, tuple[str, str]] = {
    "🚴 Radsaison":        ("Rad",    "#d1450f"),
    "Verletzung":          ("Pause",  "#8b837e"),
    "Wiedereinstieg":      ("Reha",   "#8b837e"),
    "Lauf-Block":          ("Lauf",   "#d1450f"),
    "Zwangspause":         ("Pause",  "#8b837e"),
    "Wiederaufbau":        ("Aufbau", "#d1450f"),
    "Renntempo":           ("Tempo",  "#992f07"),
    "🏁 Seelauf":          ("Race",   "#992f07"),
    "Erholung":            ("Erhol.", "#8b837e"),
}
def _iso_range(year: int, start_kw: int, end_kw: int) -> tuple[date, date]:
    """Montag der ersten bis Sonntag der letzten Kalenderwoche."""
    return (date.fromisocalendar(year, start_kw, 1),
            date.fromisocalendar(year, end_kw, 7))


def _phase_style(name: str, fokus: str) -> tuple[str, str]:
    """Kuerzel und Farbe aus dem Plan ableiten statt sie zu pflegen.

    "Block 1 · Schwelle" → "Schwelle": das Praefix nummeriert nur, der Fokus
    dahinter ist die Information. Farbe folgt der Zonen-Rampe: Tests und
    Benchmarks dunkel, Entlastung neutral, Belastung auf der Marke.
    """
    short = name.split("·", 1)[1].strip() if "·" in name else name.strip()
    low   = name.lower()
    if low.startswith(("entlastung", "übergang", "uebergang")):
        return short, "#8b837e"
    if "🔬" in fokus or "🏁" in fokus:
        return short, "#992f07"
    return short, "#d1450f"


_KW_CELL = re.compile(
    r"KW\s*(?P<a>\d{1,2})(?:/(?P<ay>\d{2}))?"
    r"(?:\s*[–—-]\s*(?:KW\s*)?(?P<b>\d{1,2})(?:/(?P<by>\d{2}))?)?"
)
_GUELTIG = re.compile(r"KW\s*(\d{1,2})\s+(\d{4})\s*[–—-]\s*KW\s*(\d{1,2})\s+(\d{4})")


def parse_periodisierung(path: Path = PERIODISIERUNG_PATH) -> list[dict]:
    """Phasentabelle aus dem Saisonplan lesen.

    Erwartet die Gueltigkeitszeile ("Gültig: KW40 2026 – KW09 2027") und den
    Abschnitt "## Phasenübersicht" mit den Spalten Phase | KW | Zeitraum |
    Fokus. Faellt die Datei aus oder passt das Format nicht, liefert die
    Funktion eine leere Liste – das Dashboard zeigt dann einen Hinweis statt
    stillschweigend falscher Phasen.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []

    g = _GUELTIG.search(text)
    if not g:
        return []
    first_kw, first_year = int(g.group(1)), int(g.group(2))

    lines = text.split("\n")
    try:
        start = next(i for i, ln in enumerate(lines)
                     if ln.strip().startswith("## ") and "Phasen" in ln)
    except StopIteration:
        return []

    phases: list[dict] = []
    for ln in lines[start + 1:]:
        if ln.strip().startswith("## "):
            break
        if not ln.strip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0].lower().startswith(("phase", "---", ":--")):
            continue
        if set(cells[0]) <= set("-: "):
            continue

        m = _KW_CELL.search(cells[1])
        if not m:
            continue
        name  = cells[0].replace("**", "").strip()
        fokus = cells[3]

        def _year(kw: int, explicit: str | None) -> int:
            if explicit:
                return 2000 + int(explicit)
            # Wochen vor dem Saisonstart liegen im Folgejahr (Winter laeuft
            # ueber den Jahreswechsel).
            return first_year if kw >= first_kw else first_year + 1

        a  = int(m.group("a"))
        b  = int(m.group("b")) if m.group("b") else a
        ya = _year(a, m.group("ay"))
        yb = _year(b, m.group("by"))
        try:
            start_d = date.fromisocalendar(ya, a, 1)
            end_d   = date.fromisocalendar(yb, b, 7)
        except ValueError:
            continue

        short, color = _phase_style(name, fokus)
        phases.append({
            "name": name, "short": short, "color": color,
            "split": cells[5] if len(cells) > 5 else "",
            "kw": cells[1].replace(" ", ""),
            "start": start_d, "end": end_d,
        })
    return phases


def _archiv_phases() -> list[dict]:
    """Abgeschlossene Saisons im selben Format wie der geparste Plan."""
    out = []
    for p in SEASON_PHASES_ARCHIV:
        start_d, end_d = _iso_range(p["year"], p["start_kw"], p["end_kw"])
        short, color = PHASE_ABBREV.get(p["name"], (p["name"], "#8b837e"))
        out.append({"name": p["name"], "short": short, "color": color,
                    "kw": f"KW{p['start_kw']}" if p["start_kw"] == p["end_kw"]
                          else f"KW{p['start_kw']}–{p['end_kw']}",
                    "start": start_d, "end": end_d})
    return out


SEASON_PLAN   = parse_periodisierung()
SEASON_PHASES = _archiv_phases() + SEASON_PLAN


def phase_for_date(d: date) -> dict | None:
    return next((p for p in SEASON_PHASES if p["start"] <= d <= p["end"]), None)


def plan_horizon_note(today: date) -> str:
    """Hinweis unter der Saisonleiste – nur wenn die Planung wirklich ausläuft."""
    if not SEASON_PLAN:
        return ("Saisonplan nicht lesbar – planung/periodisierung.md fehlt "
                "oder die Phasentabelle hat ein anderes Format.")
    last = SEASON_PLAN[-1]
    if today > last["end"]:
        return (f"Saisonplan ist am {last['end']:%d.%m.} ausgelaufen – "
                "Anschlussplan steht aus.")
    if (last["end"] - today).days <= 28:
        return (f"Saisonplan endet am {last['end']:%d.%m.} "
                f"({last['name']}) – Anschlussplan steht aus.")
    return ""



def build_phase_weeks(monday: date, span: int = 2) -> list[dict]:
    """Saisonverlauf-Kacheln: aktuelle KW ± span (Default 2 → 5 Kacheln).

    Zeigt bewusst nur das nahe Umfeld statt des ganzen Saisonbogens – bei einer
    Saison ueber 24 Wochen waeren die Kacheln sonst unlesbar schmal.
    """
    tiles = []
    for offset in range(-span, span + 1):
        wk_monday = monday + timedelta(weeks=offset)
        wk        = wk_monday.isocalendar()[1]
        phase     = phase_for_date(wk_monday)
        if offset == 0:
            state = "active"
        elif offset < 0:
            state = "done"
        else:
            # Ohne Phase im Plan bleibt die Kachel offen – das ist dann echt,
            # nicht per Hand gesetzt.
            state = "upcoming" if phase else "open"
        tiles.append({"name": phase["short"] if phase else "offen",
                      "kw": f"KW{wk}", "state": state})
    return tiles


def week_numbers_from(monday: date, count: int) -> list[int]:
    """ISO-KW-Nummern von `monday` an fuer `count` Wochen – laeuft korrekt ueber KW53 ins neue Jahr."""
    return [(monday + timedelta(weeks=i)).isocalendar()[1] for i in range(count)]


def _phase_for_kw(kw: int, year: int | None = None) -> tuple[str, str]:
    """Kuerzel + Farbe fuer eine Kalenderwoche (Default: laufendes ISO-Jahr)."""
    year = year or date.today().isocalendar()[0]
    try:
        monday = date.fromisocalendar(year, kw, 1)
    except ValueError:
        return ("–", "#8b837e")
    phase = phase_for_date(monday)
    if phase is None:
        return ("–", "#8b837e")
    return (phase["short"], phase["color"])


def calc_compliance(weeks: list[dict]) -> int:
    """Percentage of completed weeks where tss_ist >= 75% of tss_plan. Ignores weeks with tss_plan <= 50."""
    completed = [
        w for w in weeks
        if not w["is_current"] and not w["is_future"] and w["tss_plan"] > 50
    ]
    if not completed:
        return 0
    ok = sum(1 for w in completed if w["tss_ist"] >= 0.75 * w["tss_plan"])
    return round(ok / len(completed) * 100)


# Event-Kacheln oben im Dashboard. Ein Event mit "done": True ist abgehakt und
# wird nicht mehr angezeigt. Sobald Stefan ein neues Ziel nennt: Eintrag hier
# ergänzen (ohne "done") – die Kachel erscheint dann automatisch wieder.
RACE_EVENTS = [
    {
        "id":     "radrace",
        "done":   True,
        "name":   "RadRace 120",
        "flag":   "🏁",
        "date":   date(2026, 6, 13),
        "detail": "13.–14. Juni · KW24 · Zeitfahren + 127 km · 2.300 Hm",
        "kw":     24,
        "color":  None,
    },
    {
        "id":     "rosenheimer",
        "done":   True,
        "name":   "Rosenheimer Radmarathon",
        "flag":   "🗺️",
        "date":   date(2026, 6, 28),
        "detail": "28. Juni · Tour V · 197 km · 3.550 Hm · KW26",
        "kw":     26,
        "color":  None,
    },
    {
        "id":     "seelauf",
        "done":   True,
        "name":   "Karlsfelder Seelauf",
        "flag":   "🏃",
        "date":   date(2026, 9, 20),
        "detail": "20. Sep · 10 km · KW38 · max. Pace",
        "kw":     38,
        "color":  "#d1450f",
    },
    {
        "id":     "wfl2027",
        "name":   "Wings for Life World Run",
        "flag":   "🏃",
        "date":   date(2027, 5, 9),
        "detail": "So 9. Mai 2027 · KW18 · München · Catcher Car",
        "kw":     18,
        "color":  "#d1450f",
    },
    {
        "id":     "etape2027",
        "name":   "L'Étape du Tour",
        "flag":   "🏔️",
        "date":   date(2027, 7, 11),
        "detail": "So 11. Juli 2027 · KW27 · Cluses → Les Saisies · 154 km · 4.850 Hm",
        "kw":     27,
        "color":  None,
        # Höhenprofil (km, m) – Stützpunkte aus dem offiziellen Profilbild, nur Optik
        "profile": [(0, 506), (19.5, 1618), (31, 1003), (37, 1040), (44, 1477),
                    (55.5, 656), (63, 790), (71, 532), (80, 422), (89, 853),
                    (95, 560), (103.5, 726), (117, 1748), (121.5, 1605),
                    (134, 761), (138, 711), (150, 1723), (154, 1650)],
    },
]


def _profile_path(points, w: int = 240, h: int = 48) -> str:
    """SVG-Pfad (gefüllte Fläche) eines Höhenprofils in einer w×h-Box.
    Höchster Punkt oben (y=0), tiefster bei 80 % der Höhe."""
    km_max = points[-1][0]
    lo = min(e for _, e in points)
    hi = max(e for _, e in points)
    span = (hi - lo) or 1

    def fmt(v):
        return f"{v:.1f}".rstrip("0").rstrip(".")

    line = " ".join(
        f"L{fmt(km / km_max * w)},{fmt((hi - e) / span * h * 0.8)}" for km, e in points
    )
    return f"M0,{h} {line} L{w},{h} Z"


def _build_countdown(today: date) -> dict:
    """Return {mains[], secondary[]} with only future events (date >= today), sorted by date.
    Die zwei nächsten Events teilen sich den Header 50/50 (Stefan, 3.11.2026), weitere als schmale Kacheln."""
    future = []
    for ev in RACE_EVENTS:
        if ev.get("done"):
            continue
        if ev["date"] >= today:
            e = dict(ev)
            e.setdefault("raceplan", None)
            e["profile_path"] = _profile_path(ev["profile"]) if ev.get("profile") else None
            # nur die Kammlinie: Fläche ohne Boden- und Seitenkanten
            e["profile_line"] = ("M" + e["profile_path"].split(" ", 1)[1][1:].rsplit(" L", 1)[0]
                                 if e["profile_path"] else None)
            e["days_until"] = (ev["date"] - today).days
            e["weeks_until"] = e["days_until"] // 7
            e["date_iso"]    = ev["date"].isoformat()
            future.append(e)
    future.sort(key=lambda e: e["date"])
    return {"mains": future[:2], "secondary": future[2:]}


MONTH_DE = ["", "Jan", "Feb", "Mär", "Apr", "Mai", "Jun",
            "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]

# ── Context builder ───────────────────────────────────────────────────────────

def build_context(kw: int, monday: date, sunday: date) -> dict:
    wellness   = get_wellness((monday - timedelta(7)).isoformat(), sunday.isoformat())
    activities = get_activities(monday.isoformat(), sunday.isoformat())

    # 30-day HRV baseline for accurate normal range (Coros/RMSSD science)
    today_iso   = date.today().isoformat()
    # Readiness braucht 30 Tage Baseline VOR jedem der 7 Sparkline-Tage
    wellness_hist = get_wellness((date.today() - timedelta(READINESS_BASELINE_DAYS + 7)).isoformat(), today_iso)
    wellness_30   = [w for w in wellness_hist if w.get("id", "") >= (date.today() - timedelta(30)).isoformat()] or wellness_hist
    hrv_30_vals = [w.get("hrv") for w in wellness_30 if w.get("hrv")]
    hrv_mean    = sum(hrv_30_vals) / len(hrv_30_vals) if hrv_30_vals else 40.0
    hrv_std     = (sum((v - hrv_mean) ** 2 for v in hrv_30_vals) / len(hrv_30_vals)) ** 0.5 if len(hrv_30_vals) > 1 else 5.0
    hrv_low     = round(hrv_mean - hrv_std)
    hrv_high    = round(hrv_mean + hrv_std)

    today_w            = next((w for w in reversed(wellness) if w.get("id", "") <= today_iso and (w.get("ctl") or w.get("hrv"))), wellness[-1] if wellness else {})
    biometrics_pending = not bool(today_w.get("hrv"))
    hrv     = today_w.get("hrv") or 0
    sleep_s = today_w.get("sleepSecs") or 0
    ctl     = today_w.get("ctl") or 0
    atl     = today_w.get("atl") or 0
    tsb     = round(ctl - atl, 1)
    rhr     = today_w.get("restingHR") or 0

    hrv_status, hrv_status_color = hrv_status_label(hrv, hrv_mean, hrv_std)

    readiness     = readiness_breakdown(wellness_hist)
    r_sub         = _readiness_sub(rhr, hrv, hrv_mean, wellness)
    sub_result    = calc_subjective(wellness_hist[-1:])
    score_obj     = readiness["score_obj"]
    score_sub     = readiness["score_sub"]
    verletzung_flag = sub_result["verletzung_flag"] if sub_result else None
    r_score_combined = readiness["score"]
    if readiness["flag"]:
        r_sub = f"⚠️ {readiness['flag']} · {r_sub}"

    r_color = readiness_color(r_score_combined)
    r_label = readiness_label(r_score_combined)

    # Build subjective bar data for template
    def _bar(komp):
        if komp is None:
            return None
        pct = round(komp["punkte"] / komp["max"] * 100) if komp["max"] else 0
        color = STATUS_MARK[_status_key(pct, 75, 50)]
        return {"detail": komp["detail"], "pct": pct, "color": color}

    subjektiv_bars = None
    if sub_result:
        k = sub_result["komponenten"]
        subjektiv_bars = {
            "ermuedung":   _bar(k.get("ermuedung")),
            "muskelkater": _bar(k.get("muskelkater")),
            "stress":      _bar(k.get("stress")),
            "verletzung":  _bar(k.get("verletzung")),
        }

    if biometrics_pending:
        r_score_combined = 0  # Ring zeigt leer; Template zeigt "–"
        r_color = "var(--muted)"

    ctl_offset    = calc_ring_offset(ctl, 90, CIRC_OUTER)
    atl_offset    = calc_ring_offset(atl, 60, CIRC_INNER)
    r_offset      = calc_ring_offset(r_score_combined, 100, CIRC_OUTER)
    _countdown = _build_countdown(date.today())

    # Fortschritt innerhalb des Saisonplans, nicht ab einer festen Startwoche
    if SEASON_PLAN:
        _plan_start  = SEASON_PLAN[0]["start"]
        _plan_end    = SEASON_PLAN[-1]["end"]
        season_total = max(1, ((_plan_end - _plan_start).days + 1) // 7)
        season_pos   = max(0, min(season_total,
                                  ((monday - _plan_start).days // 7) + 1))
    else:
        season_pos, season_total = 0, 1
    season_offset = calc_ring_offset(season_pos, season_total, CIRC_OUTER)

    current_phase = phase_for_date(monday) or (SEASON_PLAN[0] if SEASON_PLAN else
                                               {"name": "–", "kw": "–"})
    next_phase_obj = next((p for p in SEASON_PLAN if p["start"] > monday), None)
    next_phase = (f"{next_phase_obj['name']} ab {next_phase_obj['kw']}"
                  if next_phase_obj else "")

    phases = build_phase_weeks(monday)
    phase_bar_label = f"Saisonverlauf · {phases[0]['kw']}–{phases[-1]['kw']}"

    plan    = planned_week(kw, monday)

    matched = match_activities(activities, plan["days"], monday)
    days    = build_day_rows(plan["days"], matched)
    tss_ist = sum(d["tss_ist"] for d in days)

    tss_plan_week = plan["tss_plan"]
    tss_compliance_pct = round(tss_ist / tss_plan_week * 100) if tss_plan_week > 0 else 0
    tss_compliance_offset = calc_ring_offset(tss_compliance_pct, 100, CIRC_OUTER)
    tss_compliance_color = ("var(--brand)" if tss_compliance_pct >= 80
                            else "var(--yellow)" if tss_compliance_pct >= 40
                            else "var(--accent)")

    sick_notice = sick_notice_for(plan["days"], kw)

    def bar_color(pct: int) -> str:
        return "var(--green-mark)" if pct >= 75 else "var(--yellow-mark)" if pct >= 50 else "var(--red-mark)"

    hrv_pct   = min(round(hrv / hrv_mean * 100), 100) if hrv_mean else 0
    sleep_h   = sleep_s / 3600 if sleep_s else 0
    sleep_pct = min(round(sleep_h / 8 * 100), 100)
    sleep_coros = coros_sleep_summary(today_w.get("coros"))
    sources     = sync_status(next((w for w in wellness_hist if w.get("id", "")[:10] == today_iso), None))
    tsb_pct   = min(max(round((tsb + 30) / 60 * 100), 0), 100)
    rhr_base  = 50
    pulse_pct = max(0, min(100, round((1 - (rhr - rhr_base) / 20) * 100)))

    # Gleiche Formel wie der Tages-Score, jeder Tag mit seiner eigenen Historie
    sparkline = []
    for i in range(max(0, len(wellness_hist) - 7), len(wellness_hist)):
        pct = calc_readiness(wellness_hist[:i + 1])
        sparkline.append({"pct": pct, "color": readiness_mark_color(pct)})

    polar_acts = get_activities(
        (date.today() - timedelta(7)).isoformat(),
        date.today().isoformat()
    )
    polar = _calc_polarisation(polar_acts)

    # 8-week polarisation for donut chart
    polar_8w_acts = get_activities(
        (date.today() - timedelta(56)).isoformat(),
        date.today().isoformat()
    )
    polar_8w = _calc_polarisation(polar_8w_acts)
    polar_donut_svg = _polar_donut_svg(polar_8w)

    # M2: ATL Ramprate (from wellness_30 ATL history)
    ramprate = calc_ramprate(wellness_30)
    ramprate_color = ("var(--accent)"  if ramprate > 10
                      else "var(--yellow)" if ramprate > 7
                      else "var(--green)"  if ramprate >= 0
                      else "var(--blue)")
    ramprate_icon = "⚠️" if ramprate > 7 else ("🔴" if ramprate > 10 else "")

    outlook = []
    for i, wk in enumerate(week_numbers_from(monday, 4)):
        p = parse_kw_plan(wk)
        outlook.append({
            "kw":          wk,
            "theme":       p["theme"],
            "sub":         p["sub"],
            "tss_plan":    p["tss_plan"],
            "tss_ist":     tss_ist if i == 0 else 0,
            "key_workouts": _key_workouts(p["days"]),
        })

    kw_dates = (
        f"{monday.day}.–{sunday.day}. {MONTH_DE[monday.month]} {monday.year}"
        if monday.month == sunday.month
        else f"{monday.day}. {MONTH_DE[monday.month]}–{sunday.day}. {MONTH_DE[sunday.month]} {monday.year}"
    )

    fitness_chart = get_fitness_chart(kw, monday)
    sleep_history = get_sleep_history(days=30)
    steps_history = get_steps_history(days=30)
    tss_weeks, tss_summary = get_tss_overview_history(current_kw=kw, num_weeks=8)
    ftp_history = get_ftp_history()

    return {
        "kw": kw, "kw_dates": kw_dates,
        "phase_name": current_phase["name"], "next_phase": next_phase,
        "phases": phases,
        "phase_bar_label": phase_bar_label,
        "phase_bar_note": plan_horizon_note(date.today()),
        "season_kw_current": season_pos, "season_kw_total": season_total,
        "season_offset": season_offset,
        "tss_compliance_pct": tss_compliance_pct,
        "tss_compliance_offset": tss_compliance_offset,
        "tss_compliance_color": tss_compliance_color,
        "readiness_score": r_score_combined, "readiness_offset": r_offset,
        "readiness_color": r_color, "readiness_label": r_label, "readiness_sub": r_sub,
        "score_obj": score_obj,
        "score_sub": score_sub,
        "verletzung_flag": verletzung_flag,
        "subjektiv_bars": subjektiv_bars,
        "has_subjektiv": subjektiv_bars is not None,
        "ctl": round(ctl, 1), "atl": round(atl, 1),
        "tsb_display": f"+{round(tsb):.0f}" if tsb >= 0 else f"{round(tsb):.0f}",
        "tsb_color": fmt_tsb_color(tsb),
        "ctl_offset": ctl_offset, "atl_offset": atl_offset,
        "tss_ist": tss_ist, "tss_plan": tss_plan_week,
        "sick_notice": sick_notice, "days": days,
        "hrv_val": f"{round(hrv)} ms", "hrv_status": hrv_status, "hrv_status_color": hrv_status_color,
        "hrv_range": f"{hrv_low}–{hrv_high}", "hrv_30d_avg": round(hrv_mean),
        "hrv_pct": hrv_pct, "hrv_color": bar_color(hrv_pct),
        "sleep_pct": sleep_pct, "sleep_val": f"{sleep_h:.1f}h", "sleep_color": bar_color(sleep_pct),
        "tsb_bar_pct": tsb_pct, "tsb_bar_val": f"{tsb:+.0f}", "tsb_bar_color": bar_color(tsb_pct),
        "pulse_pct": pulse_pct, "pulse_val": f"{round(rhr)} bpm", "pulse_color": bar_color(pulse_pct),
        "sparkline": sparkline,
        "polar_z12_pct": polar["z12"], "polar_z3_pct": polar["z3"],
        "polar_z5_pct": polar["z5"], "polar_z67_pct": polar["z67"],
        "polar_pi": polar["pi"], "polar_ok": polar["ok"],
        "polar_no_data": polar["no_data"],
        "biometrics_pending": biometrics_pending,
        "outlook": outlook,
        "zone_data": get_zone_data(),
        "power_bests": get_power_bests(),
        "pace_bests": get_pace_bests(),
        "fitness_chart": fitness_chart,
        "sleep_history": sleep_history,
        "sleep_coros": sleep_coros,
        "sources": sources,
        "steps_history": steps_history,
        "tss_weeks": tss_weeks,
        "tss_summary": tss_summary,
        "polar_8w": polar_8w,
        "split_soll": (current_phase.get("split") or "").replace(":", " : "),
        "run_build": get_run_build(),
        "hf160": get_hf160_trend(),
        "polar_donut_svg": polar_donut_svg,
        "ftp_history": ftp_history,
        "ramprate":        ramprate,
        "ramprate_color":  ramprate_color,
        "ramprate_icon":   ramprate_icon,
        "countdown_mains":     _countdown["mains"],
        "countdown_secondary": _countdown["secondary"],

    }

def _readiness_sub(rhr: float, hrv: float, hrv_avg: float, wellness: list) -> str:
    trend = ""
    if len(wellness) >= 2:
        prev_hrv = wellness[-2].get("hrv") or hrv
        diff = hrv - prev_hrv
        trend = " · Trend: ↑" if diff > 2 else " · Trend: ↓" if diff < -2 else ""
    rhr_note = " · Puls erhöht" if rhr > 55 else ""
    return f"HRV {'über' if hrv > hrv_avg else 'unter'} Schnitt{rhr_note}{trend}"

def _polar_donut_svg(polar: dict, size: int = 120) -> str:
    """Generate inline SVG donut for 8-week polarisation card."""
    if polar.get("no_data"):
        return ""
    cx = cy = size // 2
    r = size // 2 - 14
    circ = 2 * math.pi * r
    start = -circ * 0.25  # begin at 12 o'clock

    lit_arc  = polar["z12"] / 100 * circ
    grau_arc = polar["z3"]  / 100 * circ
    mit_arc  = polar["z5"]  / 100 * circ
    hit_arc  = polar["z67"] / 100 * circ
    grau_off = -(circ * 0.25 + lit_arc)
    mit_off  = -(circ * 0.25 + lit_arc + grau_arc)
    hit_off  = -(circ * 0.25 + lit_arc + grau_arc + mit_arc)

    def arc(color: str, arc_len: float, offset: float) -> str:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" '
                f'stroke-width="20" stroke-dasharray="{arc_len:.1f} {circ:.1f}" '
                f'stroke-dashoffset="{offset:.1f}" opacity="0.75"/>')

    return "\n".join([
        f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}" style="flex-shrink:0">',
        f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#ecebe7" stroke-width="20"/>',
        arc("#ff9366", lit_arc,  start),
        arc("#e05613", grau_arc, grau_off),
        arc("#bd400a", mit_arc,  mit_off),
        arc("#992f07", hit_arc,  hit_off),
        f'  <text x="{cx}" y="{cy - 5}" text-anchor="middle" font-size="16" font-weight="700" '
        f'fill="#16110f" font-family="system-ui">{polar["z12"]}%</text>',
        f'  <text x="{cx}" y="{cy + 9}" text-anchor="middle" font-size="8" fill="#8b837e" '
        f'font-family="system-ui">LIT 8W</text>',
        '</svg>',
    ])


def get_ftp_history() -> dict:
    """Parse FTP-Verlauf table from athlete/fortschritt.md → chart data for SVG."""
    try:
        text = Path("athlete/fortschritt.md").read_text(encoding="utf-8")
    except Exception:
        return {"available": False}

    points: list[dict] = []
    in_ftp = False
    for line in text.split("\n"):
        if "## FTP-Verlauf" in line:
            in_ftp = True
            continue
        if in_ftp and line.startswith("## ") and "FTP-Verlauf" not in line:
            break
        if not in_ftp or not line.startswith("|"):
            continue
        if "Datum" in line or "---" in line:
            continue
        parts = [c.strip().strip("*") for c in line.split("|")[1:-1]]
        if len(parts) < 2:
            continue
        datum, ftp_raw = parts[0].strip(), parts[1].strip()
        m_date = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", datum)
        if not m_date:
            continue
        # Skip Schätzungen
        method = parts[4].strip() if len(parts) > 4 else ""
        if "schätzung" in method.lower() or "geschätzt" in ftp_raw.lower():
            continue
        m_ftp = re.match(r"(\d+)", ftp_raw)
        if not m_ftp:
            continue
        d = date(int(m_date.group(3)), int(m_date.group(2)), int(m_date.group(1)))
        points.append({"date": d, "ftp": int(m_ftp.group(1)), "label": datum})

    if not points:
        return {"available": False}
    points.sort(key=lambda x: x["date"])
    # Keep last entry per date (active reference wins)
    seen: dict = {}
    for p in points:
        seen[p["date"]] = p
    points = sorted(seen.values(), key=lambda x: x["date"])

    ftp_vals = [p["ftp"] for p in points]
    ftp_min = min(ftp_vals) - 12
    ftp_max = max(ftp_vals) + 22
    ftp_range = max(ftp_max - ftp_min, 1)

    start_d    = points[0]["date"]
    end_d      = points[-1]["date"] + timedelta(days=30)
    total_days = max((end_d - start_d).days, 1)

    SVG_W, SVG_H = 430, 80
    PAD_T, PAD_B = 10, 4
    usable_h   = SVG_H - PAD_T - PAD_B
    coords = []
    for p in points:
        x = round((p["date"] - start_d).days / total_days * SVG_W, 1)
        y = round(SVG_H - PAD_B - ((p["ftp"] - ftp_min) / ftp_range) * usable_h, 1)
        coords.append((x, y, p))

    path_parts = [f"M{coords[0][0]},{coords[0][1]}"] + [f"L{x},{y}" for x, y, _ in coords[1:]]
    line_path  = " ".join(path_parts)
    fill_path  = line_path + f" L{coords[-1][0]},{SVG_H} L0,{SVG_H} Z"

    seen_years: set = set()
    year_labels = []
    for x, y, p in coords:
        yr = p["date"].year
        if yr not in seen_years:
            seen_years.add(yr)
            year_labels.append({"year": yr, "x_pct": round(x / SVG_W * 100, 1)})

    n = len(coords)
    pt_list = []
    for i, (x, y, p) in enumerate(coords):
        x_pct = round(x / SVG_W * 100, 1)
        y_pct = round(y / SVG_H * 100, 1)
        anchor = "start" if i == 0 else ("end" if i == n - 1 else "mid")
        pt_list.append({
            "x": x, "y": y,
            "ftp": p["ftp"], "label": p["label"],
            "x_pct": x_pct, "y_pct": y_pct,
            "anchor": anchor,
        })

    return {
        "available":   True,
        "path":        line_path,
        "fill_path":   fill_path,
        "points":      pt_list,
        "current_ftp": ftp_vals[-1],
        "year_labels": year_labels,
        "svg_w":       SVG_W,
        "svg_h":       SVG_H,
    }


RIDE_TYPES = ("Ride", "VirtualRide", "GravelRide")
RUN_TYPES  = ("Run", "TrailRun")


def _calc_polarisation(activities: list) -> dict:
    """Zonenverteilung Rad + Lauf aus den Detail-Endpunkten.

    Rad ueber Power-Zonen (icu_zone_times): LIT = icu Z1-Z3 (Sentiero Z0-Z2),
    Grauzone = Z4, MIT = Z5, HIT = Z6+Z7.
    Lauf ueber HF-Zonen (icu_hr_zone_times, LTHR 185): LIT = Z1+Z2 (<=165),
    Grauzone = Z3 (166-174), MIT = Z4 (175-184), HIT = Z5-Z7 (>=185).
    Zusaetzlich Zeitanteil Rad vs. Lauf (ride_pct / run_pct).
    """
    empty = {"z12": 0, "z3": 0, "z5": 0, "z67": 0, "pi": 0, "ok": True, "no_data": True,
             "ride_pct": 0, "run_pct": 0}
    acts = [a for a in activities if a.get("type") in RIDE_TYPES + RUN_TYPES]
    if not acts:
        return empty
    buckets = {"lit": 0, "grau": 0, "mit": 0, "hit": 0}
    sport_secs = {"ride": 0, "run": 0}
    for a in acts:
        act_id = a.get("id", "")
        if not act_id:
            continue
        is_run = a.get("type") in RUN_TYPES
        try:
            detail = _api_get(f"/activities/{act_id}")
            if isinstance(detail, list):
                detail = detail[0] if detail else {}
        except Exception:
            continue
        z = [0] * 8
        if is_run:
            for i, secs in enumerate(detail.get("icu_hr_zone_times") or []):
                if i < 7:
                    z[i + 1] += secs or 0
            lit, grau, mit, hit = z[1] + z[2], z[3], z[4], z[5] + z[6] + z[7]
        else:
            for zt in (detail.get("icu_zone_times") or []):
                z_id = zt.get("id", "")
                if z_id.startswith("Z") and z_id[1:].isdigit():
                    z_num = int(z_id[1:])
                    if 1 <= z_num <= 7:
                        z[z_num] += zt.get("secs", 0)
            lit, grau, mit, hit = z[1] + z[2] + z[3], z[4], z[5], z[6] + z[7]
        buckets["lit"] += lit; buckets["grau"] += grau
        buckets["mit"] += mit; buckets["hit"] += hit
        sport_secs["run" if is_run else "ride"] += lit + grau + mit + hit
    total = sum(buckets.values())
    if total == 0:
        return empty
    z123 = round(buckets["lit"] / total * 100)
    z4   = round(buckets["grau"] / total * 100)
    z5   = round(buckets["mit"] / total * 100)
    z67  = max(0, 100 - z123 - z4 - z5)
    sport_total = sport_secs["ride"] + sport_secs["run"]
    ride_pct = round(sport_secs["ride"] / sport_total * 100) if sport_total else 0
    return {"z12": z123, "z3": z4, "z5": z5, "z67": z67, "pi": z123, "ok": z4 < 15,
            "no_data": False, "ride_pct": ride_pct, "run_pct": 100 - ride_pct if sport_total else 0}


def _run_km_limit(prev_km: float, avg4_km: float = 0.0) -> float:
    """+10%-Regel. Basis ist der hoehere Wert aus Vorwoche und Oe der 4 Wochen davor
    (eine einzelne Ausfall- oder Entlastungswoche senkt die Grenze nicht auf null).
    Unter 15 km/Woche gelten +3 km absolut (Einstieg)."""
    base = max(prev_km, avg4_km)
    return round(base + 3, 1) if base < 15 else round(base * 1.1, 1)


def get_run_build(today: date | None = None, weeks: int = 12) -> dict:
    """Lauf-Aufbau: km pro Woche vs. +10%-Grenze, laengster Lauf vs. 30-Tage-Regel."""
    today = today or date.today()
    this_monday = today - timedelta(days=today.weekday())
    first_monday = this_monday - timedelta(weeks=weeks - 1)
    try:
        acts = get_activities((first_monday - timedelta(days=37)).isoformat(), today.isoformat())
    except Exception:
        return {"available": False}
    runs = [(a.get("start_date_local", "")[:10], (a.get("distance") or 0) / 1000)
            for a in acts if a.get("type") in RUN_TYPES and a.get("distance")]
    if not runs:
        return {"available": False}

    def week_km(monday: date) -> tuple[float, float]:
        lo, hi = monday.isoformat(), (monday + timedelta(days=6)).isoformat()
        ks = [k for d, k in runs if lo <= d <= hi]
        return round(sum(ks), 1), round(max(ks), 1) if ks else 0.0

    rows = []
    history = [week_km(first_monday - timedelta(weeks=k))[0] for k in (4, 3, 2, 1)]
    for i in range(weeks):
        monday = first_monday + timedelta(weeks=i)
        km, longest = week_km(monday)
        limit = _run_km_limit(history[-1], sum(history[-4:]) / 4)
        rows.append({"kw": monday.isocalendar()[1], "km": km, "longest": longest,
                     "limit": limit, "over": km > limit, "is_current": monday == this_monday})
        history.append(km)

    scale = max(max(r["km"] for r in rows), max(r["limit"] for r in rows), 1) * 1.1
    for r in rows:
        r["bar_pct"]   = round(r["km"] / scale * 100)
        r["limit_pct"] = round(r["limit"] / scale * 100)

    cur = rows[-1]
    last = rows[-2]
    win_lo = (today - timedelta(days=30)).isoformat()
    long_30 = max([k for d, k in runs if win_lo <= d < today.isoformat()] or [0])
    return {
        "available": True,
        "weeks": rows,
        "current_km": cur["km"], "current_limit": cur["limit"],
        "prev_km": last["km"], "prev_kw": last["kw"],
        "avg_4w": round(sum(r["km"] for r in rows[-5:-1]) / 4, 1),
        "longest_30d": round(long_30, 1),
        "longest_next": round(long_30 * 1.1, 1),
    }


HF160_BAND   = (157, 163)   # HF 160 +-3
# Absichtlich langsame oder gebremste Laeufe: HF unauffaellig, trotzdem keine
# Aerobie-Referenz. Nur ueber den Namen zu fassen.
HF160_SKIP_NAMES = ("pendel", "rucksack", "aktivierung", "renntempo", "zeitfahren", "test")
QUALITY_HR_OFFSET = 10      # Qualitaetsgrenze = LTHR - 10 = Untergrenze HF-Zone Z4
QUALITY_MAX_SHARE = 0.30    # Notnetz: mehr Laufzeit darueber -> Qualitaetseinheit


def _hf160_candidate(act: dict) -> bool:
    """Taugt der Lauf grundsaetzlich als Aerobie-Referenz? Nur Metadaten, keine Streams."""
    if act.get("type") not in RUN_TYPES or act.get("race"):
        return False
    if any(k in (act.get("name") or "").lower() for k in HF160_SKIP_NAMES):
        return False
    if (act.get("distance") or 0) < 2000 or (act.get("moving_time") or 0) < 1200:
        return False
    return True


def _hf160_too_hard(streams: list) -> bool:
    """True wenn mehr als QUALITY_MAX_SHARE der Laufzeit ueber LTHR-10 liegt.

    Notnetz, nicht der eigentliche Filter: die >=180s-im-Band-Regel in
    _hf160_pace sortiert Qualitaetseinheiten schon selbst aus. Faengt den Fall,
    dass eine Intervall-Einheit durchrutscht und ihre Trabpausen einen
    kuenstlich langsamen Wert liefern.
    """
    hr = next((s.get("data") or [] for s in streams if s.get("type") == "heartrate"), [])
    if not hr:
        return False
    limit = get_zone_data()["lthr"] - QUALITY_HR_OFFSET
    return sum(1 for h in hr if h and h > limit) / len(hr) > QUALITY_MAX_SHARE


def _hf160_pace(streams: list) -> int | None:
    """Median-Pace (s/km) aller Sekunden im HF-Band 157-163, ab Minute 10, ohne Gehen."""
    by_type = {s.get("type"): s.get("data") or [] for s in streams}
    hr, vel, tm = by_type.get("heartrate"), by_type.get("velocity_smooth"), by_type.get("time")
    if not hr or not vel:
        return None
    tm = tm or list(range(len(hr)))
    speeds = sorted(v for h, v, t in zip(hr, vel, tm)
                    if t is not None and t >= 600 and h and HF160_BAND[0] <= h <= HF160_BAND[1]
                    and v and v > 1.8)
    if len(speeds) < 180:
        return None
    return round(1000 / speeds[len(speeds) // 2])


def _hf160_stats(pts: list[dict]) -> dict:
    """Die drei Kennzahlen der Karte: Stand, Entwicklung ueber das Fenster, Tempo davon.

    Bewusst nicht gegen die 4 Laeufe davor gerechnet: Einzelwerte streuen um
    ~16 s/km, ein 4-gegen-4-Vergleich ueber drei Wochen liegt damit kaum ueber
    dem Rauschen. Das Fenster ist der Graph selbst (rollende 6 Monate).
    """
    def fmt(v: float) -> str:
        v = int(round(v))
        return f"{v // 60}:{v % 60:02d}"

    paces = [p["pace"] for p in pts]
    recent = paces[-4:]
    out = {"avg_recent": fmt(sum(recent) / len(recent)) if recent else None,
           "delta": None, "delta_period": None, "trend_per_month": None}
    if len(pts) < 8:
        return out

    base = sum(paces[:4]) / 4
    out["delta"] = round(sum(recent) / len(recent) - base)
    m0, m1 = pts[0]["date"], pts[3]["date"]
    span = (_MONTHS_DE[m0.month - 1] if m0.month == m1.month
            else f"{_MONTHS_DE[m0.month - 1]}\u2013{_MONTHS_DE[m1.month - 1]}")
    out["delta_period"] = f"{span} \u00b7 {fmt(base)}"

    d0 = pts[0]["date"]
    xs = [(p["date"] - d0).days for p in pts]
    mx, my = sum(xs) / len(xs), sum(paces) / len(paces)
    denom = sum((x - mx) ** 2 for x in xs)
    if denom:
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, paces)) / denom
        out["trend_per_month"] = round(slope * 30)
    return out


def get_hf160_trend(days: int = 180) -> dict:
    """Pace bei HF 160 je Easy-Lauf – Fortschrittsmesser fuer die Lauf-Aerobie."""
    end = date.today()
    start = end - timedelta(days=days)
    try:
        acts = get_activities(start.isoformat(), end.isoformat())
    except Exception:
        return {"available": False}
    pts = []
    for a in sorted(acts, key=lambda x: x.get("start_date_local", "")):
        if not _hf160_candidate(a):
            continue
        try:
            streams = _api_get_activity(f"/{a['id']}/streams?types=heartrate,velocity_smooth,time")
        except Exception:
            continue
        streams = streams if isinstance(streams, list) else []
        if _hf160_too_hard(streams):
            continue
        pace = _hf160_pace(streams)
        if pace:
            pts.append({"date": date.fromisoformat(a["start_date_local"][:10]), "pace": pace})
    if len(pts) < 2:
        return {"available": False, "count": len(pts)}

    fast = min(p["pace"] for p in pts + [{"pace": 450}]) - 10
    slow = max(p["pace"] for p in pts + [{"pace": 450}]) + 10
    total_days = max((end - start).days, 1)
    W, H = 300, 80

    def y_of(pace: int) -> float:  # schneller = weiter oben
        return round((pace - fast) / (slow - fast) * H, 1)

    dots = []
    for p in pts:
        dots.append({
            "x": round((p["date"] - start).days / total_days * W, 1),
            "y": y_of(p["pace"]),
            "label": f"{p['date'].day:02d}.{p['date'].month:02d}. · {p['pace'] // 60}:{p['pace'] % 60:02d}/km",
        })
    # gleitender Schnitt ueber 3 Laeufe als Trendlinie
    trend = []
    for i in range(len(pts)):
        win = pts[max(0, i - 2): i + 1]
        avg = sum(w["pace"] for w in win) / len(win)
        trend.append(f"{dots[i]['x']},{y_of(round(avg))}")

    month_labels = []
    cur = (start + timedelta(days=32)).replace(day=1)
    while cur <= end:
        month_labels.append({"label": _MONTHS_DE[cur.month - 1],
                             "x_pct": round((cur - start).days / total_days * 100, 1)})
        cur = (cur + timedelta(days=32)).replace(day=1)

    return {
        "available": True,
        "dots": dots,
        "trend": "M" + " L".join(trend),
        "ref_y": y_of(450),
        "count": len(pts),
        **_hf160_stats(pts),
        "month_labels": month_labels,
    }


TSB_ZONES = [  # (untere Grenze, Name, Farbe) – Zonen wie in intervals.icu
    (25,   "Übergang",     "rgba(250,178,25,0.16)"),
    (5,    "Frisch",       "rgba(70,120,190,0.12)"),
    (-10,  "Grauzone",     "rgba(139,131,126,0.10)"),
    (-30,  "Optimal",      "rgba(91,143,58,0.16)"),
    (-999, "Hohes Risiko", "rgba(208,59,59,0.14)"),
]
_TSB_MIN, _TSB_MAX = -40, 30


def tsb_zone(tsb: float) -> str:
    for lo, name, _ in TSB_ZONES:
        if tsb >= lo:
            return name
    return TSB_ZONES[-1][1]


def build_fitness_chart(history: list[tuple], planned_by_day: dict, horizon: date,
                        rough_days: "set[str] | frozenset" = frozenset()) -> dict:
    """Fitness/Ermuedung/Form-Chart wie in intervals.icu, plus Prognose aus dem Plan.

    history: [(date, ctl, atl), ...] aufsteigend, letzter Eintrag = heute.
    planned_by_day: {"YYYY-MM-DD": load} fuer die Tage nach heute.
    Prognose mit derselben Formel wie intervals.icu (CTL tau 42, ATL tau 7).
    rough_days: ISO-Tage, deren Last nur ein Anteil am Wochenwert ist. Ab dem
    ersten groben Tag ist die Prognose bis zum Horizont grob (CTL/ATL tragen die
    Schaetzung weiter) und wird als eigener Pfad gezeichnet.
    """
    if not history:
        return {"available": False}
    today, ctl, atl = history[-1]
    proj = []
    d = today
    while d < horizon:
        d += timedelta(days=1)
        load = planned_by_day.get(d.isoformat(), 0)
        ctl += (load - ctl) / 42
        atl += (load - atl) / 7
        proj.append((d, ctl, atl))

    start = history[0][0]
    end = proj[-1][0] if proj else today
    span = max((end - start).days, 1)
    W, H, H2 = 300, 80, 44
    ymax = max(max(c, a) for _, c, a in history + proj) * 1.08 or 1

    def x(day):  return round((day - start).days / span * W, 2)
    def y(v):    return round(H - v / ymax * H, 2)
    def y2(v):   return round((_TSB_MAX - max(_TSB_MIN, min(_TSB_MAX, v))) / (_TSB_MAX - _TSB_MIN) * H2, 2)
    def path(pts, f):
        return "M" + " L".join(f"{x(p[0])},{f(p)}" for p in pts)

    k = next((i for i, p in enumerate(proj) if p[0].isoformat() in rough_days), len(proj))
    firm, rough = proj[:k], proj[k:]
    joined = [history[-1]] + firm
    joined_rough = [joined[-1]] + rough
    bands, uppers = [], [_TSB_MAX] + [lo for lo, _, _ in TSB_ZONES[:-1]]
    for (lo, name, color), hi in zip(TSB_ZONES, uppers):
        lo = max(lo, _TSB_MIN)
        bands.append({"y": y2(hi), "h": round(y2(lo) - y2(hi), 2), "color": color, "name": name,
                      "swatch": color.rsplit(",", 1)[0] + ",0.5)"})

    months = []
    cur = (start.replace(day=1) + timedelta(days=32)).replace(day=1)
    while cur <= end:
        months.append({"label": _MONTHS_DE[cur.month - 1], "x_pct": round((cur - start).days / span * 100, 1)})
        cur = (cur + timedelta(days=32)).replace(day=1)

    def pt(day, c, a, is_proj, g=False):
        return {"x": round((day - start).days / span * 100, 2), "d": f"{day.day:02d}.{day.month:02d}.",
                "c": round(c, 1), "a": round(a, 1), "f": round(c - a, 1), "z": tsb_zone(c - a), "p": int(is_proj), "g": int(g)}

    ctl_now, atl_now = history[-1][1], history[-1][2]
    end_ctl, end_atl = (proj[-1][1], proj[-1][2]) if proj else (ctl_now, atl_now)
    return {
        "available": True,
        "ctl_now": round(ctl_now), "atl_now": round(atl_now),
        "tsb_now": round(ctl_now - atl_now), "zone_now": tsb_zone(ctl_now - atl_now),
        "ctl_end": round(end_ctl), "tsb_end": round(end_ctl - end_atl), "zone_end": tsb_zone(end_ctl - end_atl),
        "end_label": f"{end.day}.{end.month}.",
        "ctl_path": path(history, lambda p: y(p[1])),
        "atl_path": path(history, lambda p: y(p[2])),
        "ctl_fill": path(history, lambda p: y(p[1])) + f" L{x(today)},{H} L0,{H} Z",
        "ctl_proj": path(joined, lambda p: y(p[1])) if firm else "",
        "atl_proj": path(joined, lambda p: y(p[2])) if firm else "",
        "ctl_rough": path(joined_rough, lambda p: y(p[1])) if rough else "",
        "atl_rough": path(joined_rough, lambda p: y(p[2])) if rough else "",
        "tsb_rough": path(joined_rough, lambda p: y2(p[1] - p[2])) if rough else "",
        "tsb_path": path(history, lambda p: y2(p[1] - p[2])),
        "tsb_proj": path(joined, lambda p: y2(p[1] - p[2])) if firm else "",
        "tsb_zero_y": y2(0), "tsb_h": H2,
        "today_x": x(today), "today_pct": round(x(today) / W * 100, 2),
        "bands": bands, "month_labels": months,
        "pts": [pt(*h, False) for h in history] + [pt(*p, True, i >= k) for i, p in enumerate(proj)],
    }


def is_training_day(day: dict) -> bool:
    """Trainingstag = nicht Ruhetag und mindestens eine Einheit, die weder leer,
    noch Urlaub, noch „optional“ ist (Einheiten getrennt an „·“ und „+“)."""
    if day.get("rest"):
        return False
    for part in re.split(r"[·+]", day.get("workout") or ""):
        part = part.strip()
        if part and "urlaub" not in part.lower() and "optional" not in part.lower():
            return True
    return False


def planned_load_by_day(weeks: list, icu_by_day: dict, after: date) -> tuple:
    """Geplante Last je Tag nach `after`: ICU-Workout, sonst kw-Tages-TSS, sonst
    Anteil am Wochenwert (Total minus Tageswerte, min. 0, gleichmäßig auf die
    Trainingstage ohne Tageswert). Rückgabe: ({iso: load}, {iso mit Anteil})."""
    load: dict = {}
    rough: set = set()
    for plan, monday in weeks:
        values: dict = {}
        open_days: list = []
        for i, day in enumerate(plan.get("days", [])):
            iso = (monday + timedelta(days=i)).isoformat()
            icu = icu_by_day.get(iso) or 0
            kw = day.get("tss_plan") or 0
            if icu > 0:
                values[iso] = float(icu)
            elif kw > 0:
                values[iso] = float(kw)
            elif is_training_day(day):
                open_days.append(iso)
        share = 0.0
        if open_days:
            share = max(0.0, (plan.get("tss_plan") or 0) - sum(values.values())) / len(open_days)
        for iso, v in values.items():
            if date.fromisoformat(iso) > after:
                load[iso] = v
        if share > 0:
            for iso in open_days:
                if date.fromisoformat(iso) > after:
                    load[iso] = share
                    rough.add(iso)
    return load, rough


def get_fitness_chart(kw: int, monday: date, weeks: int = 26, today: "date | None" = None) -> dict:
    """6 Monate CTL/ATL/TSB aus intervals.icu + Prognose bis Ende KW+3.

    Geplante Last je Tag: intervals.icu-Workout, sonst Tages-TSS aus
    planung/kw[N].md, sonst Anteil am Wochenwert (siehe planned_load_by_day);
    der Wochenwert-Teil ist "grob". `kw` ist der Plan-Parameter der Aufrufer;
    die Wochen ergeben sich aus `monday`.
    """
    today = today or date.today()
    start = today - timedelta(weeks=weeks)
    horizon = monday + timedelta(days=27)
    try:
        wellness = get_wellness(start.isoformat(), today.isoformat())
    except Exception:
        return {"available": False}
    history = [(date.fromisoformat(w["id"][:10]), w["ctl"], w["atl"])
               for w in wellness if w.get("id") and w.get("ctl") is not None and w.get("atl") is not None]

    mondays = [monday + timedelta(days=7 * i) for i in range(4)]
    plans = [(parse_kw_plan(m.isocalendar()[1]), m) for m in mondays]
    icu = get_planned_tss_from_icu((today + timedelta(days=1)).isoformat(), horizon.isoformat())
    planned, rough = planned_load_by_day(plans, icu["by_day"], today)
    return build_fitness_chart(history, planned, horizon, rough)


def get_sleep_history(days: int = 30) -> dict:
    """30-day sleep duration line for SVG. Returns path strings + today + 30d avg + day labels."""
    end = date.today()
    start = end - timedelta(days=days)
    try:
        wellness = get_wellness(start.isoformat(), end.isoformat())
    except Exception:
        return {"path": "", "fill_path": "", "sleep_today": None, "avg_30d": 0.0, "day_labels": [], "last_y": 40, "pts": []}

    points = []
    for w in wellness:
        if w.get("sleepSecs") and w.get("id"):
            points.append((w["id"][:10], w["sleepSecs"] / 3600))

    if not points:
        return {"path": "", "fill_path": "", "sleep_today": None, "avg_30d": 0.0, "day_labels": [], "last_y": 40, "pts": []}

    SLEEP_MAX = 10.0  # fixed Y-axis: 0–10h so 8h target line is always at y=16
    total_days = max((end - start).days, 1)
    SVG_W, SVG_H = 300, 80

    coords = []
    pts = []
    for d_str, sleep_h in points:
        d = date.fromisoformat(d_str)
        x = round((d - start).days / total_days * SVG_W, 1)
        y = round(SVG_H - (min(sleep_h, SLEEP_MAX) / SLEEP_MAX) * SVG_H, 1)
        coords.append((x, y))
        x_pct = round((d - start).days / total_days * 100, 1)
        d_fmt = f"{d.day:02d}.{d.month:02d}.{str(d.year)[2:]}"
        pts.append({"x": x_pct, "d": d_fmt, "v": round(sleep_h, 1)})

    line_parts = [f"M{coords[0][0]},{coords[0][1]}"] + [f"L{x},{y}" for x, y in coords[1:]]
    line_path = " ".join(line_parts)
    fill_path = line_path + f" L{SVG_W},{SVG_H} L0,{SVG_H} Z"

    all_vals = [v for _, v in points]
    sleep_today = round(points[-1][1], 1) if points else None
    avg_30d = round(sum(all_vals) / len(all_vals), 1) if all_vals else 0.0

    # 5 labels at weekly intervals (day 0, 7, 14, 21, 28)
    day_labels = []
    for ld in [0, 7, 14, 21, 28]:
        d = start + timedelta(days=ld)
        if d <= end:
            x_pct = round(ld / total_days * 100, 1)
            day_labels.append({"label": f"{d.day}. {_MONTHS_DE[d.month - 1]}", "x_pct": x_pct})

    return {
        "path": line_path,
        "fill_path": fill_path,
        "sleep_today": sleep_today,
        "avg_30d": avg_30d,
        "day_labels": day_labels,
        "last_y": coords[-1][1] if coords else 40,
        "pts": pts,
    }


def get_steps_history(days: int = 30) -> dict:
    """Tägliche Schritte (intervals.icu-Wellness, von der Uhr) als Balken für SVG.
    Fließen in intervals.icu nicht in CTL/ATL ein – Kontext für Alltagsbelastung."""
    empty = {"bars": [], "pts": [], "last": None, "last_label": "", "avg_7d": 0, "avg_30d": 0,
             "goal_y": 0, "day_labels": []}
    end = date.today()
    start = end - timedelta(days=days - 1)
    try:
        wellness = get_wellness(start.isoformat(), end.isoformat())
    except Exception:
        return empty

    by_day = {w["id"][:10]: int(w["steps"]) for w in wellness if w.get("id") and w.get("steps")}
    if not by_day:
        return empty

    STEPS_GOAL = 10000
    SVG_W, SVG_H = 300, 80
    y_max = max(15000, -(-max(by_day.values()) // 5000) * 5000)  # auf 5k aufrunden
    slot = SVG_W / days
    bars, pts = [], []
    for i in range(days):
        d = start + timedelta(days=i)
        v = by_day.get(d.isoformat())
        x_pct = round((i + 0.5) / days * 100, 1)
        if v is None:
            continue
        h = round(v / y_max * SVG_H, 1)
        bars.append({"x": round(i * slot + slot * 0.15, 1), "w": round(slot * 0.7, 1),
                     "y": round(SVG_H - h, 1), "h": h, "hit": v >= STEPS_GOAL})
        pts.append({"x": x_pct, "d": f"{d.day:02d}.{d.month:02d}.{str(d.year)[2:]}", "v": v})

    last_day = max(by_day)
    last_label = "Heute" if last_day == end.isoformat() else (
        "Gestern" if last_day == (end - timedelta(1)).isoformat() else _fmt_date(last_day))
    last7 = [by_day[k] for k in by_day if k > (end - timedelta(7)).isoformat()]

    day_labels = []
    for ld in range(0, days - 3, 7):  # letztes Label nicht an den rechten Rand
        d = start + timedelta(days=ld)
        day_labels.append({"label": f"{d.day}. {_MONTHS_DE[d.month - 1]}",
                           "x_pct": round(ld / days * 100, 1)})

    return {
        "bars": bars,
        "pts": pts,
        "last": by_day[last_day],
        "last_label": last_label,
        "avg_7d": round(_avg(last7)) if last7 else 0,
        "avg_30d": round(_avg(list(by_day.values()))),
        "goal": STEPS_GOAL,
        "goal_y": round(SVG_H - STEPS_GOAL / y_max * SVG_H, 1),
        "day_labels": day_labels,
    }


def get_tss_overview_history(current_kw: int, num_weeks: int = 8,
                             today: date | None = None) -> tuple:
    """Wochen-TSS der letzten num_weeks: Ist gegen Plan. Returns (weeks_list, summary_dict)."""
    today = today or date.today()
    year = today.isocalendar()[0]

    # Wochen ueber Montage rechnen, nicht ueber KW-Nummern – manche Jahre haben 53 ISO-Wochen.
    this_monday = date.fromisocalendar(year, current_kw, 1)
    first_monday = this_monday - timedelta(weeks=num_weeks - 1)

    try:
        # Ab KW1 des Jahres laden → Jahresschnitt aus demselben Abruf
        year_monday = week_date_range(1, year)[0]
        all_acts = get_activities(min(first_monday, year_monday).isoformat(), today.isoformat())
    except Exception:
        all_acts = []

    tss_by_week: dict[tuple, int] = {}
    for act in all_acts:
        d_str = act.get("start_date_local", "")[:10]
        if not d_str:
            continue
        try:
            d = date.fromisoformat(d_str)
            key = (d.isocalendar()[0], d.isocalendar()[1])
            tss_by_week[key] = tss_by_week.get(key, 0) + (act.get("icu_training_load") or 0)
        except Exception:
            continue

    weeks_raw = []
    for i in range(num_weeks - 1, -1, -1):
        monday = this_monday - timedelta(weeks=i)
        w_year, w_kw = monday.isocalendar()[:2]
        is_current = w_kw == current_kw
        is_future = monday > today
        tss_ist = round(tss_by_week.get((w_year, w_kw), 0))
        weeks_raw.append({"kw": w_kw, "year": w_year, "monday": monday, "tss_ist": tss_ist,
                          "is_current": is_current, "is_future": is_future})

    # Einfach Ist gegen Plan: gefüllter Balken = Ist, Umriss = Plan, eine Farbe
    for w in weeks_raw:
        w["tss_plan"] = planned_week(w["kw"], w["monday"])["tss_plan"]
    completed = [w for w in weeks_raw if not w["is_current"] and not w["is_future"]]
    avg_tss = round(sum(w["tss_ist"] for w in completed) / len(completed)) if completed else 0
    bar_scale = max(max((max(w["tss_ist"], w["tss_plan"]) for w in weeks_raw), default=1) * 1.05, 1)

    weeks = []
    for w in weeks_raw:
        tss, tss_plan = w["tss_ist"], w["tss_plan"]
        bar_h  = max(round(tss / bar_scale * 100), 3) if tss > 0 else 0
        plan_h = min(round(tss_plan / bar_scale * 100), 100) if tss_plan > 0 else 0
        phase_short, phase_color = _phase_for_kw(w["kw"], w["year"])
        weeks.append({
            "kw": w["kw"], "tss_ist": tss,
            "bar_color": "var(--brand)", "bar_height_pct": bar_h,
            "is_current": w["is_current"], "is_future": w["is_future"],
            "tss_plan": tss_plan,
            "plan_bar_height_pct": plan_h,
            "phase_short": phase_short,
            "phase_color": phase_color,
        })

    current  = next((w for w in weeks if w["is_current"]), {"kw": current_kw, "tss_ist": 0, "tss_plan": 0})
    previous = next((w for w in reversed(weeks) if not w["is_current"] and not w["is_future"]),
                    {"kw": current_kw - 1, "tss_ist": 0, "tss_plan": 0})

    # Jahresschnitt: abgeschlossene Wochen des laufenden Jahres (KW1 bis Vorwoche)
    year_weeks = [tss_by_week.get((year, k), 0) for k in range(1, current_kw)]
    year_avg   = round(sum(year_weeks) / len(year_weeks)) if year_weeks else 0

    max_week = max(weeks_raw, key=lambda w: w["tss_ist"], default={"kw": 0, "tss_ist": 0})
    min_week = min(
        (w for w in weeks_raw if not w["is_current"] and not w["is_future"]),
        key=lambda w: w["tss_ist"], default={"kw": 0, "tss_ist": 0}
    )
    next_kw = week_numbers_from(this_monday, 2)[1]
    next_kw_plan = parse_kw_plan(next_kw).get("tss_plan", 0)
    compliance = calc_compliance(weeks)
    summary = {
        "avg_tss": avg_tss,
        "max_tss": max_week["tss_ist"], "max_kw": max_week["kw"],
        "min_tss": min_week["tss_ist"], "min_kw": min_week["kw"],
        "compliance_pct": compliance,
        "current_kw": current["kw"], "current_ist": current["tss_ist"], "current_plan": current["tss_plan"],
        "prev_kw": previous["kw"], "prev_ist": previous["tss_ist"], "prev_plan": previous["tss_plan"],
        "year": year, "year_avg": year_avg, "year_weeks": len(year_weeks),
        "next_kw_plan": next_kw_plan,
        "next_kw": next_kw,
    }
    return weeks, summary


def _key_workouts(days: list) -> str:
    non_lit = [d["workout"] for d in days
               if d["workout"] and not d["rest"]
               and not d["workout"].lower().startswith("lit")]
    return " · ".join(non_lit[:3]) if non_lit else "–"

# ── iPhone-Widget (docs/widget.json) ──────────────────────────────────────────
# Spec: docs/superpowers/specs/2026-12-17-iphone-widget-design.md

WIDGET_SHORT_MAX = 15
_WIDGET_TAGS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def short_workout(text: str) -> str:
    """Kurzname einer Einheit fürs Widget, höchstens 15 Zeichen."""
    import unicodedata
    t = "".join(ch for ch in (text or "")
                if unicodedata.category(ch) not in ("So", "Sk", "Cf", "Mn", "Cs"))
    t = re.sub(r"\s+", " ", t).strip().split(" – ")[0]
    parts = [re.sub(r"^optional:\s*", "", p.strip()) for p in re.split(r" [+·] ", t) if p.strip()]
    main = next((p for p in parts if not re.match(r"(Plyo|Kraft)\b", p)), parts[0] if parts else "")
    main = re.sub(r"\([^)]*\)", "", main)
    main = re.sub(r"\b(progressiv|locker)\b", "", main)
    if main.startswith("Lauf-"):
        m = re.search(r"\d+×\S+", main)
        if m:
            main = "Lauf " + m.group()
    main = re.sub(r"\s+", " ", main).strip()
    if not main:
        return "Training"
    if len(main) <= WIDGET_SHORT_MAX:
        return main
    out = ""
    for word in main.split(" "):
        cand = f"{out} {word}".strip()
        if len(cand) > WIDGET_SHORT_MAX:
            break
        out = cand
    return out or main[:WIDGET_SHORT_MAX]


def build_widget_data(ctx: dict, monday: date, now: datetime) -> dict:
    """Die Werte des Dashboards, die das iPhone-Widget zeigt – ohne HRV, Schlaf, Gewicht."""
    days = []
    planned = [d for d in ctx.get("days") or [] if (d.get("workout") or "").strip()]
    for d in (ctx.get("days") or []) if planned else []:
        if d.get("tag") not in _WIDGET_TAGS:
            continue
        if not (d.get("workout") or "").strip() and not d.get("rest"):
            continue  # ungeplanter Tag: keine Zeile „Training · 0 TSS“
        day = monday + timedelta(days=_WIDGET_TAGS.index(d["tag"]))
        days.append({"date": day.isoformat(), "name": d.get("workout") or "",
                     "short": short_workout(d.get("workout") or ""),
                     "tss": d.get("tss_plan") or 0, "kern": bool(d.get("kern")),
                     "done": bool(d.get("done")), "rest": bool(d.get("rest"))})
    chart = ctx.get("fitness_chart") or {}
    pts = chart.get("pts") or [] if chart.get("available") else []
    hist = [round(p["c"], 1) for p in pts if not p.get("p")][-42:]
    fc = ([hist[-1]] + [round(p["c"], 1) for p in pts if p.get("p")])[:15] if hist else []
    ctl, atl = ctx.get("ctl") or 0, ctx.get("atl") or 0
    return {
        "at": now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "kw": ctx.get("kw"),
        "readiness": None if ctx.get("biometrics_pending") else ctx.get("readiness_score"),
        "ctl": round(ctl, 1), "atl": round(atl, 1), "tsb": round(ctl - atl, 1),
        "tss_done": round(ctx.get("tss_ist") or 0), "tss_plan": round(ctx.get("tss_plan") or 0),
        "days": days, "ctl_hist": hist, "ctl_fc": fc,
    }


# ── Renderer + entry point ────────────────────────────────────────────────────

def render(ctx: dict) -> str:
    env = Environment(loader=FileSystemLoader("."), autoescape=False)
    env.filters["plan"] = plan_text
    env.globals["ico"] = icon_svg
    return env.get_template("dashboard.template.html").render(**ctx)

def main() -> None:
    today          = date.today()
    kw             = today.isocalendar()[1]
    year           = today.isocalendar()[0]
    monday, sunday = week_date_range(kw, year)
    ctx  = build_context(kw=kw, monday=monday, sunday=sunday)
    html = render(ctx)
    out  = Path("docs/dashboard.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"✓ docs/dashboard.html generated for KW{kw}")
    # erst nach dem Dashboard und abgefangen: sonst endet der Lauf mit Fehler und
    # der Workflow committet auch das Dashboard nicht
    try:
        widget = build_widget_data(ctx, monday, datetime.now(timezone.utc))
        (out.parent / "widget.json").write_text(json.dumps(widget, ensure_ascii=False), encoding="utf-8")
        print("✓ docs/widget.json generated")
    except Exception as e:
        print(f"⚠️ docs/widget.json nicht geschrieben: {e}")

if __name__ == "__main__":
    main()
