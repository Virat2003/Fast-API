from fastapi import FastAPI,Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator,computed_field
from typing import List , Dict, Optional, Annotated,Literal
import pandas as pd
import numpy as np
import pickle
from Schema.user_input import UserInput
from model.predict import predict_output

app= FastAPI()

        
@app.post("/predict")
def predict_premium(data:UserInput):

    input_df = {
        "bmi":data.bmi,
        "age_group":data.age_grouped,
        "lifestyle_risk":data.lifestyle_risk,
        "city_tier":data.city_tier,
        "income_lpa":data.income_lpa,
        "occupation":data.occupation
    }
    try:
        prediction = predict_output(input_df)
    
        return JSONResponse(status_code=200,content={"prediction":prediction})

    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))
