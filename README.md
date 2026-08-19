# AI-Mental-Health-Monitoring

AI-based mental health monitoring and prediction system using Machine Learning and FastAPI.

A student fills out a short check-in (screen time, sleep, study, stress, etc.) and a
RandomForest model trained on the "Student Social Media And Mental Health Impact"
dataset predicts a wellbeing score. Every submission is logged to a local SQLite database.

## Stack
- **Backend:** FastAPI + SQLAlchemy + SQLite
- **ML:** scikit-learn RandomForestRegressor (in `Mental_Health_Model.pkl`)
- **Frontend:** Plain HTML/CSS/JS (`mental_health_predictor.html`)

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

Option A — one command, both servers:
```bash
python run_all.py
```

Option B — run them separately:
```bash
uvicorn main:app --reload --port 8000       # backend + API docs at /docs
python -m http.server 8001                  # then open the frontend below
```

Then open **http://127.0.0.1:8001/mental_health_predictor.html** in your browser
(the page talks to the API at `http://127.0.0.1:8000`).

## Endpoints
- `GET /` — health check
- `POST /predict` — submit a check-in, get back `predicted_mental_health_score`
- `GET /history` — all past predictions, most recent first

## Features
- **Score prediction** — RandomForest model estimates a wellbeing score from your
  digital habits, sleep, study, and stress inputs.
- **Personalized recommendations** — after each check-in, the app looks at your
  specific inputs (low sleep, high screen time, high unlocks, high stress,
  low activity, burnout patterns) and shows targeted, actionable suggestions —
  not just generic advice.
- **History page** — "View past check-ins" (from the home screen or after a
  result) shows every check-in from `/history` in a table, plus a line chart
  of your score over time.
- **PDF report** — "Download PDF report" on the result screen exports your
  score, inputs, and recommendations as a PDF you can save or share.

## Bug fixes in this update
- **Category values now match the trained model.** The API schema and frontend
  previously used mis-cased/mis-spelled values (`"undergraduate"`, `"Linkedin"`,
  `"TokTok"`, `"Line"`, `"KaKaoTalk"`) that don't match the categories the model's
  encoder was actually trained on (`"Undergraduate"`, `"LinkedIn"`, `"TikTok"`,
  `"LINE"`, `"KakaoTalk"`). Every request was silently degraded because the
  encoder zeroed out unrecognized categories instead of erroring. Correct values
  were previously *rejected* by validation entirely.
- **`Avg_Daily_Usage_Hours` validation was wrong.** It required at least 6 hours/day,
  rejecting the majority of realistic (and training-data) values. Now allows 0–24.
- **Predicted score no longer rounds to a whole integer.** It now keeps one
  decimal place, matching the model's continuous output and the frontend's
  score-band thresholds (e.g. 7.5+).
- **Country grouping is computed server-side only**, instead of trusting a
  client-supplied `Grouped_country` field that could be spoofed or inconsistent.
- **`requirements.txt` was empty** — added pinned dependencies so `pip install`
  actually installs something.
- Minor cleanups: modern SQLAlchemy import, `run_all.py` now uses the current
  Python interpreter instead of assuming a global `uvicorn`/`python` on PATH.

## Known limitation
The training data only contains `Gender` values `Male`/`Female`. The API still
accepts `Other` for inclusivity, but the model has no signal for it (it's
encoded as all-zero), so predictions for that value rely purely on the other
inputs. Fixing this would require retraining on data that includes that category.
