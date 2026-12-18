from pathlib import Path
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "student_marks.csv")
model = LinearRegression()
model.fit(df[["Hours"]], df["Marks"])
joblib.dump(model, BASE_DIR / "linear_model.joblib")
print("Model trained and saved successfully.")
print(f"Slope: {model.coef_[0]:.4f}")
print(f"Intercept: {model.intercept_:.4f}")
print("Prediction for 5 hours:", round(float(model.predict(pd.DataFrame({"Hours": [5]}))[0]), 2))
