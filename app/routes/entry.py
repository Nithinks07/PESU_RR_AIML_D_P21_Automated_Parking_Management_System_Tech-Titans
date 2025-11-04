from flask import Blueprint, jsonify, render_template, request
from modules.barrier.controller import open_entry_barrier
# We will use PLM-3 (ANPR) and PLM-5 (Logging) in the next steps
# from modules.anpr.plate_reader import simulate_plate_read

entry_bp = Blueprint("entry", __name__)


@entry_bp.route("/", methods=["GET"])
def entry_page():
    """Serves the main vehicle entry page."""
    # This renders the HTML file from app/templates/entry.html
    return render_template("entry.html", title="Entry Kiosk")


@entry_bp.route("/simulate_entry", methods=["POST"])
def simulate_entry():
    """
    Handles the simulated vehicle entry.
    This fulfills PLM-4 (Open Barrier)
    """

    # --- This part is for PLM-3 ---
    # For now, we'll just get the plate from the request
    data = request.get_json()
    plate = data.get('plate')

    if not plate:
        return jsonify({"status": "error", "message": "No plate provided."}), 400

    # --- This is the core of PLM-4 ---
    try:
        # Call the barrier simulation
        open_entry_barrier()

        # Send success response to the UI
        return jsonify({
            "status": "success",
            "message": f"Barrier Opened for {plate}",
            "plate": plate
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
