from pathlib import Path

from .parser import parse_line
from .statistics import Statistics


def analyze_log(log_path: Path) -> Statistics:
    statistics = Statistics()

    with log_path.open("r", encoding="utf-8", errors="replace") as file:
        for line in file:
            entry = parse_line(line)

            if entry is None:
                statistics.malformed_lines += 1
                continue

            statistics.process(entry)

    return statistics