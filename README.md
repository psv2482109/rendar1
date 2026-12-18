# Student Marks Prediction – Simple Linear Regression

A complete teaching demo: CSV dataset, scikit-learn training script, FastAPI backend, and browser-based frontend.

## Files
- `main.py` – FastAPI application and `/predict` endpoint
- `train_model.py` – trains and saves the Linear Regression model
- `student_marks.csv` – sample training data
- `linear_model.joblib` – trained model artifact
- `static/index.html` – user input form and prediction display
- `requirements.txt` – Python dependencies

## Run locally (Windows PowerShell)
Open PowerShell in this project folder:

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 train_model.py
py -3.12 -m uvicorn main:app --reload
```

If `py` is not recognised, use the launcher path:

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Launcher\py.exe" -3.12 -m pip install -r requirements.txt
& "$env:LOCALAPPDATA\Programs\Python\Launcher\py.exe" -3.12 train_model.py
& "$env:LOCALAPPDATA\Programs\Python\Launcher\py.exe" -3.12 -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/` for the frontend, `http://127.0.0.1:8000/docs` for Swagger, and `http://127.0.0.1:8000/health` for health status.

Enter study hours between 0 and 10. The sample dataset is for demonstration only, not real grading.

## Push to GitHub
Create an empty GitHub repository, then run from this folder:

```powershell
git init
git add .
git commit -m "Initial student marks prediction project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/student-marks-linear-regression.git
git push -u origin main
```

Replace `YOUR_USERNAME`. If `origin` already exists, use `git remote set-url origin https://github.com/YOUR_USERNAME/student-marks-linear-regression.git` instead of `git remote add origin`.

## Deploy on Render
Create a Render Web Service from your GitHub repository.
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

The `.python-version` file requests Python 3.12.12. If Render does not offer that exact patch version, change it to a supported Python 3.12 patch version shown in Render logs.

The frontend is served at `/`; API docs are at `/docs`.
