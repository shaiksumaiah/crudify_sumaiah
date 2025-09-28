# CRUDify Sumaiah 🚀
Welcome to **CRUDify Sumaiah**, a professional FastAPI CRUD app built by Sumaiah.  
This project demonstrates a clean, modular structure for building REST APIs using FastAPI.

---

## 🗂 Project Structure

crudify_sumaiah/
│── main.py # Entry point, boots up FastAPI app
│── crud.py # All CRUD routes and logic
│── models.py # Internal data models
│── schemas.py # Pydantic schemas (input/output validation)
│── database.py # In-memory database (list of users)
│── requirements.txt # Python dependencies


---

## ⚡ Features

- Fully modular FastAPI project structure
- CRUD operations for **Users**
  - Create, Read (all & single), Update, Delete
- In-memory database (easy to switch to real DB later)
- API documentation via Swagger UI & ReDoc
- Professional and clean code with comments

---

## 🛠 Installation & Setup

1️⃣ **Clone the repository** (if using GitHub):

```bash
git clone <your-repo-url>
cd crudify_sumaiah

2️⃣ Create a virtual environment (recommended):

python -m venv venv
Activate the environment:

Windows:

venv\Scripts\activate


Linux / Mac:

source venv/bin/activate

3️⃣ Install dependencies:

pip install -r requirements.txt

🚀 Run the App

Start the FastAPI server:

uvicorn main:app --reload


The server will start at: http://127.0.0.1:8000

--reload → auto-reloads when you change code

📚 API Documentation

Swagger UI (interactive API docs):
http://127.0.0.1:8000/docs

ReDoc (clean docs view):
http://127.0.0.1:8000/redoc

🔹 API Endpoints
Method	Endpoint	Description
POST	/users/	Create a new user
GET	/users/	Get all users
GET	/users/{id}	Get user by ID
PUT	/users/{id}	Update user by ID
DELETE	/users/{id}	Delete user by ID
📌 Example: Create User

Request (POST /users/)

{
  "name": "Shaik",
  "email": "shaik@example.com"
}


Response

{
  "id": 1,
  "name": "Shaik",
  "email": "shaik@example.com"
}

🏗 Notes

Current database is in-memory → all data is lost when server restarts.

You can replace database.py with real database logic later (PostgreSQL, MySQL, SQLite).

Project is structured to scale easily for multiple modules (products, orders, etc.).

-------------------------------------------------------------------------------------
