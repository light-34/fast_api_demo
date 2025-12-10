from fastapi import FastAPI
from app.api import user_router # Assuming you place user_router in v1
from app.core.database import Base, engine

# --- Function to create tables ---
def create_db_and_tables():
    # This checks all classes inheriting from Base (like User)
    # and creates the tables if they don't exist.
    Base.metadata.create_all(bind=engine)


app = FastAPI()

# --- Call the function on startup ---
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(user_router.router, prefix="/v1")

# ... other routers

# Now, when you run: uvicorn main:app --reload
# 1. The tables will be created in your MySQL database.
# 2. Your router endpoints can use `Depends(get_db)` to get a connection.