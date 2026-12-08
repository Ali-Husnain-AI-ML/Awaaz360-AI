import pandas as pd

df = pd.read_csv("data/processed/Awaaz360_Priority_Review.csv")

print("PRIORITY REVIEW — SAMPLE INSPECTION")
print("=" * 65)

for category in df["category"].dropna().unique():
    print(f"\nCATEGORY: {category}")
    for language in ["English", "Urdu", "Roman Urdu"]:
        sample = df[
            (df["category"] == category) &
            (df["language"] == language)
        ].head(2)

        print(f"\n  {language}:")
        for _, row in sample.iterrows():
            print("  -", row["text"])

