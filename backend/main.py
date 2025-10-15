from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

# Load model and scaler
import os
# Get the absolute path to the model directory
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
model_dir = os.path.join(parent_dir, "model")
model_path = os.path.join(model_dir, "knn_model.pkl")
scaler_path = os.path.join(model_dir, "scaler.pkl")


model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

# Initialize FastAPI
app = FastAPI(
    title="Disease Risk Predictor API",
    description="API for predicting heart disease risk using KNN model",
    version="1.0.0"
)

# Health check endpoint
@app.get("/")
def health_check():
    return {"status": "healthy", "message": "Disease Risk Predictor API is running"}

# Allow CORS so Streamlit can access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Input schema
class PatientData(BaseModel):
    age: int
    sex: int
    cp: int
    trestbps: int
    chol: int
    fbs: int
    restecg: int
    thalach: int
    exang: int
    oldpeak: float
    slope: int
    ca: int
    thal: int

# Prediction endpoint
@app.post("/predict")
def predict_disease(data: PatientData):
    try:
        input_array = np.array([[data.age, data.sex, data.cp, data.trestbps, data.chol,
                                 data.fbs, data.restecg, data.thalach, data.exang, data.oldpeak,
                                 data.slope, data.ca, data.thal]])
        input_scaled = scaler.transform(input_array)
        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled).max() if hasattr(model, "predict_proba") else None
        
        return {"prediction": int(prediction), "probability": float(probability) if probability else None}
    except Exception as e:
        print(f"Error in prediction: {str(e)}")
        return {"error": str(e)}
