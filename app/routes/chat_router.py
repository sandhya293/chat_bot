from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from fastapi import Depends
from app.schemas.schemas import (
    ChatCreate
)
from app.services.chat import chat_create, get_history, chat_context
from app.database import get_db
from sqlalchemy.orm import session

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("")
def chats(Chat: ChatCreate, db: session = Depends(get_db)): 
    return chat_create(Chat, db)

@router.get("")
def get_chat(chat_id: int, db: session = Depends(get_db)):
    history =  get_history(chat_id, db)
    return history

@router.get("/history/{chat_id}")
def get_chat(chat_id:int ,db: session = Depends(get_db)):
    history =  get_history(chat_id, db)
    return history


@router.get("/context/{user_id}")
def get_chat_context(user_id:int ,db: session = Depends(get_db)):
    history =  chat_context(user_id, db)
    return history

# @router.delete("/")
# def delete_chat(chat_id: int, history_id:int, db: session = Depends(get_db)):
#     history =  get_history(chat_id, db)
#     return history
