# app/routes/exit.py
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from flask import Blueprint, request, render_template, send_file
from modules.payment.calculator import calculate_fee
from modules.payment.reciept import generate_receipt
from app.utils import load_data, save_data
from datetime import datetime

exit_bp = Blueprint("exit", __name__)

@exit_bp.route("/", methods=["GET", "POST"])
def vehicle_exit():
    data = load_data("parking_data.json")  # ✅ loads full structure
    vehicles = data["vehicles"]            # ✅ list of vehicle logs

    if request.method == "POST":
        plate = request.form["plate"]

        # ✅ Find the vehicle that is still parked (exit_time=None)
        record = next(
            (v for v in vehicles if v["plate"] == plate and v.get("exit_time") is None),
            None
        )

        if not record:
            return "❌ Vehicle not currently parked or not found", 400

        exit_time = datetime.now().isoformat()
        fee, hours = calculate_fee(record["entry_time"], exit_time)

        record["exit_time"] = exit_time
        record["amount"] = fee

        save_data("parking_data.json", data)  # ✅ saves full structure

        os.makedirs("receipts", exist_ok=True)
        receipt_path = f"receipts/{plate}.pdf"
        generate_receipt(receipt_path, plate, hours, fee)

        return send_file(receipt_path, as_attachment=True)

    return render_template("exit.html")
