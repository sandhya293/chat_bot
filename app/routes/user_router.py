from fastapi import Depends, APIRouter
from sqlalchemy.orm import session
from app.database import get_db
from app.services.user import get_user, create_user, update_user, delete
from app.schemas.schemas import (
    user
)
router = APIRouter(prefix="/user", tags=["user"])

@router.get("/{id}", response_model=user)
def create_user(user: user = Depends(get_user)): 
    return user


@router.post("/create")
def create_user(user: user, db: session = Depends(get_db)): 
    message = create_user(user=user, db=db)  
    return {"message": message}

@router.put("/update/{id}")
def update_user(user: user, db: session = Depends(get_db)):
    message = update_user(id, db, user)
    return {"message": message}

@router.delete("/delete/{id}")
def delete(id: int, db: session = Depends(get_db)):
    message = delete(id, db)
    return {"message": message}