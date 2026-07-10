from argparse import ArgumentParser, Namespace
from pathlib import Path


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

    return parser.parse_args()