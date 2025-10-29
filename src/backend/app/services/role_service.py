from sqlalchemy.orm import Session
from ..db.models import role as role_model
from ..utils import exceptions 
from ..schemas import role_schema
from fastapi import Depends, HTTPException
from ..db import database
from ..db.models import role as role_model



def create_role(role: role_schema.RoleCreate, db: Session = Depends(database.get_db)):
    db_role = db.query(role_model.Role).filter(role_model.Role.role == role.role).first()
    if db_role:
        raise HTTPException(status_code=400, detail="Role already exists")
    
    new_role = role_model.Role(role=role.role)
    db.add(new_role)
    db.commit()
    db.refresh(new_role)

    return new_role


def get_all_roles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(role_model.Role).offset(skip).limit(limit).all()