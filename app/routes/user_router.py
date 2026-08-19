from fastapi import Depends, APIRouter, middleware
from sqlalchemy.orm import session
from app.database import get_db
from app.services.user import get_user, create_user, update_user, delete, login_user
from app.schemas.schemas import (
    user,
    Login
)
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/user", tags=["user"])


# @router.get("/{id}", response_model=user)
# def create_user(user: user = Depends(get_user)): 
#     return user
 
@router.post("/login")
def login(user_login: Login, db: session = Depends(get_db)): 
    response  = login_user(user_login, db)
    return response

@router.post("/create")
def  user_create(user: user, db: session = Depends(get_db)): 
    print(user)
    logger.info("request started for user creation")
    message = create_user(user=user, db=db)  
    return message

@router.put("/update/{id}")
def update_user(user: user, db: session = Depends(get_db)):
    message = update_user(id, db, user)
    return {"message": message}

@router.delete("/delete/{id}")
def delete(id: int, db: session = Depends(get_db)):
    message = delete(id, db)
    return {"message": message}