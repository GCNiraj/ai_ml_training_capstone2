from fastapi import FastAPI
from pydantic import BaseModel
from prediction import predict
 
app = FastAPI(title="Spark Diabetes API")
 
class InputData(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int
 
@app.get("/")
def home():
    return {"message": "Spark Diabetes API Running"}
 
@app.post("/predict")
def predict_diabetes(data: InputData):
    return {"prediction": predict(data.dict())}