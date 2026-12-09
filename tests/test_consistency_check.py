"""Tests für consistency_check.py – Kennzahlen gegen den Kennzahlen-Block in athlete/profil.md."""
import pytest

from consistency_check import Befund, lade_kennzahlen, pruefe_kennzahlen

PROFIL = """# Profil

## Kennzahlen (einzige Quelle – alle anderen Dateien zitieren nur)

| Schlüssel | Wert | gültig seit | Bedeutung |
|---|---|---|---|
| ftp_w | 310 | 2026-11-29 | FTP in Watt |
| gewicht_kg | 93,6 | 2026-09-20 | Körpergewicht |
| schwellenpace | 6:28 | 2026-09-20 | Schwellenpace |
| lthr | 185 | 2026-09-20 | LTHR |
| hfmax | 205 | 2026-09-20 | HFmax |
| easy_cap | 165 | 2026-09-28 | Easy-Cap |
| offset_rolle | 1,00 | 2026-11-29 | Offset |
| lit_rolle_pct | 60 | 2026-12-09 | LIT-Anteil |
| kraft_modell | L+O | 2026-11-29 | Kraftmodell |
| kadenz_ziel | 165–170 | 2026-09-20 | Kadenz |
| ftp_baseline_w | 300 | 2026-10-01 | Baseline |

## Nächster Abschnitt
"""


@pytest.fixture
def kz():
    return lade_kennzahlen(PROFIL)


def befunde(kz, text, datei="x.md"):
    return pruefe_kennzahlen({datei: text}, kz)


def test_lade_kennzahlen(kz):
    assert kz["ftp_w"] == "310"
    assert kz["schwellenpace"] == "6:28"
    assert kz["kadenz_ziel"] == "165–170"


def test_lade_kennzahlen_fehlt():
    with pytest.raises(ValueError, match="Kennzahlen-Block fehlt"):
        lade_kennzahlen("# Profil\n\nnichts\n")
    with pytest.raises(ValueError, match="Kennzahlen-Block fehlt"):
        lade_kennzahlen(PROFIL.replace("| lthr | 185 | 2026-09-20 | LTHR |\n", ""))


def test_ftp_abweichung(kz):
    b = befunde(kz, "Wattvorgabe: bis zum Baseline-Test alte Zonen FTP 305; danach neue FTP")
    assert len(b) == 1
    assert "305" in b[0].text and "310" in b[0].text and "ftp_w" in b[0].text
    assert str(b[0]) == f"x.md:1 – {b[0].text}"


def test_ftp_passt(kz):
    assert befunde(kz, "→ **FTP 310W** gesetzt") == []


def test_ftp_keine_kennzahl(kz):
    assert befunde(kz, "FTP-Test So 29.11. ✅ (10min 331W") == []
    assert befunde(kz, "FTP + 5km **KW05/27**") == []


def test_ftp_baseline(kz):
    assert befunde(kz, "FTP-Baseline KW40 ✅ 300W") == []
    b = befunde(kz, "FTP-Baseline KW40 305W")
    assert len(b) == 1 and "ftp_baseline_w" in b[0].text


def test_historie_marker(kz):
    assert befunde(kz, "🕓 vorher FTP 305W (4iiii)") == []


def test_schwellenpace_lthr_easycap(kz):
    text = "Schwellenpace 6:30/km\nLTHR 179\nEasy-Cap **160 bpm**"
    b = befunde(kz, text)
    assert len(b) == 3
    assert [x.zeile for x in b] == [1, 2, 3]


def test_kraft_modell(kz):
    assert befunde(kz, "2× pro Woche Kraft A + B") == []


def test_gewicht(kz):
    assert befunde(kz, "**93,6 kg**") == []
    assert len(befunde(kz, "**94,1 kg**")) == 1
    assert befunde(kz, "3,31 W/kg und 2 KH bis 10 kg") == []


def test_weitere_schluessel(kz):
    assert befunde(kz, "HFmax 205") == [] and len(befunde(kz, "HFmax 200")) == 1
    assert befunde(kz, "Offset Rolle ÷ XCadey = **1,00**") == []
    assert len(befunde(kz, "Offset Rolle ÷ XCadey = 1,05")) == 1


def test_kennzahlen_block_ausgenommen(kz):
    assert pruefe_kennzahlen({"athlete/profil.md": PROFIL.replace("FTP in Watt", "FTP 999")}, kz) == []


def test_prozent_umrechnung_ist_keine_nennung(kz):
    assert befunde(kz, "~55% FTP = 174W") == []
    assert befunde(kz, "60–72% HFmax = 123–148 bpm") == []
    assert len(befunde(kz, "FTP = 305")) == 1
