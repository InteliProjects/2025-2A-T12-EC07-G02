from sqlalchemy.orm import Session
from ..schemas import prediction_made_schema
from ..db.models import prediction_made as prediction_made_model, machine as machine_model, model as model_model
from ..utils import exceptions


def get_prediction_made_by_id(db: Session, id: int):
    return db.query(prediction_made_model.PredictionMade).filter(prediction_made_model.PredictionMade.id == id).first()


def get_all_predictions_made(db: Session, skip: int = 0, limit: int = 100):
    return db.query(prediction_made_model.PredictionMade).offset(skip).limit(limit).all()


def create_prediction_made(db: Session, prediction: prediction_made_schema.PredictionMadeCreate):
    # Verificar se a máquina existe
    db_machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == prediction.machine_id).first()
    if not db_machine:
        raise exceptions.MachineNotFoundError(f"Machine with id {prediction.machine_id} not found")
    
    # Verificar se o modelo existe
    db_model = db.query(model_model.Model).filter(model_model.Model.id == prediction.model_id).first()
    if not db_model:
        raise exceptions.ModelNotFoundError(f"Model with id {prediction.model_id} not found")
    
    db_prediction = prediction_made_model.PredictionMade(
        timestamp=prediction.timestamp,
        button_request=prediction.button_request,
        machine_id=prediction.machine_id,
        model_id=prediction.model_id,
        prediction=prediction.prediction
    )
    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    return db_prediction

def get_prediction_made_by_machine_id(db: Session, machine_id: int):
    return db.query(prediction_made_model.PredictionMade).filter(prediction_made_model.PredictionMade.machine_id == machine_id).order_by(prediction_made_model.PredictionMade.timestamp.desc()).first()