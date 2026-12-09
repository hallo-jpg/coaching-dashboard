"""Konsistenz-Check: Kennzahlen im Repo gegen den Kennzahlen-Block in athlete/profil.md.

Die Kennzahlen (FTP, Gewicht, Schwellenpace, …) stehen nur dort; alle anderen Dateien
zitieren. Dieser Check findet gekennzeichnete Nennungen ("FTP 305", "LTHR 179") mit
abweichendem Wert. Zeilen mit dem Marker 🕓 sind bewusst Historie und werden übersprungen.
Schlüssel ohne verlässliches Label (kraft_modell, kadenz_ziel) haben kein Muster.
"""
import re
from dataclasses import dataclass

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
