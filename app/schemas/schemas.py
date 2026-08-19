from pydantic import BaseModel
import datetime

class user(BaseModel):
    role: str
    name: str
    phone: str
    email: str
    user_id: int = None
    password: str = None

class Login(BaseModel):
    email: str
    password: str

class ChatCreate(BaseModel):
    user_id: int
    chat_id: int = None
    system_message: str
    human_message: str

class ChatHistory(BaseModel):
    ai_message: str
    system_message: str
    human_message: str

class ExsistingChat(BaseModel):
    id: int
    user_id: int
    ai_model: str
    temp: str
    created_at: str