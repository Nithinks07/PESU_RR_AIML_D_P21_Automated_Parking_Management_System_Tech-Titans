import json
import os

DATA_FILE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data')


def get_default_parking_data():
    """Returns the default, empty state for parking_data.json."""
    return {
        'vehicles': [],
        'barriers': {
            'entry': {'status': 'closed'},
            'exit': {'status': 'closed'}
        },
        'slots': {}
    }


def load_data(filename):
    """Loads data from a JSON file, ensuring default structure."""
    filepath = os.path.join(DATA_FILE_PATH, filename)

    # Define the default structure just for parking_data.json
    if filename == 'parking_data.json':
        default_data = get_default_parking_data()
    else:
        default_data = {}

    if not os.path.exists(filepath):
        return default_data  # File doesn't exist, return default

    try:
        with open(filepath, 'r') as f:
            # Handle empty file
            content = f.read()
            if not content:
                return default_data

            data = json.loads(content)

            # --- This is the key fix ---
            # Ensure top-level keys are present for parking_data
            if filename == 'parking_data.json':
                for key, value in default_data.items():
                    data.setdefault(key, value)

            return data

    except json.JSONDecodeError:
        # File is corrupt, return default
        return default_data


def save_data(filename, data):
    """Saves data to a JSON file in the data/ directory."""
    filepath = os.path.join(DATA_FILE_PATH, filename)

    # Ensure the data directory exists
    os.makedirs(DATA_FILE_PATH, exist_ok=True)

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)
