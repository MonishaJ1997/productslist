from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Sample in-memory products
products = [
    {"id": 1, "name": "Laptop", "price": 1200, "description": "High-performance laptop"},
    {"id": 2, "name": "Smartphone", "price": 800, "description": "Latest smartphone"},
    {"id": 3, "name": "Headphones", "price": 150, "description": "Noise-cancelling headphones"},
    {"id": 4, "name": "Keyboard", "price": 70, "description": "Mechanical keyboard"},
    {"id": 5, "name": "Mouse", "price": 50, "description": "Wireless mouse"}
]

@app.route("/")
def index():
    return render_template("index.html", products=products)

@app.route("/api/products")
def get_products():
    query = request.args.get("q", "").lower()
    filtered = [p for p in products if query in p["name"].lower()] if query else products
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=True)
