from analyzer.parser import parse_line


def test_parse_valid_log_line():
    line = (
        '127.0.0.1 - - '
        '[01/Jun/2026:12:30:15 +0000] '
        '"GET / HTTP/1.1" '
        '200 512 '
        '"-" '
        '"Mozilla/5.0"'
    )

    entry = parse_line(line)

    assert entry is not None
    assert entry.ip == "127.0.0.1"
    assert entry.method == "GET"
    assert entry.endpoint == "/"
    assert entry.protocol == "HTTP/1.1"
    assert entry.status_code == 200
    assert entry.response_size == 512
    assert entry.user_agent == "Mozilla/5.0"


def test_parse_invalid_log_line():
    line = "this is not a valid log"

    assert parse_line(line) is None


def test_parse_missing_response_size():
    line = (
        '127.0.0.1 - - '
        '[01/Jun/2026:12:30:15 +0000] '
        '"GET / HTTP/1.1" '
        '200 - '
        '"-" '
        '"Mozilla/5.0"'
    )

    entry = parse_line(line)

    assert entry is not None
    assert entry.response_size == 0