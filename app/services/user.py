from fastapi import Depends
from sqlalchemy.orm import session
from app.database import get_db
from datetime import datetime
from app.models.model import (
    User
)
from app.schemas.schemas import (
    user
)

def get_user(id: int, db: session = Depends(get_db)):
    data = db.query(User).filter(User.id == id).first()
    return user(
          name = data.name,
          role = data.role,
          phone = str(data.phone),
          email = data.email,
    )


def create_user(user: user, db: session):
        try:
            db_user = User(
                role = user.role,
                name = user.name,
                email = user.email,
                phone = user.phone,
                create_at = datetime.now(),
                updated_at = datetime.now()
            )    
            db.add(db_user)
            db.flush()
            db.commit()
            return "user created successfully"
        except:
              return "error creating user"

def update_user(id: int, db: session, user: user):
        try:
            data = db.query(User).filter(User.id == id).first()
            for k,v in user.items:
                if v is not None:
                        setattr(data, k, v)
            db.flush()
            db.commit()
            db.refresh(data)
            return "user updated successfully"
        except:
              return "error updating user"
        
def delete(id: int, db: session):
        try:
            db.query(User).filter(User.id == id).delete()
            db.commit()
            return "user deleted successfully"
        except:
              return "error while deleting user"