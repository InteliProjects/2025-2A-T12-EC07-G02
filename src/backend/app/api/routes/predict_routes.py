from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ...db import database
from ...db.models import role as role_model
from ...schemas import predicao_schema
from ...services import predict_service
from ...utils import security
from ...utils import exceptions 
from ...utils import conecta_DW
from typing import List, Any
from ...schemas import prediction_made_schema

router = APIRouter()    

    
@router.post("/{machine_id}", response_model=prediction_made_schema.PredictionMadePublic)
def predict(
    machine_id: int, 
    db_dw: Session = Depends(conecta_DW.get_db_connection), 
    db: Session = Depends(database.get_db), 
    login = Depends(security.get_current_user)
)-> Any:

    return predict_service.get_predictions(machine_id, db_dw, db, button=True)