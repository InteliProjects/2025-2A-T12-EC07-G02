from sqlalchemy.orm import Session
from ..schemas import model_schema
from ..db.models import model as model_model
from ..utils import exceptions
from ..utils.supabase_client import supabase
import uuid
from datetime import datetime


BUCKET_NAME = "pump-models"


def get_model_by_id(db: Session, id: int):
    model = db.query(model_model.Model).filter(model_model.Model.id == id).first()

    if not model:
        raise exceptions.ModelNotFoundError()
    
    return model

def create_model(db: Session, model_data: model_schema.ModelCreate, file):
    filename = f"{uuid.uuid4()}_{file.filename}"
    path = f"models/{filename}"

    content = file.file.read()

    # upload
    res = supabase.storage.from_(BUCKET_NAME).upload(path, content)
    if getattr(res, "error", None):
        raise RuntimeError(f"Upload falhou: {res.error.message}")

    db_model = model_model.Model(
        type=model_data.type,
        metrics=model_data.metrics,
        path_model=path,
        timestamp=datetime.utcnow()
    )

    db.add(db_model)
    db.commit()
    db.refresh(db_model)
    return db_model

def get_all_models(db: Session, skip: int=0, limit: int=100):
    return db.query(model_model.Model).offset(skip).limit(limit).all()

def update_model(db: Session, model_data: model_schema.ModelUpdate, model_id: int):
    model = db.query(model_model.Model).filter(model_model.Model.id == model_id).first()

    if not model:
        raise exceptions.ModelNotFoundError()
    
    for field, value in model_data.dict(exclude_unset=True).items():
        setattr(model, field, value)
    
    db.commit()
    db.refresh(model)

    return model

def delete_model(db: Session, id: int):
    model = db.query(model_model.Model).filter(model_model.Model.id == id).first()

    if not model:
        raise exceptions.ModelNotFoundError()
    
    db.delete(model)
    db.commit()