from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from coffee_reports.cli import run_cli


def _write_sample_csv(path: Path) -> None:
    content = (
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Студент Один,2024-06-01,100,7.0,5,норм,Математика\n"
        "Студент Один,2024-06-02,300,6.0,6,устал,Математика\n"
        "Студент Два,2024-06-01,200,7.5,4,норм,Математика\n"
    )
    path.write_text(content, encoding="utf-8")


def test_cli_success(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    csv_path = tmp_path / "data.csv"
    _write_sample_csv(csv_path)

    exit_code = run_cli(["--files", str(csv_path), "--report", "median-coffee"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Студент Один" in captured.out
    assert "Студент Два" in captured.out


def test_cli_unknown_report(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    csv_path = tmp_path / "data.csv"
    _write_sample_csv(csv_path)

    with pytest.raises(SystemExit):
        run_cli(["--files", str(csv_path), "--report", "unknown"])

    captured = capsys.readouterr()
    assert "Неизвестный отчёт" in captured.out


def test_cli_missing_file(capsys: pytest.CaptureFixture[str]) -> None:
    missing = "nonexistent.csv"

    with pytest.raises(SystemExit):
        run_cli(["--files", missing, "--report", "median-coffee"])

    captured = capsys.readouterr()
    assert "Файл не найден" in captured.out

