from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from  app.database import get_db
from app.dependencies import get_current_user
from app import models, schemas

router = APIRouter(prefix="/users", tags=["Usuarios"])

@router.get("/me", response_model=schemas.UserOut)
def read_own_profile(current_user: models.User = Depends(get_current_user)):
    return current_user

@router.get("/", response_model=List[schemas.UserOut])
def list_users(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.User).all()