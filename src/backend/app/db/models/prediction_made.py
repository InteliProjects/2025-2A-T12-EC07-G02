from sqlalchemy import Column, Integer, DateTime, Boolean, String, func, ForeignKey, Float
from sqlalchemy.orm import relationship
from ..database import Base

class PredictionMade(Base):
    __tablename__ = "predictions_made"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=func.now())
    button_request = Column(Boolean, nullable=True, default=False)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    model_id = Column(Integer, ForeignKey("models.id"), nullable=False)
    prediction = Column(Float, nullable=False)

    machine = relationship("Machine", back_populates="predictions")
    model = relationship("Model", back_populates="predictions")