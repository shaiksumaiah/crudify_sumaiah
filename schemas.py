# schemas.py
#️⃣ Defines Pydantic schemas (used for request validation & response formatting).
#️⃣ Clients talk to the API using these schemas.

from pydantic import BaseModel, EmailStr

# Input schema (when creating or updating a user)
class UserCreate(BaseModel):
    name: str
    email: EmailStr

# Output schema (when returning user info)
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    # orm_mode allows conversion from model objects (like SQLAlchemy later)
    class Config:
        orm_mode = True
