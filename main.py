from fastapi import FastAPI
from app.routes import router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI running successfully!"}

app.include_router(router)
