import re
from datetime import datetime

from .models import LogEntry


LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ '
    r'\[(?P<timestamp>.*?)\] '
    r'"(?P<method>\S+) (?P<endpoint>\S+) (?P<protocol>[^"]+)" '
    r'(?P<status>\d{3}) '
    r'(?P<size>\S+) '
    r'"[^"]*" '
    r'"(?P<user_agent>[^"]*)"'
)


def parse_line(line: str) -> LogEntry | None:
    """
    Parse a single Apache Combined Log line.

    Returns:
        LogEntry if parsing succeeds.
        None if the line is malformed.
    """

    match = LOG_PATTERN.match(line.strip())

    if match is None:
        return None

    try:
        timestamp = datetime.strptime(
            match.group("timestamp"),
            "%d/%b/%Y:%H:%M:%S %z"
        )

        response_size = match.group("size")

        return LogEntry(
            ip=match.group("ip"),
            timestamp=timestamp,
            method=match.group("method"),
            endpoint=match.group("endpoint"),
            protocol=match.group("protocol"),
            status_code=int(match.group("status")),
            response_size=0 if response_size == "-" else int(response_size),
            user_agent=match.group("user_agent"),
        )

    except (ValueError, TypeError):
        return None