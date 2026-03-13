from __future__ import annotations

import pytest

from coffee_reports.report_registry import UnknownReportError, get_report


def test_get_report_known() -> None:
    report = get_report("median-coffee")
    assert report is not None


def test_get_report_unknown_raises() -> None:
    with pytest.raises(UnknownReportError):
        get_report("unknown-report")

