from datetime import datetime

RATE_PER_HOUR = 20


def calculate_fee(entry_time_str, exit_time_str):
    entry_time = datetime.fromisoformat(entry_time_str)
    exit_time = datetime.fromisoformat(exit_time_str)

    total_hours = max(1, round((exit_time - entry_time).total_seconds() / 3600))
    return total_hours * RATE_PER_HOUR, total_hours
