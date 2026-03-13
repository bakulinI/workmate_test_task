from __future__ import annotations

from datetime import date

from coffee_reports.models import StudentRecord
from coffee_reports.reports.median_coffee import MedianCoffeeReport


def _record(student: str, spent: int) -> StudentRecord:
    return StudentRecord(
        student=student,
        exam_date=date(2024, 6, 1),
        coffee_spent=spent,
        sleep_hours=0.0,
        study_hours=0.0,
        mood="",
        exam="",
    )


def test_median_coffee_report_basic() -> None:
    records = [
        _record("A", 100),
        _record("A", 200),
        _record("B", 300),
        _record("B", 500),
        _record("B", 700),
    ]

    report = MedianCoffeeReport()
    headers, rows = report.generate(records)

    assert headers == ["student", "median_coffee_spent"]
    # Medians: A -> 150, B -> 500, sorted desc -> B, A
    assert rows == [["B", 500], ["A", 150]]


def test_median_coffee_report_equal_medians_sorted_by_name() -> None:
    records = [
        _record("B", 100),
        _record("B", 300),  # median 200
        _record("A", 50),
        _record("A", 350),  # median 200
    ]

    report = MedianCoffeeReport()
    _, rows = report.generate(records)

    assert rows == [["A", 200], ["B", 200]]

