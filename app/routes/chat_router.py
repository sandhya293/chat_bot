from fastapi import APIRouter
from fastapi import Depends
from app.schemas.schemas import (
    ChatCreate
)
from app.services.chat import chat_create
from app.database import get_db
from sqlalchemy.orm import session

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/")
def chats(Chat: ChatCreate, db: session = Depends(get_db)):    
    return chat_create(Chat, db)