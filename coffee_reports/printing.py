from __future__ import annotations

from typing import Any

from tabulate import tabulate


def print_table(headers: list[str], rows: list[list[Any]]) -> None:
    table = tabulate(rows, headers=headers, tablefmt="github")
    print(table)

