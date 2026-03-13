from __future__ import annotations

import argparse
from collections.abc import Sequence
from typing import NoReturn

from .printing import print_table
from .runner import generate_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate reports from students' exam preparation CSV files."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="FILE",
        help="One or more CSV files with exam preparation data.",
    )
    parser.add_argument(
        "--report",
        required=False,
        default="median-coffee",
        help="Name of the report to generate (default: median-coffee).",
    )
    return parser


def run_cli(args: Sequence[str] | None = None) -> int:
    parser = build_parser()
    namespace = parser.parse_args(args=args)

    try:
        headers, rows = generate_report(
            files=list(namespace.files),
            report_name=str(namespace.report),
        )
    except FileNotFoundError as exc:
        _print_error(f"Файл не найден: {exc.filename!r}")
        return 1
    except Exception as exc:  # noqa: BLE001 - top-level CLI guard
        _print_error(str(exc) or repr(exc))
        return 1

    print_table(headers, rows)
    return 0


def _print_error(message: str) -> NoReturn:
    print(message)  # stderr redirection can be added by caller/tests if needed.
    raise SystemExit(1)

