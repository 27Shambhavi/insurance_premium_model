from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field,field_validator
from typing import Annotated, Literal, Optional
import pickle
import pandas as pd
from fastapi.responses import JSONResponse
from schema.user_input import UserInput, tier_1_cities, tier_2_cities
from schema.prediction_response import PredictionResponse
from model.predict import predict_output,model,MODEL_VERSION


app = FastAPI()

@app.get('/')  #health check endpoint by humans
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API"}

@app.get('/health') #machine health check endpoint
def health_check():
    return {
        "status": "ok",
        "model_version": MODEL_VERSION,
        "model_loaded": model is not None
        }


@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    try:

        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={'response': prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})

    