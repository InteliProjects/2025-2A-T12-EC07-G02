from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..database import Base

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    role = Column(String, unique=True, nullable=False, index=True)
   
    # Relacionamento com o modelo User
    users = relationship("User", back_populates="role")
