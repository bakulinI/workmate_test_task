from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class StudentRecord:
    student: str
    exam_date: date
    coffee_spent: int
    sleep_hours: float
    study_hours: float
    mood: str
    exam: str

