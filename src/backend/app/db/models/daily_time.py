from sqlalchemy import Column, Integer, DateTime, Float, ForeignKey, func
from sqlalchemy.orm import relationship
from ..database import Base

class DailyTime(Base):
    __tablename__ = "daily_time"

    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    start_timestamp = Column(DateTime, default=func.now())
    end_timestamp = Column(DateTime, nullable=True)
    usage_time = Column(Float, nullable=True)

    machine = relationship("Machine", back_populates="daily_times")