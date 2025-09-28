# crud.py
#️⃣ Contains all CRUD (Create, Read, Update, Delete) routes for users.
#️⃣ Uses FastAPI's APIRouter to keep things modular.

from fastapi import APIRouter, HTTPException
from typing import List
from models import User
from schemas import UserCreate, UserResponse
from database import users_db

# Create a router for user APIs
router = APIRouter(prefix="/users", tags=["Users"])

# CREATE User
@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate):
    new_id = len(users_db) + 1
    new_user = User(id=new_id, name=user.name, email=user.email)
    users_db.append(new_user)
    return new_user

# READ All Users
@router.get("/", response_model=List[UserResponse])
def get_users():
    return users_db

# READ User by ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

# UPDATE User
@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, updated: UserCreate):
    for user in users_db:
        if user.id == user_id:
            user.name = updated.name
            user.email = updated.email
            return user
    raise HTTPException(status_code=404, detail="User not found")

# DELETE User
@router.delete("/{user_id}")
def delete_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            users_db.remove(user)
            return {"message": "User deleted successfully"}
    raise HTTPException(status_code=404, detail="User not found")
