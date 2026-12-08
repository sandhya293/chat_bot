from sqlalchemy.orm import relationship
from  app.database import Base
# from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    ForeignKey
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    role = Column(Text)
    name = Column(Text)
    email = Column(Text)
    phone = Column(Integer)
    password = Column(String)
    create_at = Column(DateTime)
    updated_at = Column(DateTime)
    
class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True)
    name = Column(String)


class document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    
class Chat(Base):
    __tablename__ = "chats"
    

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    project_id = Column(Integer, ForeignKey("projects.id"))
    ai_model = Column(String)
    temp = Column(String)
    context = Column(String)
    project = Column(String)
    created_at = Column(DateTime)
    is_project = Column(bool)


class History(Base):
    __tablename__ = "user_chat_history"

    id = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey("chats.id"))

    system_message = Column(String)
    human_message = Column(String)
    ai_message = Column(String)
    prompt_token = Column(Integer)
    document_path = Column(String)
    output_token = Column(Integer)
    total_time_taken = Column(String)


