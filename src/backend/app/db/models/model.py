from sqlalchemy import Column, Integer, String, DateTime, Float, func
from sqlalchemy.orm import relationship
from ..database import Base

class Model(Base):
    __tablename__ = "models"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False)
    timestamp = Column(DateTime, default=func.now())
    metrics = Column(Float, nullable=False)
    path_model = Column(String, nullable=False)
    

    predictions = relationship("PredictionMade", back_populates="model")
    model_machines = relationship("Model_Machine", back_populates="model")
