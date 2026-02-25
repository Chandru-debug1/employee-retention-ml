from fastapi import FastAPI, HTTPException
import pandas as pd
import logging

from app.api.schemas import EmployeeInput
from app.api.model_loader import load_model
from app.core.logging_config import setup_logging

setup_logging()

app = FastAPI(
    title="Employee Retention API",
    version="1.0",
    description="Predict whether an employee will stay or leave."
)

model = load_model()


@app.get("/")
def health():
    return {"status": "Employee Retention API Running 🚀"}


@app.post("/predict")
def predict(input_data: EmployeeInput):

    try:
        df = pd.DataFrame([input_data.dict()])

        probability = model.predict_proba(df)[0][1]

        prediction = (
            "Employee Will Leave"
            if probability >= 0.5
            else "Employee Will Stay"
        )

        logging.info(f"Prediction made: {prediction} ({probability:.3f})")

        return {
            "prediction": prediction,
            "probability": round(float(probability), 3)
        }

    except Exception as e:
        logging.error(f"Prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Prediction failed.")