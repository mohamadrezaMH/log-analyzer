from analyzer.analyzer import analyze_log
from analyzer.cli import parse_arguments
from analyzer.report import print_report


def main() -> None:
    log_path = parse_arguments()

    if not log_path.exists():
        print(f"Error: File '{log_path}' does not exist.")
        return

    if not log_path.is_file():
        print(f"Error: '{log_path}' is not a file.")
        return

    stats = analyze_log(log_path)

    print_report(stats)


if __name__ == "__main__":
    main()