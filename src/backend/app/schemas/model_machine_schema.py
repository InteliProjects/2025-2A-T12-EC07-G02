from pydantic import BaseModel
from typing import Optional

class ModelMachineBase(BaseModel):
    machine_id: int
    model_id: int
    activate: bool

class ModelMachine(ModelMachineBase):
    id: int

class ModelMachineGet(BaseModel):
    id: Optional[int] = None
    machine_id: Optional[int] = None
    model_id: Optional[int] = None
    activate: Optional[bool] = None

class ModelMachineUpdate(BaseModel):
    machine_id: int
    activate: bool