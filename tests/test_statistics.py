from datetime import datetime, timezone

from analyzer.models import LogEntry
from analyzer.statistics import Statistics


def create_entry(status_code: int = 200) -> LogEntry:
    return LogEntry(
        ip="127.0.0.1",
        timestamp=datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc),
        method="GET",
        endpoint="/",
        protocol="HTTP/1.1",
        status_code=status_code,
        response_size=512,
        user_agent="pytest",
    )


def test_statistics_process():
    stats = Statistics()

    stats.process(create_entry())

    assert stats.total_requests == 1
    assert stats.unique_ip_count == 1
    assert stats.error_rate == 0.0


def test_statistics_error_rate():
    stats = Statistics()

    stats.process(create_entry(404))
    stats.process(create_entry(500))

    assert stats.total_requests == 2
    assert stats.error_count == 2
    assert stats.error_rate == 100.0