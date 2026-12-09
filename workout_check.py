"""Workout-Check für geplante Qualitätseinheiten in intervals.icu – Primer vor Qualität.

Entstanden nach dem 9.12.2026: HIT_EB 4×5 ging aus einer flachen Rampe 50–80 % direkt ins
erste Intervall, Stefan hat es während des Warmups gemerkt. Die Rekonstruktion zeigte
8 von 13 Qualitätseinheiten seit September ohne Primer (Rad) bzw. ohne Steigerungen (Lauf).

Rad: Regel aus der .zwo-Bibliothek abgelesen – Treppe bis ~90 % FTP, dann ~5 min @ 53–55 %,
dann das erste Intervall – und an ihr geeicht (47 von 50 Qualitäts-.zwo bestehen, die drei
anderen sind echte Abweichungen, siehe tests/test_workout_check.py).
Lauf: mindestens 3 Steigerungen vor dem ersten Intervall (Standard seit 9.12.2026).

Eine Zeile "Warmup-Abweichung: <Grund>" in der Workout-Beschreibung markiert eine bewusste
Abweichung – Muster wie die ⛽-Begründung im Fueling-Check.
Design: docs/superpowers/specs/2026-12-09-workout-check-design.md
"""
import re
from datetime import date, timedelta

from fueling_check import _group, _week_monday

RIDE_TYPES = ("Ride", "VirtualRide")
TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]

# Rad, % FTP – aus der Bibliothek abgelesen
QUALI_AB = 85            # Spitze ab hier: Qualitätseinheit
PRIMER_AB = 85           # Bibliothek: Treppe bis 90 % (FRT bis 95, MIT bis 100)
ERHOLUNG_BIS = 60        # Bibliothek: 5 min @ 53–55 % zwischen Primer und Intervall 1
ERHOLUNG_MIN_S = 120
INTERVALL_AB = 100       # >= 100 % über >= 2 min ist ein Intervall, kein Primer
INTERVALL_MIN_S = 120
NAHE_SPITZE = 0.95       # ... ebenso >= 95 % der Spitze über > 4 min (SwSp, KA)
NAHE_SPITZE_MIN_S = 240
OPENER_MAX = 2           # mehr harte Schritte vor der Erholung: Opener oder schon die Serie?

# Lauf, % Schwellenpace (höher = schneller)
LAUF_INTERVALL_AB = 97   # Schwellenzone beginnt bei 97 %
LAUF_INTERVALL_MIN_S = 120
LAUF_INTERVALL_MIN_M = 400
STEIGERUNG_AB = 110
STEIGERUNG_MAX_S = 60
STEIGERUNG_MAX_M = 200
STEIGERUNGEN_MIN = 3

LAUF_QUALI_NAME = re.compile(r"VO2|Intervall|Tempo|Schwelle", re.IGNORECASE)
BEGRUENDUNG = re.compile(r"Warmup-Abweichung:[ \t]*\S")


def _flach(steps):
    """Wiederholungsblöcke (reps) ausrollen."""
    out = []
    for st in steps or []:
        if "steps" in st:
            for _ in range(int(st.get("reps") or 1)):
                out += _flach(st["steps"])
        else:
            out.append(st)
    return out


def _wert(ziel):
    """Höchster Zielwert eines Schritts – bei Rampen das obere Ende."""
    werte = [ziel.get(k) for k in ("value", "start", "end") if ziel and ziel.get(k) is not None]
    return max(werte) if werte else None


def _gleich(a, b):
    """Gleicher Schritt (Dauer ±10 %, Leistung ±3 %) – erkennt eine fortgesetzte Serie."""
    return (abs(a[0] - b[0]) <= 0.1 * max(a[0], b[0])
            and abs(a[1] - b[1]) <= 0.03 * max(a[1], b[1]))


def _rad_befund(steps):
    if any(st.get("freeride") for st in steps):
        return None  # Tests: eigenes, festgelegtes Protokoll (COACH_MEMORY "FTP-Test-Setup")
    folge = [(st.get("duration") or 0, _wert(st.get("power"))) for st in steps]
    folge = [(d, w) for d, w in folge if w is not None]
    if not folge:
        return None
    spitze = max(w for _, w in folge)
    if spitze < QUALI_AB:
        return None

    # Erholung = erster lockerer Block NACH einem Primer – nicht die 60 %-Stufe der Treppe
    r = next((i for i, (d, w) in enumerate(folge)
              if w <= ERHOLUNG_BIS and d >= ERHOLUNG_MIN_S
              and any(v >= PRIMER_AB for _, v in folge[:i])), None)
    if r is None:
        return ("kein Primer mit Erholung vor dem ersten Intervall "
                "(Bibliothek: Treppe bis 90 %, dann 5 min @ 55 %)")

    vorher = folge[:r]
    for d, w in vorher:
        if (w >= INTERVALL_AB and d >= INTERVALL_MIN_S) or (w >= NAHE_SPITZE * spitze and d > NAHE_SPITZE_MIN_S):
            return (f"erstes Intervall ({d // 60}:{d % 60:02d} min @ {w:.0f} %) kommt vor dem "
                    f"Primer-Block (Bibliothek: Treppe bis 90 %, dann 5 min @ 55 %)")

    hart = [(d, w) for d, w in vorher if w >= NAHE_SPITZE * spitze]
    if len(hart) > OPENER_MAX:
        naechster = next(((d, w) for d, w in folge[r:] if w >= NAHE_SPITZE * spitze), None)
        if naechster and any(_gleich(naechster, h) for h in hart):
            return (f"Intervallserie ({hart[0][0]} s @ {hart[0][1]:.0f} %) startet ohne Primer "
                    f"(Bibliothek: Treppe bis 90 %, dann 5 min @ 55 %)")
    return None


def _lauf_befund(steps):
    folge = []
    for st in steps:
        pace = st.get("pace")
        if not pace:
            continue
        lo = pace.get("start") if pace.get("start") is not None else _wert(pace)
        folge.append((st.get("duration") or None, st.get("distance") or None, lo or 0))

    def intervall(d, m, lo):
        lang = (d or 0) >= LAUF_INTERVALL_MIN_S or (d is None and (m or 0) >= LAUF_INTERVALL_MIN_M)
        return lo >= LAUF_INTERVALL_AB and lang

    def steigerung(d, m, lo):
        kurz = (d is not None and d <= STEIGERUNG_MAX_S) or (d is None and m is not None and m <= STEIGERUNG_MAX_M)
        return lo >= STEIGERUNG_AB and kurz

    intervalle = [i for i, x in enumerate(folge) if intervall(*x)]
    if len(intervalle) < 2:
        return None  # Easy, Longrun, progressiver Schluss: keine Qualität
    n = sum(1 for x in folge[:intervalle[0]] if steigerung(*x))
    if n >= STEIGERUNGEN_MIN:
        return None
    return (f"{n} Steigerungen vor dem ersten Intervall, mindestens {STEIGERUNGEN_MIN} "
            f"(≤ 60 s @ ≥ 110 % Pace, Standard: 4×20 s mit 40 s Pause)")


def check_workout(ev):
    """Befundtexte für ein geplantes Workout – ohne Datumsfilter."""
    typ, name = ev.get("type"), ev.get("name") or ""
    if typ not in RIDE_TYPES and typ != "Run":
        return []
    if BEGRUENDUNG.search(ev.get("description") or ""):
        return []
    steps = _flach((ev.get("workout_doc") or {}).get("steps"))
    if not steps:
        quali = (_group(name) in ("hit", "ka", "swsp") if typ in RIDE_TYPES
                 else bool(LAUF_QUALI_NAME.search(name)))
        if quali:
            return [f"'{name}': Struktur nicht lesbar (workout_doc leer) – "
                    f"einmal in intervals.icu öffnen, dann erneut prüfen"]
        return []
    befund = _rad_befund(steps) if typ in RIDE_TYPES else _lauf_befund(steps)
    return [f"'{name}': Warmup – {befund}"] if befund else []


def check_week(events, today):
    """Befunde ["Tag: text"] für alle Workouts ab heute, die noch nicht gefahren/gelaufen sind."""
    befunde = []
    for ev in sorted(events, key=lambda e: e.get("start_date_local") or ""):
        if ev.get("category") != "WORKOUT" or ev.get("paired_activity_id"):
            continue
        start = (ev.get("start_date_local") or "")[:10]
        if not start:
            continue
        tag = date.fromisoformat(start)
        if tag < today:
            continue  # Vergangenes lässt sich nicht mehr reparieren
        befunde += [f"{TAGE[tag.weekday()]}: {b}" for b in check_workout(ev)]
    return befunde


def check_plan(kw, fetch, today):
    """(befunde, hinweis) für eine KW. fetch(oldest, newest) wie fueling_check.fetch_events."""
    montag = _week_monday(kw, today)
    if montag + timedelta(days=6) < today:
        return [], None
    try:
        events = fetch(montag, montag + timedelta(days=6))
    except Exception as e:  # offline, Proxy, fehlender Key: nicht blockieren (wie Fueling-Check)
        return [], f"Workout-Check übersprungen: intervals.icu nicht erreichbar ({type(e).__name__})"
    return check_week(events, today), None
