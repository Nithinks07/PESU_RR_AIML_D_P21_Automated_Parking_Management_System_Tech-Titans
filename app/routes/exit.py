from flask import Blueprint, jsonify


exit_bp = Blueprint("exit", __name__)


@exit_bp.route("/", methods=["GET"])
def exit_home():
    return jsonify({"message": "Exit gate operational"})
