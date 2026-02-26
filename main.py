from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
from vaccine_logic import get_vaccine_schedule

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "Mother & Baby Health API running"}

@app.get("/predict")
def predict_disease(mother_age: int, bp: int, baby_weight: float):
    prediction = model.predict([[mother_age, bp, baby_weight]])
    return {
        "disease_risk": "High Risk" if prediction[0] == 1 else "Low Risk"
    }

@app.get("/vaccine-reminder")
def vaccine_reminder(dob: str):
    return get_vaccine_schedule(dob)