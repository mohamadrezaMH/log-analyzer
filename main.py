from pathlib import Path

from analyzer.analyzer import analyze_log
from analyzer.report import print_report


def main():
    stats = analyze_log(Path("access.log"))

    print_report(stats)


if __name__ == "__main__":
    main()