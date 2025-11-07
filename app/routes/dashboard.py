from flask import Blueprint, render_template
import random


dashboard_bp = Blueprint("dashboard", __name__)


# --- Helper Functions ---

def get_mock_occupancy_data():
    """
    (Mock Data for PLM-8)
    In a real app, this would load from data/parking_data.json
    """
    return {
        "occupied_slots": 15,
        "free_slots": 35,
        "total_slots": 50
    }


def check_for_system_errors():
    """
    (Your Task: PLM-9)
    Simulates a random error.
    In a real app, this would check actual hardware or logs.
    """
    # Simulate a 1 in 4 chance of an error
    if random.choice([True, False, False, False]):
        return "ERROR: Entry barrier sensor (ANPR) is unresponsive."
    return None  # No error


# --- Route ---

@dashboard_bp.route("/", methods=["GET"])
def dashboard():
    """
    This is the main dashboard route.
    It combines data from PLM-8 and PLM-9.
    """
    # 1. Get occupancy data (for PLM-8)
    occupancy_data = get_mock_occupancy_data()

    # 2. Check for errors (Your Task: PLM-9)
    error_message = check_for_system_errors()

    # 3. Render the HTML page, passing all data to it
    return render_template(
        "dashboard.html",
        data=occupancy_data,
        error_message=error_message  # This will be None if there is no error
    )
