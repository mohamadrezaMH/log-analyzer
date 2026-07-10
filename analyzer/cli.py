from argparse import ArgumentParser
from pathlib import Path


def parse_arguments() -> Path:
    parser = ArgumentParser(
        description="Analyze Apache access log files."
    )

    parser.add_argument(
        "log_file",
        type=Path,
        help="Path to the access log file"
    )

    args = parser.parse_args()

    return args.log_file