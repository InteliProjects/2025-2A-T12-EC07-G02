from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...db import database
from ...schemas import prediction_made_schema
from ...services import prediction_made_service
from ...utils import exceptions, security


router = APIRouter()


# Rota para buscar todas as predições
@router.get("/all", response_model=List[prediction_made_schema.PredictionMadePublic])
def read_predictions_made(
    skip: int = 0,
    limit: int = 100, 
    db: Session = Depends(database.get_db), 
    login =  Depends(security.get_current_user)
):
    
    predictions = prediction_made_service.get_all_predictions_made(db, skip=skip, limit=limit)
    return predictions


# Rota para buscar predição por id
@router.get("/{id}", response_model=prediction_made_schema.PredictionMadePublic)
def read_prediction_made(
    id: int,
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):
    prediction = prediction_made_service.get_prediction_made_by_id(db, id=id)
    if not prediction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Predição {id} não encontrada"
        )
    return prediction


# Rota para cadastro de nova predição
@router.post("/add", response_model=prediction_made_schema.PredictionMadePublic, status_code=status.HTTP_201_CREATED)
def add_prediction_made(
    prediction: prediction_made_schema.PredictionMadeCreate, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    try:
        new_prediction = prediction_made_service.create_prediction_made(db=db, prediction=prediction)
        return new_prediction
    except exceptions.MachineNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e), 
        )
    except exceptions.ModelNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e), 
        )

# Rota para buscar predição por id
@router.get("machine_id/{machine_id}", response_model=prediction_made_schema.PredictionMadePublic)
def read_prediction_made_by_machine(
    machine_id: int,
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):
    prediction = prediction_made_service.get_prediction_made_by_machine_id(db, machine_id=machine_id)
    if not prediction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Bomba com {id} não encontrada"
        )
    return prediction