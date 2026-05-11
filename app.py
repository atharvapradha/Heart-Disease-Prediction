from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib
import pandas as pd
import os

app = FastAPI(title="Heart Attack Prediction API")

# Load model and feature names
try:
    model = joblib.load("model.pkl")
    features = joblib.load("features.pkl")
except FileNotFoundError:
    model = None
    features = None
    print("Warning: model.pkl or features.pkl not found. Run train.py first.")

# Define the input data model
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

# Ensure the static directory exists
os.makedirs("static", exist_ok=True)

# Mount static files to serve the frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read(), status_code=200)

@app.post("/predict")
async def predict_heart_attack(data: PatientData):
    if model is None:
        return JSONResponse({"error": "Model not loaded. Train the model first."}, status_code=500)
    
    # Convert input data to dataframe to match model training format
    input_df = pd.DataFrame([data.model_dump()])
    
    # Make prediction
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]
    
    result = "High Risk" if prediction == 1 else "Low Risk"
    
    return {
        "prediction": int(prediction),
        "result": result,
        "probability": float(probability)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
