from pydantic import BaseModel

class RegionBase(BaseModel):
    region: str

class RegionCreate(RegionBase):
    pass

class RegionSchema(RegionBase):
    id: int

    class Config:
        from_attributes = True
