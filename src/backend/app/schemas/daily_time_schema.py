from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DailyTimeBase(BaseModel):
    start_timestamp: datetime
    end_timestamp: Optional[datetime] = None
    machine_id: int

class DailyTimeCreate(DailyTimeBase):
    start_timestamp: datetime
    end_timestamp: Optional[datetime] = None
    machine_id: int

class DailyTimeUpdate(BaseModel):
    machine_id: int
    end_timestamp: Optional[datetime] = None


class DailyTimePublic(DailyTimeBase):
    id: int
    usage_time: Optional[float] = None 

    class Config:
        from_attributes = True