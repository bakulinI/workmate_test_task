from __future__ import annotations

from collections import defaultdict
from statistics import median
from typing import Any

from ..models import StudentRecord
from .base import BaseReport


class MedianCoffeeReport(BaseReport):
    def generate(self, records: list[StudentRecord]) -> tuple[list[str], list[list[Any]]]:
        by_student: dict[str, list[int]] = defaultdict(list)
        for record in records:
            by_student[record.student].append(record.coffee_spent)

        items: list[tuple[str, float]] = []
        for student, values in by_student.items():
            if not values:
                continue
            value = float(median(values))
            if value.is_integer():
                items.append((student, int(value)))
            else:
                items.append((student, value))

        items.sort(key=lambda x: (-x[1], x[0]))

        headers = ["student", "median_coffee_spent"]
        rows: list[list[Any]] = [[student, spent] for student, spent in items]
        return headers, rows

