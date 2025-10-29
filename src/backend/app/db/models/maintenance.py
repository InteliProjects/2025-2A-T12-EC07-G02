from sqlalchemy import Column, Integer, String, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class Maintenance(Base):
    __tablename__ = "maintenances"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=func.now())
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    note =  Column(String, nullable=True)

    machine = relationship("Machine", back_populates="maintenances")