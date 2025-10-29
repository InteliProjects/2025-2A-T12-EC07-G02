from pydantic import BaseModel
from typing import Optional
from .region_schema import RegionSchema


class MachineBase(BaseModel):
    code: int

class MachineCreate(MachineBase):
    location: str
    contractor: str
    mean_time: Optional[float] = None
    region_id: int

class MachinePublic(MachineBase):
    id: int
    location: str
    contractor: str
    mean_time: Optional[float] = None
    region: RegionSchema


    class Config:
        from_attributes = True

class MachineUpdate(MachineBase):
    location: str
    contractor: str
    mean_time: float
    region_id: int
    
class MachineDelete(BaseModel):
    id: int