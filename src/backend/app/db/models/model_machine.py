from sqlalchemy import Column, Integer, String, DateTime, Float, func, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from ..database import Base

class Model_Machine(Base):
    __tablename__ = "model_machine"

    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    model_id = Column(Integer, ForeignKey("models.id"), nullable=False)
    activate = Column(Boolean, nullable=False)

    machine = relationship("Machine", back_populates="model_machines")
    model = relationship("Model", back_populates="model_machines")

