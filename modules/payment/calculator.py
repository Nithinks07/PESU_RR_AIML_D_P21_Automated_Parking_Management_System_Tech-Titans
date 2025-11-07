# modules/payment/calculater.py
from datetime import datetime

RATE_PER_HOUR = 20  # Example: ₹20 per hour

def calculate_fee(entry_time_str, exit_time_str):
    entry_time = datetime.fromisoformat(entry_time_str)
    exit_time = datetime.fromisoformat(exit_time_str)

    total_hours = (exit_time - entry_time).total_seconds() / 3600
    total_hours = max(1, round(total_hours))       # Minimum 1 hour fee
    fee = total_hours * RATE_PER_HOUR
    return fee, total_hours
