"""Konsistenz-Check: Kennzahlen im Repo gegen den Kennzahlen-Block in athlete/profil.md.

Die Kennzahlen (FTP, Gewicht, Schwellenpace, …) stehen nur dort; alle anderen Dateien
zitieren. Dieser Check findet gekennzeichnete Nennungen ("FTP 305", "LTHR 179") mit
abweichendem Wert. Zeilen mit dem Marker 🕓 sind bewusst Historie und werden übersprungen.
Schlüssel ohne verlässliches Label (kraft_modell, kadenz_ziel) haben kein Muster.
"""
import re
from dataclasses import dataclass
from datetime import date, timedelta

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
    "gewicht_kg": re.compile(r"(?<![\d,])(\d{2,3},\d)\s*kg\b(?!/)"),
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
_WATT = re.compile(r"(?<![\d,.])(\d{3})\s?W\b")
_ZONE = re.compile(r"Z([1-4])[\s:|*]*(\d:\d\d)\s*[–-]\s*(\d:\d\d)")
_HUNDERT = re.compile(r"100\s?%\s?=\s?(\d:\d\d)")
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
    """Prüft aus den Kennzahlen abgeleitete Werte: %FTP↔Watt, LIT-Watt, Laufzonen."""
    ftp = int(kz["ftp_w"])
    lit_pct = int(kz["lit_rolle_pct"])
    lit_w = round(lit_pct * ftp / 100)
    schwelle = _sek(kz["schwellenpace"])
    befunde: list[Befund] = []
    for datei, text in dateien.items():
        in_zonen_tabelle = False
        for nr, zeile in enumerate(text.splitlines(), 1):
            if zeile.startswith("#"):
                in_zonen_tabelle = False
            if HISTORIE in zeile:
                continue
            # 1. Prozent ↔ Watt
            for m in _PROZ_WATT.finditer(zeile):
                befunde += _paare(m.group(1, 2), m.group(3, 4), ftp, datei, nr)
            for m in _TAB_PROZ_WATT.finditer(zeile):
                befunde += _paare(m.group(1, 2), m.group(3, 4), ftp, datei, nr)
            # 2. LIT-Watt
            if not re.search(r"55\s?%", zeile):
                for lm in _LIT.finditer(zeile):
                    wm = _WATT.search(zeile, lm.end(), lm.end() + 40)
                    if wm and zeile[max(0, wm.start() - 4):wm.start()] != "FTP " and abs(int(wm.group(1)) - lit_w) > 2:
                        befunde.append(Befund(datei, nr, f"LIT {lit_pct} % FTP → {lit_w} W erwartet, {wm.group(1)} W gefunden"))
                        break
            # 3. Laufzonen
            if "/km" in zeile or zeile.startswith("|"):
                for m in _ZONE.finditer(zeile):
                    lo_off, hi_off = ZONEN_OFFSET[m.group(1)]
                    for gef, off in ((m.group(2), lo_off), (m.group(3), hi_off)):
                        erw = schwelle + off
                        if abs(_sek(gef) - erw) > 1:
                            befunde.append(Befund(datei, nr, f"Z{m.group(1)} {gef}/km → {_mmss(erw)} erwartet (Schwellenpace {kz['schwellenpace']}), {gef} gefunden"))
            for m in _HUNDERT.finditer(zeile):
                if _sek(m.group(1)) != schwelle:
                    befunde.append(Befund(datei, nr, f"100 % = {m.group(1)} → Schwellenpace {kz['schwellenpace']} erwartet, {m.group(1)} gefunden"))
    return befunde


def kw_zeilen_ab(text: str, kw: int, today: date) -> str:
    """Wochenplan für den Check: vergangene Tage und alle Abschnitte außer '## Wochenplan' leeren.

    Zeilennummern bleiben erhalten (Leerzeilen statt Löschen).
    """
    montag = _week_monday(kw, today)
    out = []
    im_plan = False
    for zeile in text.splitlines():
        if zeile.startswith("#"):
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
