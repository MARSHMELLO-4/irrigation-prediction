from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse
import pickle
import pandas as pd
import sklearn

with open('irrigation_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('crop_encoder.pkl', 'rb') as f:
    crop_encoder = pickle.load(f)

app = FastAPI(title="Irrigation Predictor")

class InputData(BaseModel):
    CropType: str = Field(..., description="Type of crop", examples=["Sugarcane", "Wheat", "Potato", "Paddy", "Coffee"])
    CropDays: int = Field(..., description="Number of days since planting", ge=0, le=365)
    SoilMoisture: int = Field(..., description="Soil moisture level", ge=0, le=1000)
    temperature: float = Field(..., description="Temperature in Celsius", ge=-50, le=50)
    Humidity: float = Field(..., description="Humidity percentage", ge=0, le=100)

@app.post("/predict")
def predict(input_data: InputData):
    input_df = pd.DataFrame([{
        "CropType": input_data.CropType,
        "CropDays": input_data.CropDays,
        "SoilMoisture": input_data.SoilMoisture,
        "temperature": input_data.temperature,
        "Humidity": input_data.Humidity
    }])

    try:
        input_df["CropType"] = crop_encoder.transform(input_df["CropType"])
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid CropType: {input_data.CropType}. Allowed values: {list(crop_encoder.classes_)}"
        )

    prediction = model.predict(input_df)[0]

    return JSONResponse(
        status_code=200,
        content={
            "prediction": int(prediction),
            "message": "Prediction successful"
        }
    )
