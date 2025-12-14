from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from passlib.hash import bcrypt

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb://localhost:27017/")
db = client["icecream_mis"]
users_col = db["users"]
ice_col = db["icecreams"]
orders_col = db["orders"]

# Helper: serialize Mongo _id
from bson.objectid import ObjectId
def to_str_id(doc):
    doc["_id"] = str(doc["_id"])
    return doc

# --- AUTH ---


@app.route("/api/auth/register", methods=["POST"])
def register():
    data = request.json
    email = data.get("email")
    password = data.get("password", "")[:72]  # TRUNCATE HERE
    role = data.get("role", "customer")
    if users_col.find_one({"email": email}):
        return jsonify({"message": "Email already exists"}), 400
    hashed = bcrypt.hash(password)
    users_col.insert_one({"name": data.get("name"), "email": email, "password": hashed, "role": role})
    return jsonify({"message": "User created"}), 201


@app.route("/api/auth/login", methods=["POST"])
def login():
    data = request.json
    user = users_col.find_one({"email": data.get("email")})
    if not user or not bcrypt.verify(data.get("password"), user["password"]):
        return jsonify({"message": "Invalid credentials"}), 401
    return jsonify({
        "message": "Login ok",
        "user": {"id": str(user["_id"]), "name": user["name"], "role": user["role"]}
    })

# --- ICE CREAMS (Admin CRUD) ---

@app.route("/api/icecreams", methods=["GET"])
def list_icecreams():
    items = [to_str_id(i) for i in ice_col.find()]
    return jsonify(items)

@app.route("/api/icecreams", methods=["POST"])
def create_icecream():
    data = request.json
    doc = {
        "name": data.get("name"),
        "price": float(data.get("price", 0)),
        "stock": int(data.get("stock", 0)),
        "description": data.get("description", ""),
        "imageUrl": data.get("imageUrl", "")
    }
    res = ice_col.insert_one(doc)
    doc["_id"] = str(res.inserted_id)
    return jsonify(doc), 201

@app.route("/api/icecreams/<id>", methods=["PUT"])
def update_icecream(id):
    data = request.json
    ice_col.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "name": data.get("name"),
            "price": float(data.get("price", 0)),
            "stock": int(data.get("stock", 0)),
            "description": data.get("description", ""),
            "imageUrl": data.get("imageUrl", "")
        }}
    )
    updated = ice_col.find_one({"_id": ObjectId(id)})
    return jsonify(to_str_id(updated))

@app.route("/api/icecreams/<id>", methods=["DELETE"])
def delete_icecream(id):
    ice_col.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Deleted"})

# --- ORDERS ---

@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.json
    doc = {
        "userId": data.get("userId"),
        "items": data.get("items", []),
        "total": float(data.get("total", 0)),
        "status": "pending"
    }
    res = orders_col.insert_one(doc)
    doc["_id"] = str(res.inserted_id)
    return jsonify(doc), 201

# in app.py
@app.route("/api/orders/<order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    data = request.json
    new_status = data.get("status", "pending")
    orders_col.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": new_status}}
    )
    updated = orders_col.find_one({"_id": ObjectId(order_id)})
    return jsonify(to_str_id(updated))


@app.route("/api/orders/my/<user_id>", methods=["GET"])
def my_orders(user_id):
    orders = [to_str_id(o) for o in orders_col.find({"userId": user_id})]
    return jsonify(orders)

@app.route("/api/orders", methods=["GET"])
def all_orders():
    orders = [to_str_id(o) for o in orders_col.find()]
    return jsonify(orders)

if __name__ == "__main__":
    app.run(port=8000, debug=True)
