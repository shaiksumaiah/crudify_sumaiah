# database.py
#️⃣ A simple "in-memory database" for now.
#️⃣ Later, we can replace this with a real database (Postgres, MySQL, etc.).

from typing import List
from models import User

# Fake DB (list of users)
users_db: List[User] = []
