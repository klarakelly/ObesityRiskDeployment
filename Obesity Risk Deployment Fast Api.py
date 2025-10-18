from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd
from fastapi.responses import JSONResponse
import traceback

app = FastAPI()

#load model
model = joblib.load('finalxgb.pkl')

class ObesityFeat(BaseModel):
    Gender: str
    Age: int
    Height: float
    Weight: float
    family_history_with_overweight: str
    FAVC: str
    FCVC: float
    NCP: float
    CAEC: str
    SMOKE: str
    CH2O: float
    SCC: str
    FAF: float
    TUE: float
    CALC: str
    MTRANS: str

@app.get("/")
def read_root():
    return {"message": "Welcome to XGB model API!"}

@app.post("/predict")
def predict_obesity(data: ObesityFeat):
    try:
        data_in = data.dict()

        # Urutkan kolom seperti saat training
        col_order = ['Gender', 'Age', 'Height', 'Weight', 'family_history_with_overweight',
                     'FAVC', 'FCVC', 'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC',
                     'FAF', 'TUE', 'CALC', 'MTRANS']
        features = pd.DataFrame([[data_in[col] for col in col_order]], columns=col_order)
        prediction = model.predict(features)

        return {'prediction': int(prediction[0])}


    except Exception as e:
        import traceback
        return {
            "error": str(e),
            "traceback": traceback.format_exc()
        }