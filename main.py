from fastapi import FastAPI
from database import engine, Base
from routers import items
from routers import auth

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(items.router, prefix="/items", tags=["Items"])

@app.get("/")
def home():
    return {"message": "Structured FastAPI"}