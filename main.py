import joblib
import pandas as pd
from typing import Literal

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from database import engine, SessionLocal, Base
from models import PredictionRecord

# ---------------------------------------------------------------------------
# Model + app setup
# ---------------------------------------------------------------------------
model = joblib.load("Mental_Health_Model.pkl")
app = FastAPI(title="Mental Health Prediction API")

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# The 10 countries the model was trained to recognize individually.
# Anything else collapses into "Other" (which is itself one of the
# trained categories). This MUST match the Grouped_country categories
# baked into the pickled model's OneHotEncoder.
TOP_COUNTRIES = [
    "India", "USA", "Canada", "Australia", "UK",
    "Germany", "Mexico", "Turkey", "France",
]


class PredictionResponse(BaseModel):
    predicted_mental_health_score: float


class StudentData(BaseModel):
    Age: int = Field(..., ge=10, le=100)
    Gender: Literal["Male", "Female", "Other"]
    Country: str
    # NOTE: these values must exactly match the categories the model's
    # OneHotEncoder was fit on (verified against the trained pipeline).
    Academic_Level: Literal["Undergraduate", "Graduate", "High School"]
    Most_Used_Platform: Literal[
        "Facebook", "Instagram", "KakaoTalk", "LINE", "LinkedIn",
        "Snapchat", "TikTok", "Twitter", "VKontakte", "WeChat",
        "WhatsApp", "YouTube",
    ]
    Purpose_Of_Use: Literal["Networking", "Education", "Entertainment", "News"]
    Avg_Daily_Usage_Hours: float = Field(..., ge=0, le=24)
    Daily_Unlocks: int = Field(..., ge=0)
    Study_Hours: float = Field(..., ge=0, le=24)
    Physical_Activity_Hours: float = Field(..., ge=0, le=24)
    Sleep_Hours_Per_Night: float = Field(..., ge=0, le=24)
    Stress_Level: Literal["Low", "Medium", "High", "Very High"]


@app.get("/")
def greet():
    return {"message": "Welcome to the Mental Health Prediction API"}


@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(PredictionRecord).order_by(PredictionRecord.created_at.desc()).all()


@app.post("/predict", response_model=PredictionResponse)
def predict(data: StudentData, db: Session = Depends(get_db)):
    # Grouping is computed server-side only — never trust a client-supplied
    # grouping, since it directly changes the model's prediction.
    country_group = data.Country if data.Country in TOP_COUNTRIES else "Other"

    input_row = pd.DataFrame([{
        "Age": data.Age,
        "Gender": data.Gender,
        "Academic_Level": data.Academic_Level,
        "Most_Used_Platform": data.Most_Used_Platform,
        "Purpose_Of_Use": data.Purpose_Of_Use,
        "Avg_Daily_Usage_Hours": data.Avg_Daily_Usage_Hours,
        "Daily_Unlocks": data.Daily_Unlocks,
        "Study_Hours": data.Study_Hours,
        "Physical_Activity_Hours": data.Physical_Activity_Hours,
        "Sleep_Hours_Per_Night": data.Sleep_Hours_Per_Night,
        "Stress_Level": data.Stress_Level,
        "Grouped_country": country_group,
    }])

    try:
        prediction = model.predict(input_row)[0]
    except Exception as exc:  # pragma: no cover - defensive
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}")

    # Keep one decimal place — the model outputs a continuous score
    # (e.g. 6.8), so rounding to a whole int throws away real signal.
    score = round(float(prediction), 1)

    record = PredictionRecord(
        Age=data.Age,
        Gender=data.Gender,
        Country=data.Country,
        Grouped_country=country_group,
        Academic_Level=data.Academic_Level,
        Most_Used_Platform=data.Most_Used_Platform,
        Purpose_Of_Use=data.Purpose_Of_Use,
        Avg_Daily_Usage_Hours=data.Avg_Daily_Usage_Hours,
        Daily_Unlocks=data.Daily_Unlocks,
        Study_Hours=data.Study_Hours,
        Physical_Activity_Hours=data.Physical_Activity_Hours,
        Sleep_Hours_Per_Night=data.Sleep_Hours_Per_Night,
        Stress_Level=data.Stress_Level,
        predicted_mental_health_score=score,
    )
    db.add(record)
    db.commit()

    return PredictionResponse(predicted_mental_health_score=score)
