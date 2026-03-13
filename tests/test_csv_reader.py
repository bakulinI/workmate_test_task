from __future__ import annotations

from pathlib import Path

from coffee_reports.csv_reader import read_records


def test_read_records_single_file(tmp_path: Path) -> None:
    csv_content = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика\n"
        "Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика\n"
    )
    file_path = tmp_path / "data.csv"
    file_path.write_text(csv_content, encoding="utf-8")

    records = read_records([str(file_path)])

    assert len(records) == 2
    assert {r.student for r in records} == {"Алексей Смирнов", "Дарья Петрова"}
    assert {r.coffee_spent for r in records} == {450, 200}


def test_read_records_missing_file_raises(tmp_path: Path) -> None:
    missing = tmp_path / "missing.csv"

    try:
        read_records([str(missing)])
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError for missing file")

