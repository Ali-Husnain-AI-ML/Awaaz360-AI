from pathlib import Path

import json
import re
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent

CATEGORY_MODEL_PATH = BASE_DIR / "outputs" / "category_model" / "category_model.joblib"
SENTIMENT_MODEL_PATH = BASE_DIR / "outputs" / "sentiment_model" / "sentiment_model.joblib"
DATASET_PATH = BASE_DIR / "data" / "processed" / "multilingual_balanced_360.csv"
SUBMISSIONS_PATH = BASE_DIR / "data" / "processed" / "citizen_feedback_submissions.csv"

app = FastAPI(
    title="Awaaz360 API",
    description="Multilingual citizen feedback intelligence API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

category_model = None
sentiment_model = None


def load_models():
    global category_model, sentiment_model

    if CATEGORY_MODEL_PATH.exists():
        category_model = joblib.load(CATEGORY_MODEL_PATH)

    if SENTIMENT_MODEL_PATH.exists():
        sentiment_model = joblib.load(SENTIMENT_MODEL_PATH)


load_models()


def load_dataset():
    frames = []

    if DATASET_PATH.exists():
        frames.append(pd.read_csv(DATASET_PATH))

    if SUBMISSIONS_PATH.exists():
        frames.append(pd.read_csv(SUBMISSIONS_PATH))

    if not frames:
        return pd.DataFrame()

    return pd.concat(frames, ignore_index=True, sort=False).fillna("")



def get_department(category):
    departments = {
        "Roads & Infrastructure": "Communication & Works",
        "Water Supply": "Public Health Engineering",
        "Electricity": "Energy Department",
        "Sanitation": "Local Government",
        "Healthcare": "Health Department",
        "Education": "School Education Department",
        "Traffic": "Traffic Police",
        "General Complaints": "Relevant Government Department",
    }
    return departments.get(category, "Relevant Government Department")


def save_submission(record):
    SUBMISSIONS_PATH.parent.mkdir(parents=True, exist_ok=True)

    pd.DataFrame([record]).to_csv(
        SUBMISSIONS_PATH,
        mode="a",
        header=not SUBMISSIONS_PATH.exists(),
        index=False,
        encoding="utf-8-sig"
    )


def assess_priority(text):
    text_lower = text.lower()

    urgent_words = [
        "emergency", "life threatening", "fire", "accident",
        "collapsed", "dangerous", "critical", "hospital emergency"
    ]

    high_words = [
        "severe", "immediately", "urgent", "overflowing",
        "completely blocked", "no water", "no electricity",
        "major damage", "broken for weeks"
    ]

    if any(word in text_lower for word in urgent_words):
        return "Urgent", "Potential emergency-related keywords detected."

    if any(word in text_lower for word in high_words):
        return "High", "High-impact service disruption keywords detected."

    return "Medium", "Default preliminary priority; human review is recommended."


class FeedbackRequest(BaseModel):
    text: str


@app.get("/api/health")
def health():
    return {
        "status": "operational",
        "category_model_loaded": category_model is not None,
        "sentiment_model_loaded": sentiment_model is not None
    }


@app.get("/api/stats")
def stats():
    df = load_dataset()

    if df.empty:
        return {
            "total_samples": 0,
            "total_categories": 0,
            "total_languages": 0,
            "categories": {},
            "languages": {},
            "sentiments": {}
        }

    category_counts = (
        df["category"].value_counts().to_dict()
        if "category" in df.columns else {}
    )
    language_counts = (
        df["language"].value_counts().to_dict()
        if "language" in df.columns else {}
    )
    sentiment_counts = (
        df["sentiment"].value_counts().to_dict()
        if "sentiment" in df.columns else {}
    )

    return {
        "total_samples": int(len(df)),
        "total_categories": int(df["category"].nunique()) if "category" in df.columns else 0,
        "total_languages": len(supported_languages) if "language" in df.columns else 0,
        "categories": category_counts,
        "languages": language_counts,
        "sentiments": sentiment_counts
    }


@app.get("/api/dataset")
def dataset():
    df = load_dataset()

    if df.empty:
        return {"records": []}

    records = json.loads(df.to_json(orient="records", force_ascii=False))
    return {"records": records}


@app.post("/api/analyze")
def analyze_feedback(request: FeedbackRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(status_code=400, detail="Please enter feedback text.")

    if category_model is None:
        raise HTTPException(
            status_code=503,
            detail="Category model is not available. Check the model file."
        )

    try:
        category = str(category_model.predict([text])[0])

        sentiment = "Unavailable"
        sentiment_confidence = None

        if sentiment_model is not None:
            sentiment = str(sentiment_model.predict([text])[0])

            if hasattr(sentiment_model, "predict_proba"):
                probabilities = sentiment_model.predict_proba([text])[0]
                sentiment_confidence = round(float(max(probabilities)), 4)

        category_confidence = None
        if hasattr(category_model, "predict_proba"):
            probabilities = category_model.predict_proba([text])[0]
            category_confidence = round(float(max(probabilities)), 4)

        priority, priority_reason = assess_priority(text)

        result = {
            "text": text,
            "category": category,
            "sentiment": sentiment,
            "priority": priority,
            "priority_reason": priority_reason,
            "department": get_department(category),
            "category_confidence": category_confidence,
            "sentiment_confidence": sentiment_confidence
        }

        save_submission({
            "text": text,
            "category": category,
            "sentiment": sentiment,
            "priority": priority,
            "priority_reason": priority_reason,
            "department": get_department(category),
            "category_confidence": category_confidence,
            "sentiment_confidence": sentiment_confidence,
            "language": "Unspecified",
            "record_type": "Live submission"
        })

        return result

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

@app.delete("/api/submissions")
def clear_submissions():
    if SUBMISSIONS_PATH.exists():
        SUBMISSIONS_PATH.unlink()

    return {
        "success": True,
        "message": "Submission history cleared successfully."
    }


@app.delete("/api/submissions/{record_index}")
def delete_submission(record_index: int):
    if not SUBMISSIONS_PATH.exists():
        raise HTTPException(status_code=404, detail="No submission history found.")

    df = pd.read_csv(SUBMISSIONS_PATH)

    if record_index < 0 or record_index >= len(df):
        raise HTTPException(status_code=404, detail="Submission not found.")

    df = df.drop(df.index[record_index])
    df.to_csv(SUBMISSIONS_PATH, index=False, encoding="utf-8-sig")

    return {
        "success": True,
        "message": "Submission deleted successfully."
    }

@app.get("/api/submissions")
def get_submissions():
    if not SUBMISSIONS_PATH.exists():
        return {"records": []}

    df = pd.read_csv(SUBMISSIONS_PATH).fillna("")
    records = json.loads(df.to_json(orient="records", force_ascii=False))

    for index, record in enumerate(records):
        record["submission_index"] = index

    return {"records": records}


@app.delete("/api/dataset")
def clear_training_dataset():
    if not DATASET_PATH.exists():
        return {
            "success": True,
            "message": "Training dataset is already empty."
        }

    backup_path = DATASET_PATH.with_name(
        "multilingual_balanced_360.backup.csv"
    )

    import shutil
    shutil.copy2(DATASET_PATH, backup_path)
    DATASET_PATH.unlink()

    return {
        "success": True,
        "message": "Training dataset deleted. Backup created.",
        "backup": str(backup_path)
    }


