from flask import Blueprint, jsonify


entry_bp = Blueprint("entry", __name__)


@entry_bp.route("/", methods=["GET"])
def entry_home():
    return jsonify({"message": "Entry gate operational"})
