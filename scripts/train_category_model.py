import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, classification_report,
    ConfusionMatrixDisplay, f1_score
)

DATA = "data/processed/feedback_deduplicated.csv"
OUT = Path("outputs/category_model")
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
df = df.dropna(subset=["text", "category"])
df["text"] = df["text"].astype(str)

X = df["text"]
y = df["category"]

# 70% train, 15% validation, 15% test
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50,
    random_state=42, stratify=y_temp
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=15000,
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=1500,
        class_weight="balanced"
    ))
])

model.fit(X_train, y_train)

val_predictions = model.predict(X_val)
test_predictions = model.predict(X_test)

print("\nAWAAZ360 CATEGORY MODEL REPORT")
print("=" * 50)
print("Total:", len(df))
print("Train:", len(X_train))
print("Validation:", len(X_val))
print("Test:", len(X_test))

print("\nVALIDATION ACCURACY:",
      round(accuracy_score(y_val, val_predictions), 4))
print("VALIDATION MACRO F1:",
      round(f1_score(y_val, val_predictions, average="macro"), 4))

print("\nTEST ACCURACY:",
      round(accuracy_score(y_test, test_predictions), 4))
print("TEST MACRO F1:",
      round(f1_score(y_test, test_predictions, average="macro"), 4))

print("\nCLASSIFICATION REPORT:")
report = classification_report(
    y_test, test_predictions, zero_division=0
)
print(report)

with open(OUT / "classification_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

ConfusionMatrixDisplay.from_predictions(
    y_test, test_predictions, xticks_rotation=45,
    cmap="Blues", colorbar=False
)
plt.tight_layout()
plt.savefig(OUT / "confusion_matrix.png", dpi=200)
plt.close()

joblib.dump(model, OUT / "category_model.joblib")

print("\nMODEL SAVED:", OUT / "category_model.joblib")
print("CONFUSION MATRIX:", OUT / "confusion_matrix.png")
print("\nNOTE: Synthetic data results may overestimate real-world performance.")
