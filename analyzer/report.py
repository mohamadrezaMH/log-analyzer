from .statistics import Statistics


def print_report(
    stats: Statistics,
    top: int = 10,
    execution_time: float | None = None,
) -> None:
    print("=" * 60)
    print("Log Analysis Report")
    print("=" * 60)

    print(f"Total Requests : {stats.total_requests}")
    print(f"Malformed Lines: {stats.malformed_lines}")
    print(f"Unique IPs     : {stats.unique_ip_count}")
    print(f"Error Rate     : {stats.error_rate:.2f}%")

    print(f"\nTop {top} Endpoints")
    print("-" * 60)

    for endpoint, count in stats.endpoint_counter.most_common(top):
        print(f"{endpoint:<30} {count}")

    print("\nRequests Per Hour")
    print("-" * 60)

    for hour in sorted(stats.hour_counter):
        print(f"{hour} : {stats.hour_counter[hour]}")
        
    print("\nSuspicious Login Activity")
    print("-" * 60)
    
    if not stats.suspicious_ips:
        print("No suspicious login activity detected.")
    else:
        for ip, count in sorted(
            stats.suspicious_ips,
            key=lambda item: item[1],
            reverse=True,
        ):
            print(f"{ip:<20} {count} failed login attempts")
            
    print("\n5xx Error Spikes")
    print("-" * 60)
    
    if not stats.error_spikes:
        print("No significant 5xx error spikes detected.")
    else:
        for hour, count in stats.error_spikes:
            print(f"{hour:<10} {count} server errors")
            
            
    if execution_time is not None:
        print("\nPerformance")
        print("-" * 60)
    
        print(f"Execution Time : {execution_time:.2f} seconds")
    
        if execution_time > 0:
            rate = stats.total_requests / execution_time
            print(f"Processing Rate: {rate:,.0f} requests/sec")