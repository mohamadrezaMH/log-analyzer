from argparse import ArgumentParser, Namespace , ArgumentTypeError
from pathlib import Path

def valid_hour(value: str) -> int:
    try:
        hour = int(value)
    except ValueError:
        raise ArgumentTypeError("Hour must be an integer.")

    if not 0 <= hour <= 23:
        raise ArgumentTypeError("Hour must be between 0 and 23.")

    return hour

def parse_arguments() -> Namespace:
    parser = ArgumentParser(
        description="Analyze Apache access log files."
    )

    parser.add_argument(
        "log_file",
        type=Path,
        help="Path to the access log file"
    )

    parser.add_argument(
        "--top",
        type=int,
        default=10,
        metavar="N",
        help="Number of top endpoints to display (default: 10)"
    )

    parser.add_argument(
        "--start-hour",
        type=valid_hour,
        help="Analyze requests from this hour (0-23)"
    )

    parser.add_argument(
        "--end-hour",
        type=valid_hour,
        help="Analyze requests until this hour (0-23)"
    )

    return parser.parse_args()