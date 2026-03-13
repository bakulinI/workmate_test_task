from __future__ import annotations

import csv
from collections.abc import Iterable
from datetime import datetime
from pathlib import Path

from .models import StudentRecord


def read_records(file_paths: Iterable[str]) -> list[StudentRecord]:
    records: list[StudentRecord] = []
    for file_path in file_paths:
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(str(path))
        records.extend(_read_single_file(path))
    return records


def _read_single_file(path: Path) -> list[StudentRecord]:
    result: list[StudentRecord] = []
    with path.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            result.append(_row_to_record(row))
    return result


def _row_to_record(row: dict[str, str]) -> StudentRecord:
    return StudentRecord(
        student=row["student"],
        exam_date=datetime.strptime(row["date"], "%Y-%m-%d").date(),
        coffee_spent=int(row["coffee_spent"]),
        sleep_hours=float(row["sleep_hours"]),
        study_hours=float(row["study_hours"]),
        mood=row["mood"],
        exam=row["exam"],
    )

