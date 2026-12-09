"""Regelinventar: Zerlegung der Wissensdateien und Nachweis ohne Regelverlust."""
from pathlib import Path

from tools.regelinventar import Einheit, lies_inventar, nachweis, schreibe_inventar, zerlege

TEXT = (
    "# Titel\n"          # 1
    "\n"                 # 2
    "Absatz Zeile a\n"   # 3
    "Absatz Zeile b\n"   # 4
    "- Punkt eins\n"     # 5
    "- Punkt zwei\n"     # 6
    "| A | B |\n"        # 7 Kopf
    "|---|---|\n"        # 8
    "| a1 | b1 |\n"      # 9
    "| a2 | b2 |\n"      # 10
)


def zeile(i, ziel, art, text="Beispiel"):
    return {"id": i, "quelle": "CLAUDE.md:1", "text": text, "ziel": ziel, "art": art}


def schreibe(root: Path, name: str, inhalt: str):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(inhalt, encoding="utf-8")


def test_zerlege_absatz_liste_tabelle():
    einheiten = zerlege("x.md", TEXT)
    assert [e.zeile for e in einheiten] == [3, 5, 6, 9, 10]
    assert einheiten[0].text == "Absatz Zeile a Absatz Zeile b"
    assert einheiten[1].text == "Punkt eins"
    assert einheiten[3].text == "| a1 | b1 |"


def test_zerlege_listenpunkt_mit_folgezeile():
    einheiten = zerlege("x.md", "- Punkt\n  weiter\n- Zwei\n")
    assert [e.text for e in einheiten] == ["Punkt weiter", "Zwei"]


def test_zerlege_hash_ohne_leerzeichen_ist_einheit():
    einheiten = zerlege("x.md", "# Titel\n\n#1 Punkt\n\n#hashtag\n")
    assert [e.text for e in einheiten] == ["#1 Punkt", "#hashtag"]


def test_zerlege_codeblock_ist_eine_einheit():
    text = "Davor\n\n```bash\n# kommentar\n---\n- x\n| a |\n\nnoch\n```\nDanach\n"
    einheiten = zerlege("x.md", text)
    assert [e.zeile for e in einheiten] == [1, 3, 11]
    block = einheiten[1].text
    for teil in ("```bash", "# kommentar", "---", "- x", "| a |", "noch"):
        assert teil in block


def test_zerlege_ids_fortlaufend_ueber_quellen():
    a = zerlege("a.md", "Eins\n\nZwei\n")
    b = zerlege("b.md", "Drei\n", start=len(a) + 1)
    assert [e.id for e in a + b] == ["I-0001", "I-0002", "I-0003"]
    assert b[0].quelle == "b.md"


def test_nachweis_ohne_ziel(tmp_path):
    befunde = nachweis([zeile("I-0001", "", "")], tmp_path)
    assert any("I-0001" in b and "Ziel" in b for b in befunde)


def test_nachweis_unbekannte_art(tmp_path):
    schreibe(tmp_path, "COACH_MEMORY.md", "### R-1.1 Regel\n")
    befunde = nachweis([zeile("I-0001", "R-1.1", "Quatsch")], tmp_path)
    assert any("Art" in b for b in befunde)
    assert nachweis([zeile("I-0001", "R-1.1", "Regel")], tmp_path) == []


def test_nachweis_hintergrund_nicht_woertlich(tmp_path):
    schreibe(tmp_path, "COACH_MEMORY_HINTERGRUND.md", "### H-1.1 Titel\n\nAnderer Text.\n")
    befunde = nachweis([zeile("I-0001", "H-1.1", "Hintergrund", "Der echte Satz")], tmp_path)
    assert any("wörtlich" in b for b in befunde)


def test_nachweis_hintergrund_woertlich_mit_umbruch_ok(tmp_path):
    schreibe(tmp_path, "COACH_MEMORY_HINTERGRUND.md", "### H-1.1 Titel\n\nDer echte\nSatz steht hier.\n")
    assert nachweis([zeile("I-0001", "H-1.1", "Hintergrund", "Der echte Satz")], tmp_path) == []


def test_nachweis_duplikat_kette_ok(tmp_path):
    schreibe(tmp_path, "COACH_MEMORY.md", "### R-1.1 Regel\n")
    inv = [zeile("I-0001", "R-1.1", "Regel"), zeile("I-0002", "I-0001", "Duplikat"),
           zeile("I-0003", "I-0002", "Duplikat")]
    assert nachweis(inv, tmp_path) == []


def test_nachweis_duplikat_ungueltig(tmp_path):
    inv = [zeile("I-0001", "", "Regel"), zeile("I-0002", "I-0001", "Duplikat"),
           zeile("I-0003", "I-0099", "Duplikat"), zeile("I-0004", "I-0004", "Duplikat")]
    befunde = nachweis(inv, tmp_path)
    assert any(b.startswith("I-0002") for b in befunde)
    assert any(b.startswith("I-0003") for b in befunde)
    assert any(b.startswith("I-0004") for b in befunde)


def test_nachweis_regel_id_fehlt(tmp_path):
    schreibe(tmp_path, "COACH_MEMORY.md", "### R-1.1 Regel\n")
    befunde = nachweis([zeile("I-0001", "R-9.9", "Regel")], tmp_path)
    assert any("R-9.9" in b for b in befunde)


def test_nachweis_datei_ziel(tmp_path):
    schreibe(tmp_path, "athlete/profil.md", "x\n")
    assert nachweis([zeile("I-0001", "athlete/profil.md", "Profil")], tmp_path) == []
    befunde = nachweis([zeile("I-0001", "athlete/fehlt.md", "Profil")], tmp_path)
    assert any("fehlt.md" in b for b in befunde)


def test_roundtrip_schreibe_lies(tmp_path):
    einheiten = [Einheit("I-0001", "CLAUDE.md", 7, "| a | b |"), Einheit("I-0002", "x.md", 3, "Text")]
    ziel = tmp_path / "inv.md"
    schreibe_inventar(einheiten, ziel)
    inv = lies_inventar(ziel)
    assert inv == [
        {"id": "I-0001", "quelle": "CLAUDE.md:7", "text": "| a | b |", "ziel": "", "art": ""},
        {"id": "I-0002", "quelle": "x.md:3", "text": "Text", "ziel": "", "art": ""},
    ]
