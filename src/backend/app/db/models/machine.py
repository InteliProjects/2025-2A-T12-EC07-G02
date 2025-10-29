from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class Machine(Base):
    __tablename__ = "machines"

    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, nullable=False)
    contractor = Column(String, nullable=False)
    mean_time = Column(Float, nullable=True)
    code = Column(Integer, nullable=False)
    region_id = Column(Integer, ForeignKey("regions.id"), nullable=False)

    maintenances = relationship("Maintenance", back_populates="machine")
    predictions = relationship("PredictionMade", back_populates="machine")
    daily_times = relationship("DailyTime", back_populates="machine")
    model_machines = relationship("Model_Machine", back_populates="machine")
    region = relationship("Region", back_populates="machines")


