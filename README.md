# ShopManagementSystem 🍦

A full-stack inventory and order management system for a retail shop, featuring a Vue.js frontend, Python/Flask REST API, and MongoDB backend, with separate customer and admin interfaces.

---

## ✨ Features

**Customer Portal**
- Browse products and place orders
- User registration and login
- View order history

**Admin Dashboard**
- Add, edit, and remove products
- View and fulfill customer orders
- Manage store inventory

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Vue.js, JavaScript, CSS |
| Backend | Python, Flask |
| Database | MongoDB (NoSQL) |
| API | RESTful API (Flask routes) |

---

## 🗂️ Project Structure

```
ShopManagementSystem/
├── frontend/     # Vue.js application
├── backend/      # Flask REST API
│   └── app.py    # Main application entry
├── db_info/      # DB init & seed scripts
├── screenshots/  # UI screenshots
└── PPT/          # Project presentation
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+ and npm
- MongoDB running locally on `mongodb://localhost:27017/`

### Backend (Flask + MongoDB)

```bash
cd backend
python -m venv newvenv
newvenv\Scripts\activate        # Windows
# source newvenv/bin/activate   # Mac/Linux

pip install -r requirements.txt
python app.py
# API available at http://localhost:8000
```

### Seed the Database (Optional)

```bash
cd backend/db_info
python init_db.py
```

### Frontend (Vue.js)

```bash
cd frontend
npm install
npm run dev
# App available at http://localhost:5173
```

---

## 🔑 Key Concepts Demonstrated

- **NoSQL data modeling** with MongoDB documents and collections
- **RESTful API** design using Python Flask with CRUD endpoints
- **Vue.js component architecture** with reactive state management
- **Separation of concerns** — distinct admin and customer UX flows
- **Database seeding** for reproducible development environments
