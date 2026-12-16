
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory product database
products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Smartphone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 2000}
]


# Home route
@app.route("/")
def home():
    return jsonify({"message": "Product API is running"})


# Get all products
@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products), 200


# Get a single product
@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


# Add a new product
@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json(silent=True)

    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "Name and price are required"}), 400

    if not isinstance(data["name"], str) or not data["name"].strip():
        return jsonify({"error": "Invalid product name"}), 400

    if not isinstance(data["price"], (int, float)) or isinstance(data["price"], bool) or data["price"] <= 0:
        return jsonify({"error": "Price must be a positive number"}), 400

    new_product = {
        "id": max([p["id"] for p in products], default=0) + 1,
        "name": data["name"].strip(),
        "price": data["price"]
    }

    products.append(new_product)

    return jsonify(new_product), 201


# Run the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

