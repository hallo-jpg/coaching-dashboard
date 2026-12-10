"""Test: validate_plans meldet Widersprüche aus consistency_check als Fehler."""
from datetime import date

import validate_plans
from tests.test_consistency_check import _repo


def test_validate_plans_meldet_widerspruch(tmp_path):
    root = _repo(tmp_path)
    probleme, _ = validate_plans.consistency_problems(root, date.today())
    assert probleme == []
    mem = root / "COACH_MEMORY.md"
    mem.write_text(mem.read_text(encoding="utf-8") + "\nFTP 305 ist der Wert.\n", encoding="utf-8")
    probleme, hinweise = validate_plans.consistency_problems(root, date.today())
    assert len(probleme) == 1, probleme
    datei, text = probleme[0]
    assert datei == "COACH_MEMORY.md" and "Zeile" in text
    assert isinstance(hinweise, list)
