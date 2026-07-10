from pathlib import Path
import gzip
from typing import TextIO

from .parser import parse_line
from .statistics import Statistics


def open_log_file(log_path: Path) -> TextIO:
    if log_path.suffix == ".gz":
        return gzip.open(log_path, "rt", encoding="utf-8", errors="replace")

    return log_path.open("r", encoding="utf-8", errors="replace")


def analyze_log(
    log_path: Path,
    start_hour: int | None = None,
    end_hour: int | None = None,
) -> Statistics:
    statistics = Statistics()

    with open_log_file(log_path) as file:
        for line in file:
            entry = parse_line(line)

            if entry is None:
                statistics.malformed_lines += 1
                continue
            if start_hour is not None and entry.timestamp.hour < start_hour:
                continue
            
            if end_hour is not None and entry.timestamp.hour > end_hour:
                continue

            statistics.process(entry)

    return statistics