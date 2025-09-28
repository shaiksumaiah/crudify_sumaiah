# models.py
#️⃣ Defines internal "data models" (how we represent data inside our app).
#️⃣ In real apps, this file will contain SQLAlchemy models (DB tables).

class User:
    def __init__(self, id: int, name: str, email: str):
        self.id = id
        self.name = name
        self.email = email
