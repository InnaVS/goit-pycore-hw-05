"""
Task 3: Log File Analyzer
"""

import sys
from typing import Dict, List
from collections import defaultdict


def parse_log_line(line: str) -> Dict[str, str]:
    # Split the line into parts
    parts = line.strip().split(' ', 3)

    # Check if the line has the expected format
    if len(parts) < 4:
        return {
            'date': '',
            'time': '',
            'level': '',
            'message': line.strip()
        }

    # Return parsed components
    return {
        'date': parts[0],
        'time': parts[1],
        'level': parts[2],
        'message': parts[3]
    }


def load_logs(file_path: str) -> List[Dict[str, str]]:
    logs = []

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                # Skip empty lines
                if line.strip():
                    parsed_log = parse_log_line(line)
                    logs.append(parsed_log)

        return logs

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        raise
    except IOError as e:
        print(f"Error reading file: {e}")
        raise


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    # Use list comprehension with lambda-like filtering
    return list(filter(lambda log: log['level'].upper() == level.upper(), logs))


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    # Use defaultdict for automatic initialization
    counts = defaultdict(int)

    # Count entries for each level
    for log in logs:
        level = log['level']
        if level:  # Only count if level is not empty
            counts[level] += 1

    return dict(counts)


def display_log_counts(counts: Dict[str, int]) -> None:
    print("\nРівень логування | Кількість")
    print("-----------------|----------")

    # Sort by log level for consistent output
    for level in sorted(counts.keys()):
        print(f"{level:<16} | {counts[level]}")


def display_log_details(logs: List[Dict[str, str]], level: str) -> None:
    print(f"\nДеталі логів для рівня '{level.upper()}':")

    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")


def main():
    # Check if file path argument is provided
    if len(sys.argv) < 2:
        print("Usage: python task3_log_analyzer.py <path_to_logfile> [log_level]")
        print("Example: python task3_log_analyzer.py logfile.log")
        print("Example: python task3_log_analyzer.py logfile.log error")
        sys.exit(1)

    # Get file path from command-line arguments
    file_path = sys.argv[1]

    # Get optional log level filter
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        # Load logs from file
        logs = load_logs(file_path)

        if not logs:
            print("No log entries found in the file.")
            return

        # Count logs by level
        counts = count_logs_by_level(logs)

        # Display counts
        display_log_counts(counts)

        # If level filter is provided, display filtered logs
        if level_filter:
            filtered_logs = filter_logs_by_level(logs, level_filter)

            if filtered_logs:
                display_log_details(filtered_logs, level_filter)
            else:
                print(f"\nNo logs found for level '{level_filter.upper()}'")

    except (FileNotFoundError, IOError):
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
