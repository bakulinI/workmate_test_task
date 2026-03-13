from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict

from .models import StudentRecord
from .reports.base import BaseReport
from .reports.median_coffee import MedianCoffeeReport


class UnknownReportError(ValueError):
    """Raised when requested report is not registered."""


ReportFactory = Callable[[], BaseReport]


@dataclass(slots=True)
class ReportDefinition:
    name: str
    factory: ReportFactory


def _median_coffee_factory() -> BaseReport:
    return MedianCoffeeReport()


REPORTS: Dict[str, ReportDefinition] = {
    "median-coffee": ReportDefinition(name="median-coffee", factory=_median_coffee_factory),
}


def get_report(name: str) -> BaseReport:
    try:
        definition = REPORTS[name]
    except KeyError as exc:
        available = ", ".join(sorted(REPORTS.keys()))
        raise UnknownReportError(f"Неизвестный отчёт: {name!r}. Доступны: {available}") from exc
    return definition.factory()

