from datetime import datetime
import json
import os

DATA_FILE = "data/parking_records.json"
RATE_PER_HOUR = 50  # Example rate


def calculate_fee(entry_time_str: str, exit_time_str: str):
    entry = datetime.fromisoformat(entry_time_str)
    exit_ = datetime.fromisoformat(exit_time_str)
    duration = (exit_ - entry).seconds / 3600
    fee = round(duration * RATE_PER_HOUR, 2)
    return max(fee, RATE_PER_HOUR)  # Minimum 1 hour charge


def process_vehicle_exit(plate_number: str):
    if not os.path.exists(DATA_FILE):
        return None

    with open(DATA_FILE, "r") as f:
        records = json.load(f)

    for record in records:
        if record["plate_number"] == plate_number and record.get("exit_time") is None:
            record["exit_time"] = datetime.now().isoformat()
            record["fee"] = calculate_fee(record["entry_time"], record["exit_time"])
            record["status"] = "exited"

            with open(DATA_FILE, "w") as f:
                json.dump(records, f, indent=4)

            return record

    return None
