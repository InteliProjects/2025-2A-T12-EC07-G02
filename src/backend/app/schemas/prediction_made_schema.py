from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Optional


class PredictionMadeBase(BaseModel):
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    button_request: bool = False
    machine_id: int
    model_id: int
    prediction: float


class PredictionMadeCreate(PredictionMadeBase):
    pass


class PredictionMadePublic(PredictionMadeBase):
    id: int

    class Config:
        from_attributes = True
