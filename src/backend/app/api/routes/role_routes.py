from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ...db import database
from ...schemas import role_schema, user_schema
from ...services import role_service
from ...utils import exceptions, security
from typing import List


router = APIRouter()


# Rota para criar "role"
# Esse parta da linha: "admin_user: user_schema.UserPublic = Depends(security.get_current_admin_user)" significa que a rota é protegida somente para usuários que são admin
@router.post("/create", response_model=role_schema.RoleSchema, status_code=status.HTTP_201_CREATED)
def create_role(
    role: role_schema.RoleCreate, 
    db: Session = Depends(database.get_db), 
    admin_user: user_schema.UserPublic = Depends(security.get_current_admin_user)
):

    try:
        new_role = role_service.create_role(db=db, role=role)
        return new_role
    except exceptions.RoleAlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role already registered",
        )

# Rota para listar todos as roles, rota somente para admin
@router.get("/all", response_model=List[role_schema.RoleSchema])
def get_all(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(database.get_db),
    admin_user: user_schema.UserPublic = Depends(security.get_current_admin_user)
):
    roles = role_service.get_all_roles(db, skip=skip, limit=limit)
    return roles
