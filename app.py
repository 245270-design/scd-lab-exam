
from flask import Flask, request, jsonify
from fee import calculate_fee

app = Flask(__name__)

quotes = []

API_KEY = "secret123"


@app.route("/quotes", methods=["POST"])
def create_quote():

    if request.headers.get("X-API-Key") != API_KEY:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    if "kind" not in data or "quantity" not in data:
        return jsonify({"error": "Missing fields"}), 400

    kind = data["kind"]
    quantity = data["quantity"]

    if not isinstance(kind, str):
        return jsonify({"error": "Invalid kind"}), 400

    if type(quantity) != int or quantity < 1:
        return jsonify({"error": "Invalid quantity"}), 400

    try:
        fee = calculate_fee(kind, quantity)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    quote = {
        "kind": kind,
        "quantity": quantity,
        "fee": fee
    }

    quotes.append(quote)

    return jsonify(quote), 201


@app.route("/quotes", methods=["GET"])
def get_quotes():
    return jsonify(quotes), 200


if __name__ == "__main__":
    app.run(debug=True)
