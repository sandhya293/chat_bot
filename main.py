from fastapi import FastAPI
from app.routes import (
    chat_routes,
    user_routes,
    loader_routes,
)
app = FastAPI(debug=True)

@app.get("/")
def home():
    return {"message": "welcome to chat bot"}

app.include_router(chat_routes)
app.include_router(user_routes)
app.include_router(loader_routes)