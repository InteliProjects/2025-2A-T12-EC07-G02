from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from ...db import database
from ...schemas import model_schema
from ...services import model_service
from ...utils import exceptions, security
from typing import List

router = APIRouter()

# Rota para listagem de modelos
@router.get("/all", response_model=List[model_schema.ModelPublic])
def read_models(
    skip: int=0,
    limit: int=100, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    models = model_service.get_all_models(db, skip, limit)
    return models

# Rota para buscar um modelo específico
@router.get("/{id}", response_model=model_schema.ModelPublic)
def read_model_by_id(
    id: int, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    model = model_service.get_model_by_id(db, id)

    if not model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Model {id} not found")
    
    return model

# Rota para adicionar modelos1
@router.post("/add", response_model=model_schema.ModelPublic, status_code=status.HTTP_201_CREATED)
def create_model(
    type: str = Form(...),
    metrics: float = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    
    try:
        new_model = model_service.create_model(
            db,
            model_schema.ModelCreate(type=type, metrics=metrics),
            file
        )
        return new_model
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

# Rota para atualizar as informações de um modelo específico
@router.put("/{id}", response_model=model_schema.ModelUpdate)
def update_model(
    id: int, 
    model_data: model_schema.ModelUpdate, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):

    return model_service.update_model(db, model_data, id)

# Rota para deletar modelo
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_model(
    id: int, 
    db: Session = Depends(database.get_db),
    admin_user = Depends(security.get_current_admin_user)
):
    try: 
        model_service.delete_model(db, id)
        return None
    except exceptions.ModelNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )