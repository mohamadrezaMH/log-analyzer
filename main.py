from analyzer.parser import parse_line


sample = (
    '62.175.167.52 - - '
    '[01/Jun/2026:00:00:00 +0000] '
    '"GET / HTTP/1.1" '
    '200 8956 '
    '"-" '
    '"python-requests/2.31.0"'
)

entry = parse_line(sample)

print(entry)