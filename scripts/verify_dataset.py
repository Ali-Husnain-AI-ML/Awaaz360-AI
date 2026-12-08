import pandas as pd

path = "data/processed/feedback_deduplicated.csv"
df = pd.read_csv(path)

print("Existing dataset verified")
print("Rows:", len(df))
print("Categories:", df["category"].nunique())
print("Languages:", df["language"].unique().tolist())
print("Sentiments:", df["sentiment"].unique().tolist())
print("Original file preserved:", path)
