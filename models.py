from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from database import Base


class PredictionRecord(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    Age = Column(Integer)
    Gender = Column(String)
    Country = Column(String)
    Grouped_country = Column(String)
    Academic_Level = Column(String)
    Most_Used_Platform = Column(String)
    Purpose_Of_Use = Column(String)
    Avg_Daily_Usage_Hours = Column(Float)
    Daily_Unlocks = Column(Integer)
    Study_Hours = Column(Float)
    Physical_Activity_Hours = Column(Float)
    Sleep_Hours_Per_Night = Column(Float)
    Stress_Level = Column(String)
    predicted_mental_health_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
