from pydantic import BaseModel
from datetime import datetime

class ModelCreate(BaseModel):
    type: str
    metrics: float
    path_model: str | None = None  # nada de timestamp aqui

class ModelPublic(ModelCreate):
    id: int
    timestamp: datetime

class ModelUpdate(BaseModel):
    type: str
    metrics: float
    path_model: str
    timestamp: datetime | None = None
