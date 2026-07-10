from pathlib import Path

from analyzer.analyzer import analyze_log


def main():
    stats = analyze_log(Path("access.log"))

    print(f"Total Requests : {stats.total_requests}")
    print(f"Malformed Lines: {stats.malformed_lines}")
    print(f"Unique IPs     : {len(stats.unique_ips)}")
    print(f"Error Rate     : {stats.error_rate:.2f}%")


if __name__ == "__main__":
    main()