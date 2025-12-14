"""
Ice Cream Shop MIS - Database Initialization Script
This script creates the MongoDB collections and inserts sample data
"""

from pymongo import MongoClient
from passlib.hash import bcrypt

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["icecream_mis"]
# Clear existing data (optional - for fresh start)
db.users.delete_many({})
db.icecreams.delete_many({})
db.orders.delete_many({})

# Clear existing data (optional - for fresh start)
db.users.delete_many({})
db.icecreams.delete_many({})
db.orders.delete_many({})

print("Creating collections and inserting sample data...")

# 1. Create users collection with sample data
users = [
    {
        "name": "Admin User",
        "email": "admin@icecream.com",
        "password": bcrypt.hash("admin123"),
        "role": "admin"
    },
    {
        "name": "John Customer",
        "email": "john@example.com",
        "password": bcrypt.hash("customer123"),
        "role": "customer"
    },
    {
        "name": "Jane Smith",
        "email": "jane@example.com",
        "password": bcrypt.hash("customer123"),
        "role": "customer"
    }
]
db.users.insert_many(users)
print("✓ Users collection created with 3 sample users")

# 2. Create icecreams collection with sample data
icecreams = [
    {
        "name": "Vanilla Dream",
        "price": 4.99,
        "stock": 100,
        "description": "Classic vanilla ice cream made with real vanilla beans",
        "imageUrl": "https://images.unsplash.com/photo-1570197788417-0e82375c9371"
    },
    {
        "name": "Chocolate Fudge",
        "price": 5.99,
        "stock": 75,
        "description": "Rich chocolate ice cream with fudge chunks",
        "imageUrl": "https://images.unsplash.com/photo-1563805042-7684c019e1cb"
    },
    {
        "name": "Strawberry Bliss",
        "price": 5.49,
        "stock": 60,
        "description": "Fresh strawberry ice cream with real fruit pieces",
        "imageUrl": "https://images.unsplash.com/photo-1501443762994-82bd5dace89a"
    },
    {
        "name": "Mint Chocolate Chip",
        "price": 5.99,
        "stock": 80,
        "description": "Cool mint ice cream with dark chocolate chips",
        "imageUrl": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f"
    },
    {
        "name": "Cookies & Cream",
        "price": 6.49,
        "stock": 50,
        "description": "Vanilla ice cream loaded with Oreo cookie pieces",
        "imageUrl": "https://images.unsplash.com/photo-1527156231393-7023794f363c"
    }
]
db.icecreams.insert_many(icecreams)
print("✓ Ice creams collection created with 5 sample products")

# 3. Create orders collection with sample data
# Get user and product IDs for sample orders
admin_user = db.users.find_one({"role": "admin"})
customer_user = db.users.find_one({"email": "john@example.com"})
vanilla = db.icecreams.find_one({"name": "Vanilla Dream"})
chocolate = db.icecreams.find_one({"name": "Chocolate Fudge"})

orders = [
    {
        "userId": str(customer_user["_id"]),
        "items": [
            {"icecreamId": str(vanilla["_id"]), "qty": 2},
            {"icecreamId": str(chocolate["_id"]), "qty": 1}
        ],
        "total": 15.97,
        "status": "pending"
    },
    {
        "userId": str(customer_user["_id"]),
        "items": [
            {"icecreamId": str(chocolate["_id"]), "qty": 3}
        ],
        "total": 17.97,
        "status": "done"
    }
]
db.orders.insert_many(orders)
print("✓ Orders collection created with 2 sample orders")

print("\n=== Database initialization complete! ===")
print(f"Database: {db.name}")
print(f"Collections: {db.list_collection_names()}")
print("\nSample login credentials:")
print("Admin - Email: admin@icecream.com | Password: admin123")
print("Customer - Email: john@example.com | Password: customer123")
