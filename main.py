from analyzer.analyzer import analyze_log
from analyzer.cli import parse_arguments
from analyzer.report import print_report
from time import perf_counter


def main() -> None:
    args = parse_arguments()

    log_path = args.log_file

    if not log_path.exists():
        print(f"Error: File '{log_path}' does not exist.")
        return

    if not log_path.is_file():
        print(f"Error: '{log_path}' is not a file.")
        return
    
    if (
        args.start_hour is not None
        and args.end_hour is not None
        and args.start_hour > args.end_hour
    ):
        print("Error: --start-hour cannot be greater than --end-hour.")
        return
    
    start_time = perf_counter()

    stats = analyze_log(
        log_path,
        start_hour=args.start_hour,
        end_hour=args.end_hour,
    )
    
    end_time = perf_counter()
    execution_time = end_time - start_time
    
    print_report(
        stats,
        top=args.top,
        execution_time=execution_time,
    )


if __name__ == "__main__":
    main()