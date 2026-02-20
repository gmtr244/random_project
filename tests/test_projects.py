import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(relative_path: str, module_name: str):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_grade_calculator():
    grade = load_module("projects/not-hesaplayici/grade_calculator.py", "grade_calc")
    avg = grade.weighted_average(70, 80, 90)
    assert avg == 77.0
    assert grade.letter_grade(avg) == "CB"


def test_password_generator():
    pwd = load_module("projects/sifre-uretici/password_generator.py", "pwd_gen")
    output = pwd.generate_password(12, include_symbols=False)
    assert len(output) == 12
    assert output.isalnum()


def test_expense_summary(tmp_path, monkeypatch):
    exp = load_module("projects/harcama-takipci/expense_tracker.py", "exp")
    monkeypatch.setattr(exp, "DATA_FILE", tmp_path / "data.json")
    exp.add_expense(10, "market", "elma")
    exp.add_expense(5.5, "ulasim", "metro")
    summary = exp.summary()
    assert summary["adet"] == 2
    assert summary["toplam"] == 15.5
    assert summary["kategoriler"]["market"] == 10
