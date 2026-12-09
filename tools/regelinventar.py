"""Regelinventar: jede Aussage der Wissensdateien bekommt ein Ziel (kein Regelverlust).

`erzeugen` zerlegt die Quellen in Einheiten (Absatz, Listenpunkt, Tabellenzeile) und schreibt
das Inventar mit leeren Spalten Ziel/Art. `nachweis` prüft, dass jede Zeile ein gültiges Ziel hat.

Ziel-Formen: Regel-ID (`R-1.3` in COACH_MEMORY.md), Hintergrund-ID (`H-1.3` in
COACH_MEMORY_HINTERGRUND.md), Repo-Pfad (Datei muss existieren) oder bei Art `Duplikat`
eine andere Inventar-ID (`I-0042`). Mehrere Ziele mit Komma trennen.
"""
import glob
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INVENTAR = "docs/superpowers/specs/2026-12-09-regelinventar.md"
ARTEN = {"Regel", "Hintergrund", "Kennzahl", "Skill", "Profil", "Routine", "Duplikat",
         "Gestrichen (Stefan)"}
FESTE_QUELLEN = ["CLAUDE.md", "COACH_MEMORY.md", "athlete/profil.md", ".claude/skills/coach/SKILL.md"]
MODULE_GLOB = ".claude/skills/coach/modules/*.md"
ROUTINE_ALT = "planung/checkins/routine_alt.md"
QUELLEN = FESTE_QUELLEN + sorted(glob.glob(str(ROOT / MODULE_GLOB))) + [ROUTINE_ALT]
QUELLEN[len(FESTE_QUELLEN):-1] = [str(Path(p).relative_to(ROOT))
                                  for p in QUELLEN[len(FESTE_QUELLEN):-1]]

UEBERSCHRIFT = re.compile(r"^#{1,6}(\s|$)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
LISTE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
TRENNER = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
TABELLEN_TRENNER = re.compile(r"^\s*\|?[\s:|-]*-[\s:|-]*\|?\s*$")


@dataclass
class Einheit:
    id: str
    quelle: str
    zeile: int
    text: str


def _norm(s: str) -> str:
    return " ".join(s.split())


def zerlege(pfad: str, text: str, start: int = 1) -> list[Einheit]:
    """Zerlegt `text` in Einheiten; IDs ab `I-{start:04d}` fortlaufend."""
    zeilen = text.splitlines()
    roh: list[tuple[int, str]] = []
    aktuell: tuple[int, str, list[str]] | None = None  # (Zeile, Art, Teile)

    def abschluss():
        nonlocal aktuell
        if aktuell:
            roh.append((aktuell[0], _norm(" ".join(aktuell[2]))))
        aktuell = None

    fence: tuple[str, int, int, list[str]] | None = None  # (Zeichen, Länge, Startzeile, Zeilen)
    for i, z in enumerate(zeilen, 1):
        s = z.strip()
        if fence:
            fence[3].append(z)
            m = FENCE.match(z)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and s == m.group(1):
                roh.append((fence[2], _norm(" ".join(fence[3]))))
                fence = None
            continue
        m = FENCE.match(z)
        if m:
            abschluss()
            fence = (m.group(1)[0], len(m.group(1)), i, [z])
            continue
        if not s or UEBERSCHRIFT.match(s) or TRENNER.match(z):
            abschluss()
        elif s.startswith("|"):
            abschluss()
            naechste = zeilen[i].strip() if i < len(zeilen) else ""
            ist_kopf = naechste.startswith("|") and TABELLEN_TRENNER.match(naechste) is not None
            if not (ist_kopf or TABELLEN_TRENNER.match(s)):
                roh.append((i, s))
        elif LISTE.match(z):
            abschluss()
            aktuell = (i, "liste", [LISTE.sub("", z, count=1)])
        elif aktuell and aktuell[1] == "liste" and z[0] in " \t":
            aktuell[2].append(s)
        elif aktuell and aktuell[1] == "absatz":
            aktuell[2].append(s)
        else:
            abschluss()
            aktuell = (i, "absatz", [s])
    abschluss()
    if fence:  # nicht geschlossener Block: trotzdem als eine Einheit erhalten
        roh.append((fence[2], _norm(" ".join(fence[3]))))
        roh.sort(key=lambda r: r[0])
    return [Einheit(f"I-{start + n:04d}", pfad, zl, t) for n, (zl, t) in enumerate(roh)]


def sammle(root: Path) -> list[Einheit]:
    """Alle Quellen unter `root`; fehlende Quellen werden mit Hinweis übersprungen."""
    alle: list[Einheit] = []
    for q in QUELLEN:
        p = root / q
        if not p.is_file():
            print(f"Hinweis: Quelle fehlt, übersprungen: {q}")
            continue
        alle += zerlege(q, p.read_text(encoding="utf-8"), start=len(alle) + 1)
    return alle


def _esc(s: str) -> str:
    return s.replace("|", "\\|")


def schreibe_inventar(einheiten: list[Einheit], ziel: Path) -> None:
    zeilen = ["# Regelinventar", "",
              "| ID | Quelle:Zeile | Text | Ziel | Art |", "|---|---|---|---|---|"]
    for e in einheiten:
        zeilen.append(f"| {e.id} | {e.quelle}:{e.zeile} | {_esc(e.text)} |  |  |")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text("\n".join(zeilen) + "\n", encoding="utf-8")


def lies_inventar(pfad: Path) -> list[dict]:
    inv = []
    for z in pfad.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*I-\d+\s*\|", z):
            continue
        zellen = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", z)[1:-1]]
        zellen += [""] * (5 - len(zellen))
        inv.append(dict(zip(("id", "quelle", "text", "ziel", "art"), zellen[:5])))
    return inv


def _hat_id(datei: Path, kennung: str) -> bool:
    if not datei.is_file():
        return False
    muster = re.compile(rf"^#+\s+{re.escape(kennung)}(?=\s|$)", re.M)
    return muster.search(datei.read_text(encoding="utf-8")) is not None


def _ziel_befund(ziel: str, root: Path) -> str | None:
    """Prüft ein einzelnes Ziel (Regel-ID, Hintergrund-ID oder Pfad); None = gültig."""
    if re.fullmatch(r"R-\d+\.\d+", ziel):
        return None if _hat_id(root / "COACH_MEMORY.md", ziel) else f"Regel-ID {ziel} fehlt in COACH_MEMORY.md"
    if re.fullmatch(r"H-\d+\.\d+", ziel):
        ok = _hat_id(root / "COACH_MEMORY_HINTERGRUND.md", ziel)
        return None if ok else f"Hintergrund-ID {ziel} fehlt in COACH_MEMORY_HINTERGRUND.md"
    datei = ziel.split("#")[0]
    return None if (root / datei).is_file() else f"Ziel-Datei {ziel} existiert nicht"


def nachweis(inventar: list[dict], root: Path) -> list[str]:
    """Befunde (leere Liste = jede Aussage hat ein gültiges Ziel)."""
    nach_id = {z["id"]: z for z in inventar}
    befunde: list[str] = []
    hintergrund = root / "COACH_MEMORY_HINTERGRUND.md"
    hg_text = _norm(hintergrund.read_text(encoding="utf-8")) if hintergrund.is_file() else None

    def duplikat_ok(z: dict, besucht: tuple = ()) -> bool:
        if z["art"] == "Duplikat":
            ziele = [t.strip() for t in z["ziel"].split(",") if t.strip()]
            return bool(ziele) and all(
                t in nach_id and t not in besucht and z["id"] not in besucht
                and duplikat_ok(nach_id[t], besucht + (z["id"],)) for t in ziele)
        return bool(z["ziel"].strip()) and z["art"] in ARTEN and _gueltig(z)

    def _gueltig(z: dict) -> bool:
        if z["art"] == "Gestrichen (Stefan)":
            return True
        return all(_ziel_befund(t.strip(), root) is None for t in z["ziel"].split(",") if t.strip())

    for z in inventar:
        zid, ziel, art = z["id"], z["ziel"].strip(), z["art"].strip()
        if not ziel:
            befunde.append(f"{zid}: kein Ziel ({z['quelle']})")
            continue
        if art not in ARTEN:
            befunde.append(f"{zid}: Art '{art}' unbekannt ({z['quelle']})")
            continue
        if art == "Duplikat":
            if not duplikat_ok(z):
                befunde.append(f"{zid}: Duplikat-Ziel '{ziel}' verweist nicht auf eine Zeile mit gültigem Ziel")
            continue
        if art == "Gestrichen (Stefan)":
            continue
        for t in (t.strip() for t in ziel.split(",") if t.strip()):
            problem = _ziel_befund(t, root)
            if problem:
                befunde.append(f"{zid}: {problem}")
        if art == "Hintergrund" and (hg_text is None or _norm(z["text"]) not in hg_text):
            befunde.append(f"{zid}: Text steht nicht wörtlich in COACH_MEMORY_HINTERGRUND.md")
    return befunde


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in ("erzeugen", "nachweis"):
        print("Aufruf: python3 -m tools.regelinventar erzeugen|nachweis")
        return 2
    ziel = ROOT / INVENTAR
    if argv[1] == "erzeugen":
        einheiten = sammle(ROOT)
        schreibe_inventar(einheiten, ziel)
        print(f"{len(einheiten)} Einheiten -> {INVENTAR}")
        return 0
    befunde = nachweis(lies_inventar(ziel), ROOT)
    for b in befunde:
        print(b)
    print(f"{len(befunde)} Befunde" if befunde else "Nachweis OK: jede Aussage hat ein gültiges Ziel")
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
