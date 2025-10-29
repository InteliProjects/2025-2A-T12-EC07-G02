from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session

from ...db import database
from ...db.models import role as role_model
from ...schemas import user_schema, role_schema
from ...services import user_service
from ...utils import security
from ...utils import exceptions 
from typing import List


router = APIRouter()

# Rota para registro de usuário
@router.post("/register", response_model=user_schema.UserPublic, status_code=status.HTTP_201_CREATED)
def signup(user: user_schema.UserCreate, db: Session = Depends(database.get_db)):
    try:
        new_user = user_service.create_user(db=db, user=user)
        return new_user
    except exceptions.UserAlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    except exceptions.RoleNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e), 
        )

# Rota para login de usuário e cria o acess token
@router.post("/login")
def login(login_data: user_schema.UserLogin, db: Session = Depends(database.get_db)):
    try:
        user = user_service.authenticate_user(
            db, email=login_data.email, password=login_data.password
        )

        access_token = security.create_access_token(data={"sub": user.email})
        return {
            "access_token": access_token, 
            "token_type": "bearer",
            "must_change_password": user.is_temp_password,
            "role_id":user.role_id
            }
        
    except exceptions.InvalidCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

@router.post("/change-password", status_code=status.HTTP_200_OK)
def change_password(
    new_password: user_schema.resetPassword,
    current_user: user_schema.UserPublic = Depends(security.get_current_user),
    db: Session = Depends(database.get_db),
):
    user = user_service.change_password(db, current_user.id, new_password.password)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"msg": "Password updated successfully"}

# Rota de você mostrar seu perfil conforme seu login
# Verifica se o usuario ta logado: Depends(security.get_current_user)
@router.get("/me", response_model=user_schema.UserPublic)
def read_users_me(current_user: user_schema.UserInDB = Depends(security.get_current_user)):
    return current_user

# Rota para listar todos os usuários, rota somente para admin
@router.get("/all", response_model=List[user_schema.UserPublic])
def read_users(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(database.get_db),
    admin_user: user_schema.UserPublic = Depends(security.get_current_admin_user)
):
    users = user_service.get_all_users(db, skip=skip, limit=limit)
    return users
