import pandas as pd

source = "data/raw/feedback_dataset.csv"
output = "data/processed/feedback_deduplicated.csv"

df = pd.read_csv(source)

before = len(df)

# Remove exact repeated text within the same category
df["text_clean"] = df["text"].astype(str).str.strip().str.lower()

clean = df.drop_duplicates(
    subset=["text_clean", "category"],
    keep="first"
).copy()

clean = clean.drop(columns=["text_clean"])

clean.to_csv(output, index=False)

print("DATA CLEANING REPORT")
print("--------------------")
print("Original rows:", before)
print("Clean rows:", len(clean))
print("Removed duplicates:", before - len(clean))
print("Remaining duplicate texts:", clean["text"].duplicated().sum())

print("\nCATEGORY DISTRIBUTION:")
print(clean["category"].value_counts().to_string())

print("\nLANGUAGE DISTRIBUTION:")
print(clean["language"].value_counts().to_string())

print("\nSaved:", output)
