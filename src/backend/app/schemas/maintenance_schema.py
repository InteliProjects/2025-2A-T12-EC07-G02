from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MaintenanceBase(BaseModel):
    timestamp: datetime
    machine_id: int

class MaintenanceCreate(MaintenanceBase):
    note: Optional[str] = None

class MaintenancePublic(MaintenanceBase):
    id: int
    note: Optional[str] = None

    class Config:
        from_attributes = True

class MaintenanceUpdate(MaintenanceBase):
    note: Optional[str] = None
