import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, f1_score

df = pd.read_csv("data/processed/feedback_deduplicated.csv")
df = df.dropna(subset=["text", "sentiment"])

X = df["text"].astype(str)
y = df["sentiment"].astype(str)

X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1,2), max_features=15000)),
    ("classifier", LogisticRegression(max_iter=1500, class_weight="balanced"))
])

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("SENTIMENT MODEL RESULTS")
print("Train:", len(X_train), "Validation:", len(X_val), "Test:", len(X_test))
print("Test Accuracy:", round(accuracy_score(y_test, pred), 4))
print("Macro F1:", round(f1_score(y_test, pred, average="macro"), 4))
print("\nClassification Report:\n")
print(classification_report(y_test, pred, zero_division=0))

out = Path("outputs/sentiment_model")
out.mkdir(parents=True, exist_ok=True)
joblib.dump(model, out / "sentiment_model.joblib")
print("Model saved:", out / "sentiment_model.joblib")
