from flask import Blueprint, jsonify
from .services import get_message

main_routes = Blueprint("main", __name__)

@main_routes.route("/")
def home():
    message = get_message()
    return jsonify({"message": message})