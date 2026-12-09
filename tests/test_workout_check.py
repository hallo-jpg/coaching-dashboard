"""Tests für workout_check.py – Primer vor Qualität (Stefan, 9.12.2026).

Auslöser: HIT_EB 4×5 am 9.12. ging aus einer flachen Rampe 50–80 % direkt ins erste
Intervall. Rekonstruktion: 8 von 13 Qualitätseinheiten seit September ohne Primer bzw.
Steigerungen. Die Regel ist aus der .zwo-Bibliothek abgeleitet und an ihr geeicht.
"""
import re
from datetime import date
from pathlib import Path

import pytest

from workout_check import check_workout, check_week, check_plan

TODAY = date(2026, 12, 9)   # Mittwoch KW50


# ---- Bausteine im Format von intervals.icu (workout_doc.steps) -------------------------
def s(d, p):
    return {"duration": d, "power": {"units": "%ftp", "value": p}}


def ramp(d, a, b):
    return {"duration": d, "ramp": True, "power": {"units": "%ftp", "start": a, "end": b}}


def reps(n, *steps):
    return {"reps": n, "steps": list(steps)}


def ride(steps, name="HIT_EB 4x5min - 340W", tag="2026-12-09", desc="", paired=None):
    return {"category": "WORKOUT", "type": "Ride", "name": name, "description": desc,
            "start_date_local": f"{tag}T00:00:00", "paired_activity_id": paired,
            "workout_doc": {"steps": steps}}


def p(d, lo, hi):
    return {"duration": d, "pace": {"units": "%pace", "start": lo, "end": hi}}


def run(steps, name="Lauf-Intervalle VO2max 5x3min", tag="2026-12-11", desc="", paired=None):
    return {"category": "WORKOUT", "type": "Run", "name": name, "description": desc,
            "start_date_local": f"{tag}T00:00:00", "paired_activity_id": paired,
            "workout_doc": {"steps": steps}}


# Die echten Strukturen (aus intervals.icu gelesen)
HIT_EB_4X5_9_12 = [ramp(900, 50, 80), reps(4, s(300, 110), s(300, 55)), ramp(600, 50, 50)]
HIT_EB_4X4_KW49 = [ramp(600, 40, 55), s(300, 70), s(180, 90), s(300, 53),
                   reps(4, s(240, 110), s(300, 53)), ramp(480, 50, 50)]
SWSP_3X15_3_11 = [ramp(900, 45, 65), reps(3, s(900, 90), s(300, 55)), ramp(600, 50, 50)]
FREITAG_ALT = [p(600, 84, 89)] + [p(180, 114, 118), p(120, 78, 83)] * 5 + [p(420, 80, 85)]
FREITAG_NEU = ([p(480, 84, 89)] + [p(20, 118, 122), p(40, 72, 80)] * 4 + [p(120, 80, 85)]
               + [p(180, 114, 118), p(120, 78, 83)] * 5 + [p(300, 80, 85)])


# ---- Rad -------------------------------------------------------------------------------
def test_heutiger_fehler_hit_eb_4x5_ohne_primer_wird_erkannt():
    befunde = check_workout(ride(HIT_EB_4X5_9_12))
    assert len(befunde) == 1
    assert "Primer" in befunde[0] and "HIT_EB 4x5min" in befunde[0]


def test_kw49_hit_eb_4x4_mit_primer_besteht():
    assert check_workout(ride(HIT_EB_4X4_KW49, name="HIT_EB 4x4min - 340W")) == []


def test_swsp_ohne_primer_wie_am_3_11_wird_erkannt():
    assert check_workout(ride(SWSP_3X15_3_11, name="SwSp 3x15min - 270W")) != []


def test_swsp_primer_auf_arbeitsniveau_besteht():
    """Bibliothek: Treppe bis 90 %, 5 min 55 %, dann 91 % – Primer liegt fast auf Arbeitshöhe."""
    st = [ramp(1200, 45, 65), s(180, 60), s(180, 70), s(180, 80), s(180, 90), s(300, 55),
          reps(3, s(600, 91), s(300, 55))]
    assert check_workout(ride(st, name="SwSp 3x10min")) == []


def test_mit_primer_bis_100_prozent_besteht():
    st = [ramp(600, 35, 55), s(240, 83), s(180, 88), s(180, 93), s(60, 100), s(300, 53),
          reps(4, s(960, 101), s(300, 55))]
    assert check_workout(ride(st, name="MIT 4x16")) == []


def test_opener_30_30_vor_anderer_arbeit_besteht():
    """Aktivierung: 4×30/30 über Arbeitshöhe als Opener, dann Erholung, dann andere Arbeit."""
    st = [ramp(900, 35, 55), reps(4, s(30, 128), s(30, 55)), s(1500, 55),
          reps(3, s(30, 118), s(270, 95), s(300, 55))]
    assert check_workout(ride(st, name="Aktivierung HIT")) == []


def test_30_30_ohne_primer_wird_erkannt():
    """Für KW51 steht HIT_IE 30/30 im Plan – genau dieser Fall."""
    st = [ramp(600, 45, 65), reps(6, s(30, 133), s(30, 55)), s(240, 55),
          reps(6, s(30, 133), s(30, 55)), ramp(600, 50, 50)]
    assert check_workout(ride(st, name="HIT_IE 30/30")) != []


def test_6x3_ohne_primer_wird_erkannt():
    st = [ramp(600, 45, 65), reps(6, s(180, 109), s(180, 53)), ramp(600, 50, 50)]
    assert check_workout(ride(st, name="HIT_EB 6x3")) != []


def test_ohne_erholungsblock_wird_erkannt():
    st = [ramp(600, 45, 65), s(180, 90), s(1200, 91), ramp(600, 50, 50)]
    assert check_workout(ride(st, name="SwSp 1x20")) != []


def test_lit_wird_nicht_geprueft():
    assert check_workout(ride([s(3600, 58)], name="LIT 1h - 180W Grundlage")) == []


def test_begruendung_erlaubt_abweichung():
    desc = "Warmup-Abweichung: nüchtern FatMax, bewusst ohne Treppe\n91% auf den Intervallen"
    assert check_workout(ride(SWSP_3X15_3_11, name="SwSp FatMax", desc=desc)) == []


def test_begruendung_ohne_grund_zaehlt_nicht():
    assert check_workout(ride(SWSP_3X15_3_11, name="SwSp", desc="Warmup-Abweichung:  \nmehr")) != []


def test_freeride_test_wird_nicht_geprueft():
    st = [ramp(1200, 45, 65), s(180, 90), {"duration": 180, "freeride": True}, s(600, 50),
          {"duration": 600, "freeride": True}]
    assert check_workout(ride(st, name="FTP-Test Sentiero 3+10min")) == []


def test_quali_ohne_lesbare_struktur_ist_befund():
    ev = ride([], name="HIT_EB 4x5min - 340W")
    ev["workout_doc"] = {}
    befunde = check_workout(ev)
    assert len(befunde) == 1 and "öffnen" in befunde[0]


def test_lit_ohne_lesbare_struktur_ist_kein_befund():
    ev = ride([], name="LIT 2h - 180W Grundlage")
    ev["workout_doc"] = None
    assert check_workout(ev) == []


# ---- Lauf ------------------------------------------------------------------------------
def test_lauf_vo2_ohne_steigerungen_wird_erkannt():
    befunde = check_workout(run(FREITAG_ALT))
    assert len(befunde) == 1 and "Steigerungen" in befunde[0]


def test_lauf_vo2_mit_4_steigerungen_besteht():
    assert check_workout(run(FREITAG_NEU)) == []


def test_lauf_mit_nur_2_steigerungen_reicht_nicht():
    st = [p(480, 84, 89)] + [p(20, 118, 122), p(40, 72, 80)] * 2 + FREITAG_ALT[1:]
    assert check_workout(run(st)) != []


def test_lauf_schwelle_ohne_steigerungen_wird_erkannt():
    st = [p(600, 84, 89)] + [p(480, 97, 102), p(120, 78, 83)] * 3 + [p(300, 80, 85)]
    assert check_workout(run(st, name="Lauf-Schwelle 3x8min")) != []


def test_progressiver_longrun_ist_keine_qualitaet():
    st = [p(1800, 86, 91), p(1020, 95, 98), p(300, 101, 104)]
    assert check_workout(run(st, name="Longrun 52min progressiv")) == []


def test_easy_mit_strides_am_ende_ist_keine_qualitaet():
    st = [p(1500, 84, 89)] + [p(20, 118, 122), p(40, 72, 80)] * 6
    assert check_workout(run(st, name="Easy 25min + 6x20s Strides")) == []


def test_lauf_distanz_intervalle_ohne_dauer_werden_erkannt():
    """1000er über distance_m: intervals.icu liefert evtl. keine Dauer je Schritt."""
    st = [p(600, 84, 89)] + [{"distance": 1000, "pace": {"units": "%pace", "start": 110, "end": 114}},
                             p(120, 78, 83)] * 4 + [p(300, 80, 85)]
    assert check_workout(run(st, name="Lauf 4x1000m")) != []
    mit = ([p(480, 84, 89)] + [{"distance": 100, "pace": {"units": "%pace", "start": 118, "end": 122}},
                               p(40, 72, 80)] * 4 + st[1:])
    assert check_workout(run(mit, name="Lauf 4x1000m")) == []


# ---- Zeitraum --------------------------------------------------------------------------
def test_nur_kuenftige_ungepaarte_workouts_werden_geprueft():
    events = [
        ride(HIT_EB_4X5_9_12, tag="2026-12-08"),                       # gestern
        ride(HIT_EB_4X5_9_12, tag="2026-12-09", paired="i123"),        # heute, schon gefahren
        ride(HIT_EB_4X5_9_12, tag="2026-12-09"),                       # heute, offen -> prüfen
        run(FREITAG_ALT, tag="2026-12-11"),                            # Freitag -> prüfen
        {"category": "NOTE", "name": "⛽ Fueling", "start_date_local": "2026-12-10T00:00:00"},
    ]
    befunde = check_week(events, TODAY)
    assert len(befunde) == 2
    assert befunde[0].startswith("Mi:") and befunde[1].startswith("Fr:")


def test_vergangene_woche_fragt_intervals_nicht():
    def fetch(oldest, newest):
        raise AssertionError("darf nicht aufgerufen werden")
    assert check_plan(49, fetch, TODAY) == ([], None)


def test_offline_ist_hinweis_kein_befund():
    def offline(oldest, newest):
        raise ConnectionError("kein Netz")
    befunde, hinweis = check_plan(50, offline, TODAY)
    assert befunde == [] and "nicht erreichbar" in hinweis


def test_check_plan_fragt_die_richtige_woche():
    gefragt = []
    def fetch(oldest, newest):
        gefragt.append((oldest, newest))
        return [run(FREITAG_ALT, tag="2026-12-11")]
    befunde, hinweis = check_plan(50, fetch, TODAY)
    assert gefragt == [(date(2026, 12, 7), date(2026, 12, 13))]
    assert len(befunde) == 1 and hinweis is None


# ---- Einbindung in validate_plans.py ---------------------------------------------------
def test_validate_plans_ordnet_befund_der_datei_zu(tmp_path):
    from validate_plans import workout_problems
    datei = tmp_path / "kw50.md"
    datei.write_text("# KW50\n", encoding="utf-8")
    probleme, hinweise = workout_problems([datei], lambda o, n: [ride(HIT_EB_4X5_9_12)], TODAY)
    assert len(probleme) == 1 and probleme[0][0] == "kw50.md"
    assert "Warmup" in probleme[0][1] and hinweise == []


def test_validate_plans_reicht_offline_hinweis_durch(tmp_path):
    from validate_plans import workout_problems
    datei = tmp_path / "kw50.md"
    datei.write_text("# KW50\n", encoding="utf-8")
    def offline(o, n):
        raise ConnectionError()
    probleme, hinweise = workout_problems([datei], offline, TODAY)
    assert probleme == [] and len(hinweise) == 1


# ---- Die Bibliothek ist der Maßstab ----------------------------------------------------
LIBRARY = Path(__file__).resolve().parent.parent / "Workout-Library"
# Echte Abweichungen vom Bibliotheksstandard (Stand 9.12.2026) – bei Verwendung braucht
# das Workout "Warmup-Abweichung: <Grund>" in der Beschreibung.
BEKANNTE_AUSNAHMEN = {
    "KA_1x10_SwSp_3x12.zwo",          # kein Primer – widerspricht der KA-Treppe im Coach-Skill
    "IE_SwSp-FatMax-nüchtern.zwo",     # bewusst: nüchtern, keine Treppe
    "5x12LC.zwo",                      # erster Satz startet ohne Primer
}


def zwo_als_icu_steps(path):
    """Testhelfer: .zwo -> workout_doc.steps im intervals.icu-Format."""
    text = path.read_text(encoding="utf-8")
    body = text[text.find("<workout>"):text.find("</workout>")]
    steps = []
    for m in re.finditer(r"<(\w+)([^>]*)>", body):
        tag, a = m.group(1), dict(re.findall(r'(\w+)="([^"]*)"', m.group(2)))
        if tag in ("Warmup", "Cooldown", "Ramp"):
            steps.append(ramp(int(float(a["Duration"])), float(a["PowerLow"]) * 100,
                              float(a["PowerHigh"]) * 100))
        elif tag == "SteadyState":
            steps.append(s(int(float(a["Duration"])), float(a["Power"]) * 100))
        elif tag == "IntervalsT":
            steps.append(reps(int(a["Repeat"]), s(int(float(a["OnDuration"])), float(a["OnPower"]) * 100),
                              s(int(float(a["OffDuration"])), float(a["OffPower"]) * 100)))
        elif tag == "FreeRide":
            steps.append({"duration": int(float(a["Duration"])), "freeride": True})
    return steps


def test_bibliothek_besteht_bis_auf_bekannte_ausnahmen():
    dateien = sorted(LIBRARY.glob("*.zwo"))
    assert len(dateien) >= 50
    durchgefallen = {f.name for f in dateien
                     if check_workout(ride(zwo_als_icu_steps(f), name=f.stem))}
    assert durchgefallen == BEKANNTE_AUSNAHMEN
