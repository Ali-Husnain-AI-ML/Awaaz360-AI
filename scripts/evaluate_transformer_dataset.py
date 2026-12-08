import pandas as pd
from pathlib import Path
from transformers import pipeline
from sklearn.metrics import classification_report, accuracy_score

DATA = "data/processed/multilingual_balanced_360.csv"
OUT = Path("outputs/transformer_evaluation")
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
df = df.dropna(subset=["text", "sentiment", "language"]).copy()

df["actual"] = df["sentiment"].astype(str).str.lower().str.strip()

print("Loading Transformer...")
classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
)

predictions = []

for i in range(0, len(df), 8):
    batch = df["text"].iloc[i:i+8].astype(str).tolist()
    predictions.extend(classifier(batch, truncation=True))

df["predicted"] = [p["label"].lower() for p in predictions]
df["confidence"] = [round(p["score"], 4) for p in predictions]

labels = ["negative", "neutral", "positive"]

print("\nOVERALL TRANSFORMER RESULTS")
print("Samples:", len(df))
print("Accuracy:", round(accuracy_score(df["actual"], df["predicted"]), 4))
print(classification_report(
    df["actual"], df["predicted"],
    labels=labels, zero_division=0
))

print("\nLANGUAGE-WISE RESULTS")
for language, group in df.groupby("language"):
    print(f"\n{language} | Samples: {len(group)}")
    print("Accuracy:", round(
        accuracy_score(group["actual"], group["predicted"]), 4
    ))
    print(classification_report(
        group["actual"], group["predicted"],
        labels=labels, zero_division=0
    ))

df.to_csv(
    OUT / "transformer_predictions_360.csv",
    index=False,
    encoding="utf-8-sig"
)

with open(OUT / "evaluation_report.txt", "w", encoding="utf-8") as f:
    f.write("Awaaz360 Transformer Evaluation\n")
    f.write(f"Total samples: {len(df)}\n\n")
    f.write(classification_report(
        df["actual"], df["predicted"],
        labels=labels, zero_division=0
    ))

print("\nSaved predictions and report in:", OUT)
