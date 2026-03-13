from __future__ import annotations

from typing import Any

from .csv_reader import read_records
from .report_registry import get_report


def generate_report(files: list[str], report_name: str) -> tuple[list[str], list[list[Any]]]:
    records = read_records(files)
    report = get_report(report_name)
    return report.generate(records)

