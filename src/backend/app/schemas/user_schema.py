from pydantic import BaseModel
from .role_schema import RoleSchema
from .region_schema import RegionSchema

class UserBase(BaseModel):

    email: str
    name: str

class UserCreate(UserBase):

    password: str
    role_id: int
    region_id: int

class UserLogin(BaseModel):

    email: str
    password: str

class UserPublic(UserBase):

    id: int
    role: RoleSchema
    region: RegionSchema


    class Config:
        from_attributes = True

class UserInDB(UserBase):

    id: int
    hashed_password: str
    role_id: int
    region_id: int

    class Config:
        from_attributes = True

class resetPassword(BaseModel):
    password: str

