from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "linear_model.joblib"
if not MODEL_PATH.exists():
    raise FileNotFoundError("Run 'python train_model.py' to create the model.")

model = joblib.load(MODEL_PATH)
app = FastAPI(title="Student Marks Prediction", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

class StudentInput(BaseModel):
    hours: float = Field(..., ge=0, le=10, description="Study hours per day (0 to 10)")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": MODEL_PATH.exists()}

@app.post("/predict")
def predict(data: StudentInput):
    x = pd.DataFrame({"Hours": [data.hours]})
    prediction = float(model.predict(x)[0])
    prediction = max(0.0, min(100.0, prediction))
    return {"study_hours": data.hours, "predicted_marks": round(prediction, 2)}
