from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Protocol

from ..models import StudentRecord


class ReportResult(Protocol):
    headers: list[str]
    rows: list[list[Any]]


class BaseReport(ABC):
    @abstractmethod
    def generate(self, records: list[StudentRecord]) -> tuple[list[str], list[list[Any]]]:
        """Generate report headers and rows from records."""

