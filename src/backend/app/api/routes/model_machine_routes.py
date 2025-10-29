from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ...db import database
from ...db.models import role as role_model
from ...schemas import model_machine_schema 
from ...services import model_machine_service
from ...utils import security
from ...utils import exceptions 
from typing import List


router = APIRouter()

@router.post("/register", response_model=model_machine_schema.ModelMachine, status_code=status.HTTP_201_CREATED)
def create(
    model_machine: model_machine_schema.ModelMachineBase, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    try:
        new_model_machine = model_machine_service.create_model_machine(db=db, model_machine=model_machine)
        return new_model_machine
    except exceptions.ModelNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Model not found",
        )
    except exceptions.MachineNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Machine not found", 
        )
    
@router.get("/get_model_machine", response_model=List[model_machine_schema.ModelMachine])
def get_model_machine(
    filters: model_machine_schema.ModelMachineGet = Depends(),
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    try:
        return model_machine_service.get_model_machine(db=db, filters=filters)
    except exceptions.ModelNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Model not found",
        )
    except exceptions.MachineNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Machine not found",
        )
    
@router.get("/all", response_model=List[model_machine_schema.ModelMachine])
def read_model_machine(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    model_machine = model_machine_service.get_all_model_machine(db, skip=skip, limit=limit)
    return model_machine