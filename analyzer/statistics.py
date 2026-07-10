from collections import Counter

from .models import LogEntry


class Statistics:
    def __init__(self) -> None:
        self.total_requests = 0
        self.malformed_lines = 0

        self.unique_ips = set()

        self.endpoint_counter = Counter()

        self.hour_counter = Counter()
        
        self.failed_login_counter = Counter()
        
        self.server_errors_by_hour = Counter()

        self.client_error_count = 0
        self.server_error_count = 0

    def process(self, entry: LogEntry) -> None:
        self.total_requests += 1

        self.unique_ips.add(entry.ip)

        self.endpoint_counter[entry.endpoint] += 1

        hour = entry.timestamp.strftime("%H:00")

        self.hour_counter[hour] += 1

        if 400 <= entry.status_code < 500:
            self.client_error_count += 1

        elif 500 <= entry.status_code < 600:
            self.server_error_count += 1
            hour = entry.timestamp.strftime("%H:00")
            self.server_errors_by_hour[hour] += 1

        if (
            entry.endpoint == "/login"
            and entry.status_code == 401
        ):
            self.failed_login_counter[entry.ip] += 1

    @property
    def error_count(self) -> int:
        return self.client_error_count + self.server_error_count

    @property
    def error_rate(self) -> float:
        if self.total_requests == 0:
            return 0.0

        return (self.error_count / self.total_requests) * 100
    
    @property
    def unique_ip_count(self) -> int:
        return len(self.unique_ips)
    
    @property
    def suspicious_ips(self):
        return [
            (ip, count)
            for ip, count in self.failed_login_counter.items()
            if count >= 10
        ]
        
    @property
    def error_spikes(self) -> list[tuple[str, int]]:
        if not self.server_errors_by_hour:
            return []
    
        average = (
            sum(self.server_errors_by_hour.values())
            / len(self.server_errors_by_hour)
        )
    
        threshold = average * 2
    
        return [
            (hour, count)
            for hour, count in sorted(self.server_errors_by_hour.items())
            if count >= threshold
        ]