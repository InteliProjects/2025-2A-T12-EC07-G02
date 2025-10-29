from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from ..database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_temp_password = Column(Boolean, default=True) 
    region_id = Column(Integer, ForeignKey("regions.id"), nullable=False)

    # Relacionamentos
    role = relationship("Role", back_populates="users")
    region = relationship("Region", back_populates="users")
