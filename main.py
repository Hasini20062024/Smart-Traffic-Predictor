import joblib
import pandas as pd
import numpy as np

from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from xgboost import XGBRegressor

bundle = joblib.load("traffic_prediction_model.pkl")

model = XGBRegressor()
model.load_model("traffic_xgboost.json")

scaler = bundle["scaler"]
encoder = bundle["encoder"]

numeric_features = bundle["numeric_features"]
categorical_features = bundle["categorical_features"]

app = FastAPI(
    title="Smart Traffic Predictor",
    description="Predict next-hour traffic volume using Machine Learning",
    version="1.0"
)

class TrafficInput(BaseModel):
    date_time: datetime
    traffic_volume: float
    temp: float
    rain_1h: float
    snow_1h: float
    clouds_all: float
    holiday: str = "None"
    weather_main: str = "Clear"


@app.get("/")
def home():
    return {"message": "Smart Traffic Predictor API is running!"}


@app.post("/predict")
def predict_traffic(data: TrafficInput):
    input_df = pd.DataFrame([data.model_dump()])

    input_df["hour"] = input_df["date_time"].dt.hour
    input_df["day_of_week"] = input_df["date_time"].dt.dayofweek
    input_df["month"] = input_df["date_time"].dt.month
    input_df["year"] = input_df["date_time"].dt.year
    input_df["is_weekend"] = (
        input_df["day_of_week"] >= 5
    ).astype(int)

    X_num = input_df[numeric_features]
    X_cat = input_df[categorical_features]

    X_num_scaled = scaler.transform(X_num)
    X_cat_encoded = encoder.transform(X_cat)

    X_final = np.hstack([X_num_scaled, X_cat_encoded])

    prediction = model.predict(X_final)[0]

    return {
        "predicted_next_hour_traffic": round(float(prediction), 2),
        "unit": "vehicles"
    }
