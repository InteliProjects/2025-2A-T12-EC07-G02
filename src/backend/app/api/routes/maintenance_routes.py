from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ...db import database
from ...schemas import maintenance_schema
from ...services import maintenance_service
from ...utils import exceptions, security 
from typing import List
from datetime import datetime

router =APIRouter()

# Rota para buscar todas as manutenções
@router.get("/all", response_model=List[maintenance_schema.MaintenancePublic])
def read_maintenances(
    skip: int=0, 
    limit: int=100, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    maintenances = maintenance_service.get_all_maintenances(db, skip=skip, limit=limit)
    return maintenances

# Rota para buscar manutençẽos por id
@router.get("/{id}", response_model=maintenance_schema.MaintenancePublic)
def read_maintenance(
    id: int,
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):
    
    maintenance = maintenance_service.get_maintenance_by_id(db, id=id)
    if not maintenance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Manutenção {id} não encontrada"
        )
    return maintenance

# Rota para cadastro de nova manutenção
@router.post("/add", response_model=maintenance_schema.MaintenanceCreate, status_code=status.HTTP_201_CREATED)
def add_maintenance(
    maintenance: maintenance_schema.MaintenanceCreate, 
    db: Session = Depends(database.get_db), 
    login = Depends(security.get_current_user)
):
    
    try:
        new_maintenance = maintenance_service.create_maintenance(db=db, maintenance=maintenance)
        return new_maintenance
    except exceptions.MachineNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e), 
        )

# Rota para atualizar informaçẽos de uma manutenção específica
@router.put("/{id}", response_model=maintenance_schema.MaintenanceUpdate)
def update_maintenance(
    id: int, 
    maintenance_data: maintenance_schema.MaintenanceUpdate, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    return maintenance_service.update_maintenance(db, maintenance_data, id)

# Rota para deletar manutenções
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_maintenance(
    id: int, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    try:
        maintenance_service.delete_maintenance(db, id)
        return None
    except exceptions.MachineNotFoundError as e:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )