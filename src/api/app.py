from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import xgboost as xgb
import pandas as pd
import yaml
from pathlib import Path
import logging
from src.utils.logging import setup_logging

# Set up logging
setup_logging("api.log")
logger = logging.getLogger(__name__)

# Load config
CFG = yaml.safe_load(open("configs/infer.yaml"))

# Initialize FastAPI app
app = FastAPI(
    title="Iris Classification API",
    description="A simple API for Iris flower classification",
    version="1.0.0",
)

# Load model
try:
    model = xgb.XGBClassifier()
    model.load_model(CFG["model_uri"])
    logger.info(f"Model loaded from {CFG['model_uri']}")
except Exception as e:
    logger.error(f"Failed to load model: {str(e)}")
    raise


class IrisRequest(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

    class Config:
        schema_extra = {
            "example": {
                "sepal_length": 5.1,
                "sepal_width": 3.5,
                "petal_length": 1.4,
                "petal_width": 0.2,
            }
        }


class IrisResponse(BaseModel):
    class_id: int
    probability: float


@app.get("/health")
def health():
    """Health check endpoint."""
    return {"status": "healthy", "model_loaded": True}


@app.post("/predict", response_model=IrisResponse)
def predict(request: IrisRequest):
    """Make a prediction for Iris class."""
    try:
        # Convert request to DataFrame
        X = pd.DataFrame([request.dict()])

        # Get prediction and probability
        pred = model.predict(X)[0]
        prob = max(model.predict_proba(X)[0])

        return {"class_id": int(pred), "probability": float(prob)}
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
