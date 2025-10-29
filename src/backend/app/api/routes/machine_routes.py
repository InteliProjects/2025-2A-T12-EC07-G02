from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...db import database
from ...schemas import machine_schema
from ...services import machine_service
from ...utils import exceptions, security
from typing import List
from ...schemas import user_schema
from ...utils import security


router = APIRouter()

# Rota para listagem de máquinas
@router.get("/all", response_model=List[machine_schema.MachinePublic])
def read_machines(
    skip: int = 0, 
    limit: int = 100, 
    user: user_schema.UserInDB = Depends(security.get_current_user),
    db: Session = Depends(database.get_db)
):
    machines = machine_service.get_all_machines(db,user, skip=skip, limit=limit)
    return machines

# Rota para buscar uma máquina específica
@router.get("/{id}", response_model=machine_schema.MachinePublic)
def read_machine_by_id(
    id: int, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):
    
    machine = machine_service.get_machine_by_id(db, id)
    if not machine:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Machine {id} not found") 
    return machine

# Rota para adicionar máquinas
@router.post("/add", response_model=machine_schema.MachineCreate, status_code=status.HTTP_201_CREATED)
def create_machine(
    machine: machine_schema.MachineCreate, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):

    try:
        new_machine = machine_service.create_machine(db=db, machine=machine)
        return new_machine
    except exceptions.MachineNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )

# Rota para atualização das informações de uma máquina específica
@router.put("/{id}", response_model=machine_schema.MachineUpdate)
def update_machine(
    id: int, 
    machine_data: machine_schema.MachineUpdate, 
    db: Session = Depends(database.get_db), 
    admin_user = Depends(security.get_current_admin_user)
):

    return machine_service.update_machine(db, machine_data, id)

# Rota para deletar máquina
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_machine(
    id: int, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):

    try:
        machine_service.delete_machine(db, id)
        return None
    except exceptions.MachineNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )
