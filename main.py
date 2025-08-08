from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load trained model
ml = joblib.load(r"D:\folder\ml_model.pkl")

# Class names for Iris dataset
spec_cls = ['setosa', 'versicolor', 'virginica']

# Define input schema
class IrisInp(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# Create FastAPI app
app = FastAPI()

@app.get('/')
def read_root():
    return {"message": "Welcome to the Iris flower species prediction API"}

@app.post('/prd')
def prediction(data: IrisInp):
    fea = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
    prd_out = ml.predict(fea)
    species = spec_cls[int(prd_out[0])]
    return {"Predicted_Species": species}