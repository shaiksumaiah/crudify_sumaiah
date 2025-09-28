# main.py
#️⃣ Entry point of the application. 
#️⃣ It creates the FastAPI app and includes all routers (APIs).

from fastapi import FastAPI
import uvicorn
from crud import router as crud_router   # import our CRUD routes

# Create FastAPI app with a personalized title
app = FastAPI(title="Welcome Sumaiah FastAPI CRUD App 🚀")

# Include routes from crud.py
app.include_router(crud_router)

# Run server (only when running main.py directly, not when imported)
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
