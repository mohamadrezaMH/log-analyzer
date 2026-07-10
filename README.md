# Log Analyzer

A simple and memory-efficient Apache access log analyzer built with Python.

This project processes large log files line by line without loading the entire file into memory.

## Features

- Streaming log processing
- Apache Combined Log parsing
- Handles malformed log lines safely
- Reports:
  - Total requests
  - Unique IP addresses
  - Error rate (4xx and 5xx)
  - Top 10 requested endpoints
  - Hourly request distribution
- Command-line interface
- Unit tests with pytest

## Project Structure

```
log-analyzer/
├── analyzer/
├── tests/
├── main.py
├── README.md
└── requirements-dev.txt
```

## Requirements

- Python 3.11 or newer

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd log-analyzer
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

### Basic Usage

```bash
python main.py access.log
```

### Analyze a compressed log file

```bash
python main.py access.log.gz
```

### Show Top 5 endpoints

```bash
python main.py access.log --top 5
```

### Analyze only a specific time range

```bash
python main.py access.log --start-hour 8 --end-hour 12
```

Example:

```
============================================================
Log Analysis Report
============================================================
Total Requests : 495044
Malformed Lines: 4956
Unique IPs     : 4001
Error Rate     : 10.32%

Performance
------------------------------------------------------------
Execution Time : 12.77 seconds
Processing Rate: 38,769 requests/sec
```

## Running Tests

```bash
pytest
```

or

```bash
python -m pytest
```

## Design Decisions

- Uses only Python's standard library for the application.
- Processes logs in a streaming fashion for low memory usage.
- Ignores malformed log lines without stopping execution.
- Uses `pytest` only for unit testing.



## Sample Output

### Default Report

![Default Report](assets/report_1.png)
![Default Report](assets/report_2.png)

### GZip Support

![GZip](assets/gz_1.png)
![GZip](assets/gz_2.png)

## Future Improvements

- Export report as JSON
- Add CSV export support
- Support additional log formats
- Add visualization charts