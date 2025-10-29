from sqlalchemy.orm import Session
from ..schemas import user_schema
from ..db.models import user as user_model
from ..utils import security
from ..db.models import user as user_model, role as role_model
from ..utils import exceptions # 1. Importe suas exceções customizadas


def get_user_by_email(db: Session, email: str):
    return db.query(user_model.User).filter(user_model.User.email == email).first()

def create_user(db: Session, user: user_schema.UserCreate):
    if get_user_by_email(db, user.email):
        raise exceptions.UserAlreadyExistsError() 
    
    db_role = db.query(role_model.Role).filter(role_model.Role.id == user.role_id).first()
    if not db_role:
        raise exceptions.RoleNotFoundError(f"Role with id {user.role_id} not found")

    hashed_password = security.get_password_hash(user.password)
    db_user = user_model.User(
        email=user.email,
        name=user.name,
        hashed_password=hashed_password,
        role_id=user.role_id,
        is_temp_password=True,
        region_id = user.region_id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    
    if not user or not security.verify_password(password, user.hashed_password):
        raise exceptions.InvalidCredentialsError()
        
    return user

def get_all_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(user_model.User).offset(skip).limit(limit).all()

def change_password(db: Session, user_id: int, new_password: str):
    user = db.query(user_model.User).filter(user_model.User.id == user_id).first()
    if not user:
        return None
    
    user.hashed_password = security.get_password_hash(new_password)
    user.is_temp_password = False 
    db.commit()
    db.refresh(user)
    return user
