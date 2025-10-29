from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..database import Base

class Region(Base):
    __tablename__ = "regions"

    id = Column(Integer, primary_key=True, index=True)
    region = Column(String, unique=True, nullable=False, index=True)
   
    # Relacionamento
    users = relationship("User", back_populates="region")
    machines = relationship("Machine", back_populates="region")
