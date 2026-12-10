"""Tests für consistency_check.py – Kennzahlen gegen den Kennzahlen-Block in athlete/profil.md."""
import pytest

from datetime import date

import shutil
from pathlib import Path

from consistency_check import (
    GEPRUEFT, Befund, gepruefte_dateien, hook, kw_hinweis, kw_zeilen_ab, lade_abgeloest, lade_kennzahlen, main,
    pruefe_abgeleitet, pruefe_abgeloest, pruefe_kennzahlen, pruefe_repo, pruefe_verweise,
    status_pfade,
)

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
    assert befunde(kz, "| **Gewicht** | **93,6 kg** | Ø 30d |") == []
    assert len(befunde(kz, "| **Gewicht** | **94,1 kg** | Ø 30d |")) == 1
    assert befunde(kz, "3,31 W/kg und 2 KH bis 10 kg") == []


def test_gewicht_nur_mit_label(kz):
    """B2: nur gekennzeichnete Gewichtsnennungen – eine Kurzhantel mit 12,5 kg ist kein Körpergewicht."""
    assert befunde(kz, "2 KH 12,5 kg statt 10 kg") == []
    assert befunde(kz, "Rucksack 12,5 kg") == []
    # die echten Stellen: Profilzeile, CLAUDE.md-Kopf (nach W/kg), W/kg-Zeile (nach Watt)
    assert len(befunde(kz, "| **Gewicht** | **94,1 kg** | Ø der Messungen |")) == 1
    assert len(befunde(kz, "· 3,31 W/kg · **94,1 kg** (Ø 30d aus intervals.icu")) == 1
    assert len(befunde(kz, "| **W/kg** | 3,31 | bei 310W / 94,1kg |")) == 1
    assert befunde(kz, "· 3,31 W/kg · **93,6 kg** (Ø 30d aus intervals.icu") == []
    assert befunde(kz, "| **W/kg** | 3,31 | bei 310W / 93,6kg |") == []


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


# --- Task 5: abgeleitete Werte ---

def _abg(zeilen, kz):
    return pruefe_abgeleitet({"x.md": zeilen}, kz)


def test_prozent_watt_passt(kz):
    assert _abg("LIT auf der Rolle mit **60 % FTP** (bei FTP 310 = **186W**)", kz) == []


def test_prozent_watt_falsch(kz):
    b = _abg("mit **60% FTP = 180W** planen", kz)
    assert len(b) == 1
    assert "186" in b[0].text and "180" in b[0].text


def test_prozent_watt_bereich_dann_einzelwert(kz):
    """B1: „106–112 % FTP → ~110 % FTP = 341W“ – der Bereich darf den Einzelwert nicht verschlucken."""
    assert _abg("HIT_EB 106–112 % FTP → ~110 % FTP = 341W", kz) == []
    b = _abg("HIT_EB 106–112 % FTP → ~110 % FTP = 350W", kz)
    assert len(b) == 1 and "110 % FTP" in b[0].text and "350" in b[0].text
    # der Bereich wird nicht als Einzelwert „112 %“ neu gelesen
    assert _abg("106–112 % FTP → 341W", kz) == []


def test_zielwatt_tabelle(kz):
    ok = "| SwSp (Sweetspot) | 89% | 276W | 85–95rpm |\n| HIT_EB (VO2max Dauer) | 106–112% | 329–347W | 100–110rpm |"
    assert _abg(ok, kz) == []
    assert len(_abg("| MIT (Schwelle) | 101% | 305W | frei |", kz)) == 1
    assert _abg("| LIT (Grundlage) | **60%** | **186W** | frei |", kz) == []


def test_lit_zeile(kz):
    assert _abg("| Do | 🚴 LIT 45min–2h – 186W (Rolle) | 72 |", kz) == []
    assert len(_abg("| Mo | 🚴 LIT 1h – 180W (Rolle) |", kz)) == 1
    assert _abg("Beine schwer: 55 % (170W)", kz) == []
    assert _abg("🕓 LIT 1h – 180W (alt)", kz) == []


def test_keine_ftp_prozente(kz):
    assert _abg("Dateien innerhalb ±0,6 % (Gesamt-Ø 214,0 vs. 213,3W)", kz) == []
    assert _abg("~48 % KH", kz) == []


def test_laufzonen(kz):
    ok = "Z1 7:25–8:40 · Z2 6:55–7:25 · Z3 6:10–6:40 · Z4 5:25–6:10 /km"
    assert _abg(ok, kz) == []
    assert len(_abg("Z4 5:20–6:10/km", kz)) == 1
    assert _abg("100% = 6:28/km", kz) == []
    assert len(_abg("100% = 6:03/km", kz)) == 1


# --- Task 9 Fix: Schwellenpace in %-Bändern, umgekehrter 100-%-Satz, benannte Zonenzeilen ---

def test_pace_prozent_band_passt(kz):
    assert _abg("**Easy:** Planungsband 84–91 % (~7:05–7:42), HF-Cap 165", kz) == []
    assert _abg("Easy und Longrun-Grundteil mit Pace **84–91 % (~7:05–7:42)**", kz) == []
    assert _abg("**Schwelle:** 97–105% (6:10–6:40) · **VO2max:** 105–119% (5:25–6:10)", kz) == []
    assert _abg("75–87% = 8:40–7:25 (Zone Z1 Easy; Planungsband Easy 84–91 %, R-3.5), 105% = 6:10, 119% = 5:25.", kz) == []
    assert _abg("  Easy ~7:05–7:42 (84–91 %) @ HF 155–165, die HF entscheidet", kz) == []


def test_pace_prozent_band_falsch(kz):
    b = _abg("Planungsband 84–91 % (~7:00–7:42)", kz)
    assert len(b) == 1 and "84–91" in b[0].text and "7:00" in b[0].text
    assert len(_abg("VO2max: 105% = 6:20", kz)) == 1
    assert len(_abg("  Easy ~7:05–7:30 (84–91 %) @ HF 155–165", kz)) == 1
    assert len(_abg("**Schwelle:** 97–105% (6:00–6:30)", kz)) == 1


def test_pace_prozent_band_keine_zonendefinition(kz):
    assert _abg("- 15m 88-91% Pace · Zielpace 5:30–5:40/km", kz) == []
    assert _abg("SwSp 89 % FTP (4:00 min Pause)", kz) == []
    assert _abg("Fr Lauf-VO2max **5×3** (5:30–5:40/km) · 90 % der Zeit", kz) == []
    assert _abg("🕓 Planungsband 84–91 % (~7:00–7:42)", kz) == []


def test_pace_prozent_tabelle(kz):
    assert _abg("| 84–91% | 7:42–7:05/km | **Easy Run** |", kz) == []
    assert _abg("| 105–119% | 6:10–5:25/km | Z4 VO2max |", kz) == []
    assert len(_abg("| 70–80% | 8:38–7:33/km | **Easy Run** |", kz)) == 1
    assert _abg("| 55% | 11:45/km | **Gehen** |", kz) == []
    assert len(_abg("| 55% | 11:00/km | **Gehen** |", kz)) == 1


def test_easy_band_ohne_prozent(kz):
    assert _abg("(1) Kein langsames Trotten; Easy = ~7:05–7:42/km @ HF 155–165", kz) == []
    assert _abg("| Lauf Easy | HF ≤ 165 (Easy-Band ~7:05–7:42 nur Orientierung) |", kz) == []
    assert len(_abg("Easy = ~7:15–7:45/km @ HF 155–165", kz)) == 1
    assert len(_abg("(Easy-Band ~7:05–7:30 nur Orientierung)", kz)) == 1
    # echte Ist-Paces sind keine Zonendefinition
    assert _abg("mit Stefans echter Easy-Pace (~7:05–7:10) rechnen", kz) == []
    assert _abg("Die belegten Easy-Läufe (7:10–7:35/km @ 155–163 bpm)", kz) == []


def test_hundert_umgekehrt(kz):
    assert _abg("- `pace_pct` = % der Schwellen*geschwindigkeit*, **388 s/km (6:28) = 100%**: 75–87% = 8:40–7:25", kz) == []
    assert len(_abg("**388 s/km (6:15) = 100%**", kz)) == 1
    assert len(_abg("**375 s/km (6:28) = 100%**", kz)) == 1
    assert len(_abg("- Intensität in %Schwellenpace (Basis: **6:03/km = 100%**)", kz)) == 1
    assert _abg("Basis: **6:28/km = 100%**", kz) == []


def test_schwelle_sekunden(kz):
    assert _abg("Pace-Bänder gerechnet aus Schwellenpace 388 s/km (Z1 +57…+132)", kz) == []
    assert len(_abg("Pace-Bänder gerechnet aus Schwellenpace 363 s/km (Z1 +57…+132)", kz)) == 1
    assert _abg("Pace = 388 sek / (pace_pct / 100)", kz) == []
    assert len(_abg("Pace = 363 sek / (pace_pct / 100)        # 363 sek = 6:03/km", kz)) == 1


def test_zonenzeile_mit_namen(kz):
    ok = ("| Z1 Easy | 7:25–8:40/km | **≤ 165 bpm** |\n| Z2 Aerob | 6:55–7:25/km | 166–174 bpm |\n"
          "| Z3 Schwelle | 6:10–6:40/km | 175–189 bpm |\n| Z4 VO2max | 5:25–6:10/km | ≥ 190 bpm |")
    assert _abg(ok, kz) == []
    assert len(_abg("| Z1 Easy | 7:20–8:40/km | **≤ 165 bpm** |", kz)) == 1
    assert len(_abg("| Z3 Schwelle | 6:00–6:40/km | 175–189 bpm |", kz)) == 1
    assert _abg("(Zone Z1 Easy = 75–87 %)", kz) == []


def test_probe_schwellenpace(kz):
    """Geänderte Schwellenpace: jede abgeleitete Stelle meldet sich."""
    kz2 = dict(kz, schwellenpace="6:15")
    zeilen = [
        "Easy ~7:05–7:42 (84–91 %) @ HF 155–165",
        "**Easy:** Planungsband 84–91 % (~7:05–7:42)",
        "**Schwelle:** 97–105% (6:10–6:40)",
        "Easy = ~7:05–7:42/km @ HF 155–165",
        "(Easy-Band ~7:05–7:42 nur Orientierung)",
        "**388 s/km (6:28) = 100%**",
        "| Z1 Easy | 7:25–8:40/km | ≤ 165 |",
        "Pace = 388 sek / (pace_pct / 100)",
    ]
    for z in zeilen:
        assert _abg(z, kz2), z


KW = """# KW50

## Wochenplan

| Tag | Einheit | TSS | Dauer | Kern | Notiz |
|---|---|---|---|---|---|
| Mo | 🚴 LIT 1h – 180W | 50 | 1h | | |
| Mi | 🚴 LIT 1h – 186W | 50 | 1h | | |
| **Total** | | 100 | | | |

## Warum
LIT 1h – 180W alt
"""


def test_kw_zeilen_ab_vergangene_tage(kz):
    roh = KW.replace("| Mi | 🚴 LIT 1h – 186W", "| Do | 🚴 LIT 1h – 186W")
    assert len(_abg(roh, kz)) == 2
    neu = kw_zeilen_ab(roh, 50, date(2026, 12, 9))
    assert len(neu.splitlines()) == len(roh.splitlines())
    assert "| Mo |" not in neu and "| Do |" in neu and "**Total**" in neu
    assert _abg(neu, kz) == []


def test_lit_fenster_endet_am_trenner(kz):
    assert _abg("| Mo | 🚴 LIT 1h + Di SwSp 275W |", kz) == []
    assert _abg("| Mo | 🚴 LIT 1h · MIT 305W |", kz) == []
    assert len(_abg("| Mo | 🚴 LIT 1h – 180W + Di SwSp 275W |", kz)) == 1


def test_laufzonen_nur_pace_zeilen(kz):
    assert _abg("| Z2 2:00–3:00 | Dauer |", kz) == []
    assert len(_abg("| Z4 | 5:20–6:10 | /km |", kz)) == 1
    tab = "## Laufzonen\n\n| Zone | Pace |\n|---|---|\n| Z4 5:20–6:10 | schnell |\n\n| Z2 2:00–3:00 | Dauer |\n"
    assert len(_abg(tab, kz)) == 1


def test_kw_zeilen_ab_unterabschnitt_beendet_plan_nicht(kz):
    roh = "## Wochenplan\n\n### Details\n| Do | 🚴 LIT 1h – 180W | 50 |\n\n## Warum\nLIT 1h – 180W alt\n"
    neu = kw_zeilen_ab(roh, 50, date(2026, 12, 9))
    assert "| Do |" in neu and "alt" not in neu and "### Details" in neu


CLAUDE_MD = """# X

### Abgelöste Begriffe (der Check blockiert sie außerhalb von 🕓-Zeilen)

| Begriff | ersetzt durch | seit |
|---|---|---|
| Kraft A | Kraft O / Kraft L | 2026-11-29 |
| Kraft B | Kraft O / Kraft L | 2026-11-29 |

## Weiter
"""


def _ab(text):
    return pruefe_abgeloest({"x.md": text}, lade_abgeloest(CLAUDE_MD))


def test_abgeloest_kraft():
    assert lade_abgeloest(CLAUDE_MD)[0] == ("Kraft A", "Kraft O / Kraft L", "2026-11-29")
    assert len(_ab("2× pro Woche Kraft A + B")) == 1
    assert len(_ab("| Mo | 🚴 LIT locker (Rolle) + 💪 Kraft A |")) == 1
    assert _ab("Kraft O ohne Beine") == []
    assert _ab("🕓 bis 28.11. Kraft A/B") == []
    assert len(_ab("Kraft A/B")) == 1
    assert pruefe_abgeloest({"CLAUDE.md": CLAUDE_MD}, lade_abgeloest(CLAUDE_MD)) == []


def test_verweise(tmp_path):
    (tmp_path / "modules").mkdir()
    (tmp_path / "modules" / "retro.md").write_text("x")
    (tmp_path / "Workout-Library").mkdir()
    (tmp_path / "Workout-Library" / "a.zwo").write_text("x")
    v = lambda t: pruefe_verweise({"x.md": t}, tmp_path)
    assert v("siehe `modules/retro.md`") == []
    assert len(v("siehe `modules/fehlt.md`")) == 1
    assert v("`planung/kw[N].md` und `/Users/stefan/x.py` und `a b.md`") == []
    assert v("`a.zwo`") == []
    assert v("`retro.md` und `.zwo`") == []
    assert len(v("`fehlt.md`")) == 1
    assert v("https://x.de/y.html") == []
    # IDs: erst prüfen, wenn COACH_MEMORY.md Überschriften hat
    assert v("R-2.1") == []
    (tmp_path / "COACH_MEMORY.md").write_text("### R-1.1 Titel\n")
    assert len(v("R-2.1")) == 1
    assert v("R-1.1") == []
    (tmp_path / "COACH_MEMORY_HINTERGRUND.md").write_text("### H-1.1 x\n### H-3.3 y\n")
    (tmp_path / "COACH_MEMORY_HINTERGRUND.md").write_text("### H-1.1 x\n")
    assert len(v("H-9.9")) == 1
    assert v("H-1.1") == []
    (tmp_path / "COACH_MEMORY_HINTERGRUND.md").write_text("### H-1.1 x\n### H-3.3 y\n")
    assert len(v("")) == 1  # H-3.3 ohne R-3.3


def test_verweise_punktverzeichnis(tmp_path):
    """B3: Pfade in vorhandenen Punkt-Verzeichnissen (`.claude/…`) werden geprüft."""
    (tmp_path / ".claude" / "skills" / "coach" / "modules").mkdir(parents=True)
    (tmp_path / ".claude" / "skills" / "coach" / "modules" / "krank.md").write_text("x")
    v = lambda t: pruefe_verweise({"x.md": t}, tmp_path)
    assert v("Modul `.claude/skills/coach/modules/krank.md` lesen") == []
    assert len(v("Modul `.claude/skills/coach/modules/fehlt.md` lesen")) == 1
    # Punkt-Verzeichnis, das es im Repo nicht gibt (z.B. in einer Kopie ohne .superpowers): kein Befund
    assert v("`.superpowers/sdd/x.md`") == []
    # reine Endung bleibt kein Pfad
    assert v("`.zwo` und `.md`") == []


def test_verweise_entfallene_nummer(tmp_path):
    (tmp_path / "COACH_MEMORY.md").write_text("### R-1.4 a\n### R-1.6 b\n")
    v = lambda t: pruefe_verweise({"x.md": t}, tmp_path)
    assert v("*R-1.5 entfällt – in R-1.6 aufgegangen.*") == []
    assert len(v("siehe R-1.5")) == 1
    assert len(v("R-1.5 gilt, die alte Fassung entfällt")) == 1
    assert len(v("*R-1.5 entfällt – in R-1.7 aufgegangen.*")) == 1   # Ziel muss existieren


def test_verweise_erzeugte_datei(tmp_path):
    (tmp_path / "gen.py").write_text("x")
    v = lambda t: pruefe_verweise({"x.md": t}, tmp_path)
    # Ausgabe eines Generators: dieselbe Zeile sagt „erzeugt“ vor dem Pfad → kein Befund
    assert v("`python3 gen.py` erzeugt `docs/pacing.html` (nicht Teil des Builds)") == []
    assert v("`gen.py` erzeugt `docs/pacing.html`") == []
    # ein fehlender Generator vor „erzeugt“ wird weiter gemeldet
    assert len(v("`fehlt.py` erzeugt `docs/pacing.html`")) == 1
    # ohne „erzeugt“ bleibt ein fehlender Pfad ein Befund
    assert len(v("Vollanalyse: `docs/pacing.html`")) == 1
    assert len(v("`docs/pacing.html` wird gelesen, nichts erzeugt")) == 1


def test_kw_hinweis():
    t = "| **Aktuelle KW** | KW50 (7. – 13. Dezember 2026) · Block 2 |"
    assert kw_hinweis(t, date(2026, 12, 9)) is None
    assert "KW50" in kw_hinweis(t, date(2026, 12, 14))


REPO = Path(__file__).resolve().parent.parent


def _repo(tmp_path):
    """Kopie des echten Repos (ohne .git, node_modules, Caches) – unabhängig vom Arbeitsverzeichnis."""
    root = tmp_path / "repo"
    shutil.copytree(REPO, root, ignore=shutil.ignore_patterns(
        ".git", "node_modules", "__pycache__", ".pytest_cache", ".superpowers"))
    return root


def test_pruefe_repo_gruen(tmp_path):
    root = _repo(tmp_path)
    befunde, _ = pruefe_repo(root, date.today())
    assert befunde == [], "\n".join(str(b) for b in befunde)


def test_gepruefte_dateien_wochenplaene(tmp_path):
    (tmp_path / "planung").mkdir()
    for kw in (49, 50, 1):
        (tmp_path / "planung" / f"kw{kw}.md").write_text("## Wochenplan\n")
    dateien = gepruefte_dateien(tmp_path, date(2026, 12, 9))
    assert "planung/kw50.md" in dateien and "planung/kw1.md" in dateien
    assert "planung/kw49.md" not in dateien


def test_rot_gruen_probe(tmp_path):
    root = _repo(tmp_path)
    profil = root / "athlete" / "profil.md"
    text = profil.read_text(encoding="utf-8")
    assert "| ftp_w | 310 |" in text
    profil.write_text(text.replace("| ftp_w | 310 |", "| ftp_w | 320 |"), encoding="utf-8")
    befunde, _ = pruefe_repo(root, date.today())
    dateien = {b.datei for b in befunde}
    assert len(dateien) >= 3, dateien
    # A1: diese abgeleiteten Beispielwatt müssen sich selbst melden (nicht nur ein „FTP 310“ in derselben Zeile)
    stellen = [
        ("athlete/profil.md", "(170W)", "170 W gefunden"),            # Notiz unter der Zielwatt-Tabelle
        ("athlete/profil.md", "341W", "341 W gefunden"),              # R-7.10-Beispiel in der Notiz
        ("athlete/profil.md", "(276W)", "276 W gefunden"),            # Kontrollnotiz KW47
        ("COACH_MEMORY.md", "(170W)", "170 W gefunden"),              # R-6.6 Fallback 55 %
        ("COACH_MEMORY.md", "186W", "186 W gefunden"),                # R-6.6 LIT-Watt
        ("COACH_MEMORY.md", "341W", "341 W gefunden"),                # R-7.10
        (".claude/skills/coach/SKILL.md", "341W", "341 W gefunden"),  # Schritt 4 Wattvorgabe
        ("planung/workout_index.md", "= 170W", "170 W gefunden"),     # LIT-Überschrift
    ]
    for datei, teil, meldung in stellen:
        zeilen = [i for i, z in enumerate((root / datei).read_text(encoding="utf-8").splitlines(), 1) if teil in z]
        assert zeilen, (datei, teil)
        for nr in zeilen:
            assert any(b.datei == datei and b.zeile == nr and meldung in b.text for b in befunde), (datei, nr, teil)


def test_main_exit_codes(tmp_path, capsys):
    root = tmp_path
    (root / "athlete").mkdir()
    (root / "athlete" / "profil.md").write_text(PROFIL)
    (root / "CLAUDE.md").write_text(CLAUDE_MD + "\n| **Aktuelle KW** | KW50 |\n")
    assert main(["--root", str(root), "--today", "2026-12-09"]) == 0
    (root / "COACH_MEMORY.md").write_text("FTP 305\n")
    assert main(["--root", str(root), "--today", "2026-12-09"]) == 1
    assert "[WIDERSPRUCH] COACH_MEMORY.md:1" in capsys.readouterr().out


# --- Hook-Modus -------------------------------------------------------------

HEUTE = date(2026, 12, 9)


def _mini_repo(tmp_path, rot, profil=PROFIL):
    root = tmp_path / "mini"
    (root / "athlete").mkdir(parents=True)
    (root / "athlete" / "profil.md").write_text(profil)
    (root / "CLAUDE.md").write_text(CLAUDE_MD + "\n| **Aktuelle KW** | KW50 |\n")
    (root / "COACH_MEMORY.md").write_text("FTP 305\n" if rot else "FTP 310\n")
    (root / "data").mkdir()
    (root / "data" / "coros_wellness.json").write_text("{}")
    return root


def _cmd(befehl):
    import json
    return json.dumps({"tool_input": {"command": befehl}})


def test_hook_kein_commit(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    assert hook(_cmd("git status"), root, HEUTE, lambda: ["COACH_MEMORY.md"]) == (0, "")


def test_hook_kein_commit_git_log_grep(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    assert hook(_cmd("git log --oneline"), root, HEUTE, lambda: ["COACH_MEMORY.md"])[0] == 0
    assert hook(_cmd("git log --grep commit"), root, HEUTE, lambda: ["COACH_MEMORY.md"])[0] == 0


def test_hook_git_option_vor_commit(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    assert hook(_cmd("git -C /x commit -m y"), root, HEUTE, lambda: ["COACH_MEMORY.md"])[0] == 2


def test_hook_commit_ohne_gepruefte_dateien(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    code, msg = hook(_cmd("git add data/coros_wellness.json && git commit -m x"), root, HEUTE,
                     lambda: ["data/coros_wellness.json"])
    assert (code, msg) == (0, "")


def test_hook_add_und_commit_in_einem_befehl(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    code, msg = hook(_cmd("git add COACH_MEMORY.md && git commit -m x"), root, HEUTE,
                     lambda: ["COACH_MEMORY.md"])
    assert code == 2
    assert "WIDERSPRUCH" in msg and "COACH_MEMORY.md:1" in msg
    assert "blockiert" in msg


def test_hook_gruen(tmp_path):
    root = _mini_repo(tmp_path, rot=False)
    assert hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["COACH_MEMORY.md"]) == (0, "")


def test_hook_geloeschte_gepruefte_datei(tmp_path):
    """A2a: eine gelöschte/umbenannte geprüfte Datei steht nicht mehr im Repo – der Check muss trotzdem laufen."""
    root = _mini_repo(tmp_path, rot=True)
    code, msg = hook(_cmd("git rm planung/kw50.md && git commit -m x"), root, HEUTE, lambda: ["planung/kw50.md"])
    assert code == 2 and "COACH_MEMORY.md:1" in msg
    code, _ = hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["notizen.txt", "planung/workout_index.md"])
    assert code == 2
    # grünes Repo: Löschen geht durch
    assert hook(_cmd("git commit -m x"), _mini_repo(tmp_path / "g", rot=False), HEUTE,
                lambda: ["planung/kw50.md"]) == (0, "")


def test_hook_nur_hintergrund(tmp_path):
    """A2b: ein Commit nur an COACH_MEMORY_HINTERGRUND.md (verwaiste H-Nummer) wird geprüft."""
    root = _mini_repo(tmp_path, rot=False)
    (root / "COACH_MEMORY.md").write_text("FTP 310\n\n### R-1.1 Titel\n")
    (root / "COACH_MEMORY_HINTERGRUND.md").write_text("### H-1.1 a\n### H-9.9 verwaist\n")
    code, msg = hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["COACH_MEMORY_HINTERGRUND.md"])
    assert code == 2 and "H-9.9" in msg
    (root / "COACH_MEMORY_HINTERGRUND.md").write_text("### H-1.1 a\n")
    assert hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["COACH_MEMORY_HINTERGRUND.md"]) == (0, "")


def test_hook_absturz_fail_closed(tmp_path):
    root = _mini_repo(tmp_path, rot=False, profil="# Profil\n")
    code, msg = hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["COACH_MEMORY.md"])
    assert code == 2 and msg.startswith("Konsistenz-Check abgestürzt")
    assert hook(_cmd("git commit -m x"), root, HEUTE, lambda: ["data/coros_wellness.json"]) == (0, "")


def test_hook_ungueltiges_json(tmp_path):
    root = _mini_repo(tmp_path, rot=True)
    assert hook("kein json", root, HEUTE, lambda: ["COACH_MEMORY.md"]) == (0, "")
    assert hook("{}", root, HEUTE, lambda: ["COACH_MEMORY.md"]) == (0, "")


def test_status_pfade_rename_und_untracked():
    roh = "R  neu.md\0alt.md\0?? planung/kw52.md\0 M COACH_MEMORY.md\0"
    # bei Umbenennung neuer und alter Pfad (A2a: Umbenennen einer geprüften Datei muss den Check auslösen)
    assert status_pfade(roh) == ["neu.md", "alt.md", "planung/kw52.md", "COACH_MEMORY.md"]
