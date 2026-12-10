"""Konsistenz-Check: Kennzahlen im Repo gegen den Kennzahlen-Block in athlete/profil.md.

Die Kennzahlen (FTP, Gewicht, Schwellenpace, …) stehen nur dort; alle anderen Dateien
zitieren. Dieser Check findet gekennzeichnete Nennungen ("FTP 305", "LTHR 179") mit
abweichendem Wert. Zeilen mit dem Marker 🕓 sind bewusst Historie und werden übersprungen.
Schlüssel ohne verlässliches Label (kraft_modell, kadenz_ziel) haben kein Muster.
"""
import argparse
import fnmatch
import json
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Callable
from pathlib import Path

from fueling_check import TAGE, _week_monday

HISTORIE = "🕓"
BLOCK_UEBERSCHRIFT = "## Kennzahlen"

PFLICHT_SCHLUESSEL = (
    "ftp_w", "gewicht_kg", "schwellenpace", "lthr", "hfmax", "easy_cap",
    "offset_rolle", "lit_rolle_pct", "kraft_modell", "kadenz_ziel", "ftp_baseline_w",
)

_SEP = r"\s*(?:=\s*|:\s*)?\**\s*"   # Trenner zwischen Bezeichner und Wert

# Gruppe 1 = Wert. Nur gekennzeichnete Nennungen (Bezeichner unmittelbar vor dem Wert).
MUSTER: dict[str, re.Pattern] = {
    "ftp_w": re.compile(r"(?<!%)(?<!% )\bFTP\b(?![-‑ ]?(?:Test|Baseline|\+))\s*(?:von\s*|=\s*|:\s*)?\**\s*(\d{3})(?!\d)"),
    "ftp_baseline_w": re.compile(r"FTP[-‑ ]Baseline(?:\s*KW\d+)?\s*(?:✅\s*)?\**\s*(\d{3})(?!\d)"),
    # nur mit Label: „Gewicht | 93,6 kg“, „W/kg · 93,6 kg“, „310W / 93,6kg“ – eine „KH 12,5 kg“ ist kein Körpergewicht
    "gewicht_kg": re.compile(r"(?:\bGewicht\b[^\d\n]{0,12}|W/kg\s*·\s*\**\s*|\d{3}\s?W\s*/\s*)"
                             r"(?<![\d,])(\d{2,3},\d)\s*kg\b(?!/)"),
    "schwellenpace": re.compile(r"Schwellenpace" + _SEP + r"(\d:\d{2})"),
    "lthr": re.compile(r"\bLTHR\b" + _SEP + r"(\d{3})(?!\d)"),
    "hfmax": re.compile(r"(?<!%)(?<!% )\bHFmax\b" + _SEP + r"(\d{3})(?!\d)"),
    "easy_cap": re.compile(r"Easy-Cap" + _SEP + r"(\d{3})(?!\d)"),
    "offset_rolle": re.compile(r"\bOffset\b[^\n=]{0,40}=\s*\**\s*(\d[,.]\d{2})(?!\d)"),
    "lit_rolle_pct": re.compile(r"LIT-Anteil[^\n\d]{0,30}(\d{2,3})\s*%"),
}


@dataclass(frozen=True)
class Befund:
    datei: str
    zeile: int
    text: str

    def __str__(self) -> str:
        return f"{self.datei}:{self.zeile} – {self.text}"


def lade_kennzahlen(profil_text: str) -> dict[str, str]:
    """Liest die Tabelle unter '## Kennzahlen' aus athlete/profil.md."""
    kz: dict[str, str] = {}
    im_block = False
    for zeile in profil_text.splitlines():
        if zeile.startswith("## "):
            im_block = zeile.startswith(BLOCK_UEBERSCHRIFT)
            continue
        if im_block and zeile.startswith("|"):
            zellen = [z.strip() for z in zeile.strip().strip("|").split("|")]
            if len(zellen) >= 2 and re.fullmatch(r"[a-z_]+", zellen[0]):
                kz[zellen[0]] = zellen[1]
    if not kz:
        raise ValueError("Kennzahlen-Block fehlt in athlete/profil.md (Abschnitt '## Kennzahlen')")
    fehlend = [k for k in PFLICHT_SCHLUESSEL if k not in kz]
    if fehlend:
        raise ValueError(f"Kennzahlen-Block fehlt Pflichtschlüssel: {', '.join(fehlend)}")
    return kz


def _norm(wert: str) -> str:
    return wert.replace(".", ",")


def pruefe_kennzahlen(dateien: dict[str, str], kz: dict[str, str]) -> list[Befund]:
    """Findet gekennzeichnete Nennungen, die vom Kennzahlen-Block abweichen."""
    befunde: list[Befund] = []
    for datei, text in dateien.items():
        im_block = False
        for nr, zeile in enumerate(text.splitlines(), 1):
            if zeile.startswith("## "):
                im_block = zeile.startswith(BLOCK_UEBERSCHRIFT)
            if im_block or HISTORIE in zeile:
                continue
            for key, muster in MUSTER.items():
                if key not in kz:
                    continue
                for m in muster.finditer(zeile):
                    if _norm(m.group(1)) != _norm(kz[key]):
                        befunde.append(Befund(datei, nr, f"{m.group(0).strip()} ≠ Kennzahl {key} {kz[key]} (gefunden {m.group(1)})"))
    return befunde


# --- Abgeleitete Werte -------------------------------------------------------------------

_BEREICH = r"(\d{2,3})(?:[–-](\d{2,3}))?"
# "60 % FTP … 186W" (bis 25 Zeichen, kein | dazwischen)
_PROZ_WATT = re.compile(r"(?<![\d,.])" + _BEREICH + r"\s?%\s?FTP\b[^|\n]{0,25}?(?<!FTP )(?<![\d,.])(\d{3})(?:[–-](\d{3}))?\s?W\b")
# Tabelle: | 106–112% | 329–347W |
_TAB_PROZ_WATT = re.compile(r"\|\s*\**" + _BEREICH + r"\s?%\**\s*\|\s*\**(\d{3})(?:[–-](\d{3}))?\s?W\**\s*\|")
_LIT = re.compile(r"\bLIT\b")
_LIT_ENDE = re.compile(r"[+·|]|\b(?:SwSp|MIT|HIT|KA)\b")   # nächster Trenner / andere Einheit beendet das LIT-Fenster
_WATT = re.compile(r"(?<![\d,.])(\d{3})\s?W\b")
# Zonenname optional („| Z1 Easy | 7:25–8:40/km |“), nur die Namen aus der Laufzonen-Tabelle
_ZONE = re.compile(r"Z([1-4])(?:\s+(?:Easy|Aerob|Schwelle|VO2max))?[\s:|*]*(\d:\d\d)\s*[–-]\s*(\d:\d\d)")
_HUNDERT = re.compile(r"100\s?%\s?=\s?(\d:\d\d)")
# umgekehrt: „6:03/km = 100%“, „388 s/km (6:28) = 100%“
_HUNDERT_REV = re.compile(r"(?:(\d{3})\s?(?:s|sek)/km\s*\(\s*)?(\d:\d\d)(?:\s?/\s?km)?\)?\**\s?=\s?100\s?%")
# Schwelle in Sekunden: „Schwellenpace 388 s/km“, „Pace = 388 sek / (pace_pct / 100)“
_SCHWELLE_SEK = [
    re.compile(r"Schwelle\w*\s+(\d{3})\s?(?:s|sek)/km"),
    re.compile(r"(\d{3})\s?(?:s|sek)\s*/\s*\(\s*pace_pct"),
]
# %-der-Schwellengeschwindigkeit → Pace: „84–91 % (~7:05–7:42)“, „105% = 6:10“, „| 84–91% | 7:42–7:05/km |“
_P = r"(?<![\d,.])(\d{2,3})(?:\s?[–-]\s?(\d{2,3}))?\s?%"
_T = r"(?<!\d)(\d{1,2}:\d\d)(?:\s*[–-]\s*(\d{1,2}:\d\d))?"
_PROZ_PACE = re.compile(_P + r"(?!\s?FTP)\**\s*(?:=\s*|\(\s*)~?\s?" + _T)
_TAB_PROZ_PACE = re.compile(r"\|\s*\**" + _P + r"\**\s*\|\s*\**" + _T + r"\s?/km")
# umgekehrt: „~7:05–7:42 (84–91 %)“
_PACE_PROZ = re.compile(_T + r"(?:/km)?\s*\(\s*" + _P + r"\s*\)")
# Easy-Band ohne Prozentangabe, nur mit Label: „Easy ~7:05–7:42“, „Easy = ~7:05–7:42/km“, „Easy-Band ~…“
_EASY_BAND = re.compile(r"\bEasy(?:-Band)?\s*=?\s*~\s?(\d:\d\d)\s*[–-]\s*(\d:\d\d)(?!(?:/km)?\s*\(\s*\d)")
EASY_BAND_PCT = (84, 91)   # Planungsband Easy in % der Schwellengeschwindigkeit (R-3.5)
PACE_TOLERANZ_S = 3        # Rundung bei %-Umrechnung (75 % = 8:37, im Text 8:40)
# Offsets (Sekunden) zur Schwellenpace, aus profil.md „Herkunft“: (schnellere, langsamere Grenze – Reihenfolge wie im Text)
ZONEN_OFFSET = {"1": (57, 132), "2": (27, 57), "3": (-18, 12), "4": (-63, -18)}


def _sek(mmss: str) -> int:
    m, s = mmss.split(":")
    return int(m) * 60 + int(s)


def _mmss(sek: int) -> str:
    return f"{sek // 60}:{sek % 60:02d}"


def _paare(proz, watt, ftp, datei, nr):
    """proz/watt: (von, bis|None). Paarweise gegen ftp prüfen."""
    if (proz[1] is None) != (watt[1] is None):
        return []
    out = []
    for p, w in zip([x for x in proz if x], [x for x in watt if x]):
        erwartet = int(p) * ftp / 100
        if abs(int(w) - erwartet) > 2:
            out.append(Befund(datei, nr, f"{p} % FTP → {round(erwartet)} W erwartet, {w} W gefunden"))
    return out


def pruefe_abgeleitet(dateien: dict[str, str], kz: dict[str, str]) -> list[Befund]:
    """Prüft aus den Kennzahlen abgeleitete Werte: %FTP↔Watt, LIT-Watt, Laufzonen, 100-%-Basis,
    %-Bänder der Schwellengeschwindigkeit ↔ Pace (inkl. Easy-Band)."""
    ftp = int(kz["ftp_w"])
    lit_pct = int(kz["lit_rolle_pct"])
    lit_w = round(lit_pct * ftp / 100)
    schwelle = _sek(kz["schwellenpace"])
    befunde: list[Befund] = []
    for datei, text in dateien.items():
        in_zonen_tabelle = False
        for nr, zeile in enumerate(text.splitlines(), 1):
            if zeile.startswith("#"):
                in_zonen_tabelle = "laufzonen" in zeile.lower()
            elif zeile.startswith("|") and re.search(r"/km|\bPace\b", zeile, re.I) and "---" not in zeile:
                in_zonen_tabelle = True   # Kopfzeile einer Pace-Tabelle
            elif not zeile.strip():
                in_zonen_tabelle = False
            if HISTORIE in zeile:
                continue
            # 1. Prozent ↔ Watt
            pos = 0
            while (m := _PROZ_WATT.search(zeile, pos)):
                if (m.group(2) is None) != (m.group(4) is None):
                    # Bereich/Einzelwert passen nicht zusammen („106–112 % FTP → ~110 % FTP = 341W“):
                    # hinter dem % weitersuchen, damit der nächste %-Wert seine Watt bekommt
                    pos = zeile.index("%", m.end(2) if m.group(2) else m.end(1)) + 1
                    continue
                befunde += _paare(m.group(1, 2), m.group(3, 4), ftp, datei, nr)
                pos = m.end()
            for m in _TAB_PROZ_WATT.finditer(zeile):
                befunde += _paare(m.group(1, 2), m.group(3, 4), ftp, datei, nr)
            # 2. LIT-Watt
            if not re.search(r"55\s?%", zeile):
                for lm in _LIT.finditer(zeile):
                    ende = lm.end() + 40
                    em = _LIT_ENDE.search(zeile, lm.end(), ende)
                    if em:
                        ende = em.start()
                    wm = _WATT.search(zeile, lm.end(), ende)
                    if wm and zeile[max(0, wm.start() - 4):wm.start()] != "FTP " and abs(int(wm.group(1)) - lit_w) > 2:
                        befunde.append(Befund(datei, nr, f"LIT {lit_pct} % FTP → {lit_w} W erwartet, {wm.group(1)} W gefunden"))
                        break
            # 3. Laufzonen
            if "/km" in zeile or (in_zonen_tabelle and zeile.startswith("|")):
                for m in _ZONE.finditer(zeile):
                    lo_off, hi_off = ZONEN_OFFSET[m.group(1)]
                    for gef, off in ((m.group(2), lo_off), (m.group(3), hi_off)):
                        erw = schwelle + off
                        if abs(_sek(gef) - erw) > 1:
                            befunde.append(Befund(datei, nr, f"Z{m.group(1)} {gef}/km → {_mmss(erw)} erwartet (Schwellenpace {kz['schwellenpace']}), {gef} gefunden"))
            for m in _HUNDERT.finditer(zeile):
                if _sek(m.group(1)) != schwelle:
                    befunde.append(Befund(datei, nr, f"100 % = {m.group(1)} → Schwellenpace {kz['schwellenpace']} erwartet, {m.group(1)} gefunden"))
            for m in _HUNDERT_REV.finditer(zeile):
                sek, mmss = m.group(1, 2)
                if _sek(mmss) != schwelle or (sek and int(sek) != schwelle):
                    befunde.append(Befund(datei, nr, f"{m.group(0).strip('* ')} → Schwellenpace {kz['schwellenpace']} ({schwelle} s/km) erwartet"))
            for muster in _SCHWELLE_SEK:
                for m in muster.finditer(zeile):
                    if int(m.group(1)) != schwelle:
                        befunde.append(Befund(datei, nr, f"{m.group(1)} s/km → Schwellenpace {kz['schwellenpace']} = {schwelle} s/km erwartet"))
            # 4. %-Bänder der Schwellengeschwindigkeit ↔ Pace
            gesehen: set[tuple[int, int]] = set()
            for muster, pi, ti in ((_PROZ_PACE, (1, 2), (3, 4)), (_TAB_PROZ_PACE, (1, 2), (3, 4)), (_PACE_PROZ, (3, 4), (1, 2))):
                for m in muster.finditer(zeile):
                    if (m.start(), m.end()) in gesehen or m.group(*pi) == ("100", None):
                        continue   # „100% = m:ss“ prüft _HUNDERT
                    gesehen.add((m.start(), m.end()))
                    befunde += _pace_paare(m.group(*pi), m.group(*ti), schwelle, kz["schwellenpace"], datei, nr)
            for m in _EASY_BAND.finditer(zeile):
                befunde += _pace_paare(tuple(str(p) for p in EASY_BAND_PCT), m.group(1, 2), schwelle, kz["schwellenpace"], datei, nr)
    return befunde


def _pace_paare(proz, pace, schwelle: int, schwelle_txt: str, datei, nr):
    """proz/pace: (von, bis|None). Pace = Schwelle / (% / 100); Reihenfolge egal (höheres % = schneller)."""
    if (proz[1] is None) != (pace[1] is None):
        return []
    p = [int(x) for x in proz if x]
    if not all(40 <= x <= 140 for x in p):
        return []
    erwartet = sorted(round(schwelle * 100 / x) for x in p)
    gefunden = sorted(_sek(x) for x in pace if x)
    if all(abs(e - g) <= PACE_TOLERANZ_S for e, g in zip(erwartet, gefunden)):
        return []
    p_txt = "–".join(str(x) for x in p)
    return [Befund(datei, nr, f"{p_txt} % der Schwelle {schwelle_txt} → {'–'.join(_mmss(e) for e in erwartet)} erwartet, "
                              f"{'–'.join(_mmss(g) for g in gefunden)} gefunden")]


def kw_zeilen_ab(text: str, kw: int, today: date) -> str:
    """Wochenplan für den Check: vergangene Tage und alle Abschnitte außer '## Wochenplan' leeren.

    Zeilennummern bleiben erhalten (Leerzeilen statt Löschen).
    """
    montag = _week_monday(kw, today)
    out = []
    im_plan = False
    for zeile in text.splitlines():
        if zeile.startswith("#") and not zeile.startswith("###"):
            im_plan = zeile.startswith("## Wochenplan")
            out.append(zeile if im_plan else "")
            continue
        if not im_plan:
            out.append("")
            continue
        if zeile.startswith("|"):
            tag = zeile.strip().strip("|").split("|")[0].strip()
            if tag in TAGE and montag + timedelta(days=TAGE.index(tag)) < today:
                out.append("")
                continue
        out.append(zeile)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


# --- Abgelöste Begriffe, Verweise, Gesamtlauf ---------------------------------------------

ABGELOEST_UEBERSCHRIFT = "### Abgelöste Begriffe"


def lade_abgeloest(claude_md: str) -> list[tuple[str, str, str]]:
    """Liest die Tabelle unter '### Abgelöste Begriffe' in CLAUDE.md: (Begriff, ersetzt durch, seit)."""
    out = []
    im_block = False
    for zeile in claude_md.splitlines():
        if zeile.startswith("#"):
            im_block = zeile.startswith(ABGELOEST_UEBERSCHRIFT)
            continue
        if im_block and zeile.startswith("|"):
            z = [c.strip() for c in zeile.strip().strip("|").split("|")]
            if len(z) >= 3 and z[0] != "Begriff" and not set(z[0]) <= set("-: "):
                out.append((z[0], z[1], z[2]))
    return out


def pruefe_abgeloest(dateien: dict[str, str], begriffe: list[tuple[str, str, str]]) -> list[Befund]:
    """Findet abgelöste Begriffe (Wortgrenzen) außerhalb von 🕓-Zeilen und der Begriffs-Tabelle selbst."""
    befunde: list[Befund] = []
    muster = [(b, ers, seit, re.compile(r"\b" + re.escape(b) + r"\b")) for b, ers, seit in begriffe]
    for datei, text in dateien.items():
        in_tabelle = False
        for nr, zeile in enumerate(text.splitlines(), 1):
            if zeile.startswith("#"):
                in_tabelle = zeile.startswith(ABGELOEST_UEBERSCHRIFT)
            if in_tabelle or HISTORIE in zeile:
                continue
            for b, ers, seit, m in muster:
                if m.search(zeile):
                    befunde.append(Befund(datei, nr, f"abgelöster Begriff „{b}“ (seit {seit}) → {ers}"))
    return befunde


_BACKTICK = re.compile(r"`([^`\n]+)`")
_ENDUNG = re.compile(r"\.(?:md|py|zwo|json|html)$")
_ID = re.compile(r"(?<![\w.-])([RH])-(\d+\.\d+)\b")
_ID_UEBERSCHRIFT = re.compile(r"^###\s+([RH])-(\d+\.\d+)\b", re.M)
VERWEIS_BASEN = ("", ".claude/skills/coach/")


def _pfad_kandidat(tok: str) -> bool:
    """Backtick-Token, das wie ein Repo-Pfad aussieht. Punkt-Verzeichnisse (`.claude/…`) zählen mit,
    eine bloße Endung (`.zwo`) oder `./`, `../` nicht."""
    if tok.startswith(".") and not re.match(r"\.[\w-]+/", tok):
        return False
    return bool(_ENDUNG.search(tok)) and not re.search(r"[$…<\[*\s]", tok) and not tok.startswith("/") and "://" not in tok


def _ueberschrift_ids(root: Path, name: str, art: str) -> set[str] | None:
    f = root / name
    if not f.is_file():
        return None
    ids = {m.group(2) for m in _ID_UEBERSCHRIFT.finditer(f.read_text(encoding="utf-8")) if m.group(1) == art}
    return ids or None


def pruefe_verweise(dateien: dict[str, str], root: Path) -> list[Befund]:
    """Backtick-Pfade müssen existieren (außer hinter „erzeugt“ in derselben Zeile: Generator-Ausgabe);
    R-/H-Verweise brauchen eine Überschrift (erst nach der Migration), außer direkt vor „entfällt“."""
    befunde: list[Befund] = []
    r_ids = _ueberschrift_ids(root, "COACH_MEMORY.md", "R")
    h_ids = _ueberschrift_ids(root, "COACH_MEMORY_HINTERGRUND.md", "H")
    namen: set[str] | None = None   # Dateinamen im Repo, für Verweise ohne Verzeichnis (`profil.md`)
    for datei, text in dateien.items():
        for nr, zeile in enumerate(text.splitlines(), 1):
            if HISTORIE in zeile:
                continue
            erzeugt = zeile.find("erzeugt")
            for m in _BACKTICK.finditer(zeile):
                tok = m.group(1)
                if not _pfad_kandidat(tok):
                    continue
                if 0 <= erzeugt < m.start():
                    continue   # Ausgabe eines Generators („… erzeugt `docs/x.html`“), muss nicht im Repo liegen
                if tok.startswith(".") and not (root / tok.split("/")[0]).is_dir():
                    continue   # Punkt-Verzeichnis fehlt in dieser Kopie (z.B. ohne .superpowers) – nicht prüfbar
                kandidaten = [root / (b + tok) for b in VERWEIS_BASEN]
                if tok.endswith(".zwo"):
                    kandidaten.append(root / "Workout-Library" / Path(tok).name)
                if "/" not in tok:
                    if namen is None:
                        namen = {f.name for f in root.rglob("*") if f.is_file() and not {".git", ".superpowers"} & set(f.parts)}
                    if tok in namen:
                        continue
                if not any(k.is_file() for k in kandidaten):
                    befunde.append(Befund(datei, nr, f"Verweis `{tok}` existiert nicht"))
            if _ID_UEBERSCHRIFT.match(zeile):
                continue
            for m in _ID.finditer(zeile):
                art, nummer = m.groups()
                if zeile[m.end():].lstrip().startswith("entfällt"):
                    continue   # Hinweis auf eine bewusst freie Nummer („R-1.5 entfällt – in R-1.6 aufgegangen“)
                ids = r_ids if art == "R" else h_ids
                if ids is not None and nummer not in ids:
                    ziel = "COACH_MEMORY.md" if art == "R" else "COACH_MEMORY_HINTERGRUND.md"
                    befunde.append(Befund(datei, nr, f"Verweis {art}-{nummer}: keine Überschrift ### {art}-{nummer} in {ziel}"))
    if h_ids is not None:
        for nummer in sorted(h_ids):
            if r_ids is None or nummer not in r_ids:
                befunde.append(Befund("COACH_MEMORY_HINTERGRUND.md", 1, f"### H-{nummer} ohne passendes ### R-{nummer} in COACH_MEMORY.md"))
    return befunde


def kw_hinweis(claude_md: str, today: date) -> str | None:
    """Hinweis, wenn die 'Aktuelle KW'-Zeile in CLAUDE.md nicht die ISO-Woche von today nennt."""
    for zeile in claude_md.splitlines():
        if "Aktuelle KW" in zeile:
            m = re.search(r"\bKW\s?(\d{1,2})\b", zeile)
            heute = today.isocalendar().week
            if m and int(m.group(1)) != heute:
                return f"CLAUDE.md nennt als aktuelle KW{int(m.group(1))}, heute ist KW{heute}"
            return None
    return None


GEPRUEFT = [
    "CLAUDE.md", "COACH_MEMORY.md", ".claude/skills/coach/SKILL.md", ".claude/skills/coach/modules/*.md",
    "planung/checkins/ROUTINE.md", "athlete/profil.md", "planung/periodisierung.md",
    "planung/langfristplan.md", "planung/workout_index.md", "planung/kw*.md",
]
# nicht selbst auf Kennzahlen geprüft (alte Werte sind dort Absicht), aber Ziel der H-/R-Verweisprüfung
HOOK_AUSLOESER = ["COACH_MEMORY_HINTERGRUND.md"]


def _loest_check_aus(pfad: str) -> bool:
    """Berührt der (geänderte, gelöschte oder umbenannte) Pfad eine geprüfte Datei? Per Muster, nicht per
    Existenz – eine gelöschte Datei steht nicht mehr im Repo, ihr Fehlen bricht aber Verweise."""
    return any(fnmatch.fnmatch(pfad, m) for m in GEPRUEFT + HOOK_AUSLOESER)


def gepruefte_dateien(root: Path, today: date) -> dict[str, str]:
    """Inhalte aller geprüften Dateien (relativ zu root). Fehlende werden übersprungen;
    Wochenpläne nur ab der aktuellen Woche und nur der Wochenplan-Abschnitt ab heute."""
    heute_montag = today - timedelta(days=today.weekday())
    out: dict[str, str] = {}
    for muster in GEPRUEFT:
        for f in sorted(root.glob(muster)):
            if not f.is_file():
                continue
            rel = f.relative_to(root).as_posix()
            text = f.read_text(encoding="utf-8")
            km = re.fullmatch(r"planung/kw(\d+)\.md", rel)
            if km:
                kw = int(km.group(1))
                if _week_monday(kw, today) < heute_montag:
                    continue
                text = kw_zeilen_ab(text, kw, today)
            out[rel] = text
    return out


def pruefe_repo(root: Path, today: date) -> tuple[list[Befund], list[str]]:
    dateien = gepruefte_dateien(root, today)
    kz = lade_kennzahlen((root / "athlete" / "profil.md").read_text(encoding="utf-8"))
    claude_md = dateien.get("CLAUDE.md", "")
    befunde = (
        pruefe_kennzahlen(dateien, kz)
        + pruefe_abgeleitet(dateien, kz)
        + pruefe_abgeloest(dateien, lade_abgeloest(claude_md))
        + pruefe_verweise(dateien, root)
    )
    hinweis = kw_hinweis(claude_md, today)
    return befunde, [hinweis] if hinweis else []


def _ist_commit(befehl: str) -> bool:
    """Enthält der Shell-Befehl ein `git [Optionen] commit`? (Fail-safe: lieber zu viel erkennen.)"""
    for segment in re.split(r"&&|\|\||[;|\n]", befehl):
        try:
            tok = shlex.split(segment)
        except ValueError:
            tok = segment.split()
        for i, t in enumerate(tok):
            if t != "git":
                continue
            j = i + 1
            while j < len(tok) and tok[j].startswith("-"):
                j += 2 if tok[j] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1
            if j < len(tok) and tok[j] == "commit":
                return True
    return False


def hook(stdin_json: str, root: Path, today: date, status: Callable[[], list[str]]) -> tuple[int, str]:
    """PreToolUse-Hook auf Bash: (0, "") = durchlassen, (2, Meldung) = `git commit` blockieren."""
    try:
        befehl = json.loads(stdin_json)["tool_input"]["command"]
    except (ValueError, KeyError, TypeError):
        return 0, ""
    if not isinstance(befehl, str) or not _ist_commit(befehl):
        return 0, ""
    pfade = status()
    if not any(_loest_check_aus(p) for p in pfade):
        return 0, ""
    try:
        befunde, _ = pruefe_repo(root, today)
    except Exception as e:  # fail closed: eine geprüfte Datei ist betroffen
        return 2, f"Konsistenz-Check abgestürzt ({type(e).__name__}: {e}) – Commit blockiert. Check reparieren, dann erneut committen."
    if not befunde:
        return 0, ""
    zeilen = [f"[WIDERSPRUCH] {b.datei}:{b.zeile} – {b.text}" for b in befunde]
    return 2, "\n".join(
        ["Commit blockiert: die geprüften Dateien enthalten Widersprüche."] + zeilen
        + ["Den Wert an jeder genannten Stelle korrigieren oder die einzige Quelle ändern "
           "(Kennzahlen-Block in athlete/profil.md bzw. Begriffs-Tabelle in CLAUDE.md), dann erneut committen."]
    )


def status_pfade(roh: str) -> list[str]:
    """Pfade aus `git status --porcelain=v1 -z` (bei Umbenennung/Kopie neuer und alter Pfad)."""
    felder = roh.split("\0")
    out, i = [], 0
    while i < len(felder):
        f = felder[i]
        i += 1
        if len(f) < 4:
            continue
        out.append(f[3:])
        if f[0] in "RC" and i < len(felder):
            if felder[i]:
                out.append(felder[i])   # alter Pfad
            i += 1
    return out


def _git_status(root: Path) -> list[str]:
    try:
        r = subprocess.run(["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
                           cwd=root, capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return []
    return status_pfade(r.stdout)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Konsistenz-Check der Wissensstruktur")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent))
    ap.add_argument("--today", default=None, help="YYYY-MM-DD (Test)")
    ap.add_argument("--hook", action="store_true", help="PreToolUse-Hook: JSON auf stdin, Exit 2 blockiert")
    args = ap.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else date.today()
    if args.hook:
        root = Path(args.root)
        code, meldung = hook(sys.stdin.read(), root, today, lambda: _git_status(root))
        if meldung:
            print(meldung, file=sys.stderr)
        return code
    befunde, hinweise = pruefe_repo(Path(args.root), today)
    for b in befunde:
        print(f"[WIDERSPRUCH] {b.datei}:{b.zeile} – {b.text}")
    for h in hinweise:
        print(f"[HINWEIS] {h}")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
