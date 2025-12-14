# Ice Cream Shop MIS - MongoDB Schema

## Database Name
`icecream_mis`

## Collections (Tables)

### 1. users
Stores user information for authentication and role-based access.

**Fields:**
- `_id`: ObjectId (auto-generated)
- `name`: String (user's full name)
- `email`: String (unique, used for login)
- `password`: String (bcrypt hashed password)
- `role`: String ("admin" or "customer")

**Example Document:**

### 2. icecreams
Stores ice cream product information.

**Fields:**
- `_id`: ObjectId (auto-generated)
- `name`: String (flavor name)
- `price`: Number (price in dollars)
- `stock`: Number (quantity available)
- `description`: String (product description)
- `imageUrl`: String (optional, URL to product image)

**Example Document:**

### 3. orders
Stores customer orders with items and status.

**Fields:**
- `_id`: ObjectId (auto-generated)
- `userId`: String (reference to users._id)
- `items`: Array of objects [{icecreamId: String, qty: Number}]
- `total`: Number (total order amount)
- `status`: String ("pending" or "done")

**Example Document:**

## How to Initialize
1. Start MongoDB server
2. Run the Flask app - collections are created automatically on first insert
3. Or use the `init_db.py` script to populate sample data
