from datetime import datetime
from pydantic import BaseModel

class PredicaoBase(BaseModel):
    timestamp: datetime
    resource: str
    value: float


