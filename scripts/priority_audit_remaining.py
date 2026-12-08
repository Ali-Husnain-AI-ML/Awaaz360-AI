import pandas as pd

path = "data/processed/Awaaz360_Priority_Review.csv"
df = pd.read_csv(path)

# Show records that still need priority suggestions
remaining = df[df["suggested_priority"].fillna("").eq("")].copy()

print("AWAaz360 PRIORITY REVIEW STATUS")
print("=" * 45)
print("Total records:", len(df))
print("Already suggested:", df["suggested_priority"].fillna("").ne("").sum())
print("Remaining records:", len(remaining))

print("\nREMAINING RECORDS BY CATEGORY:")
print(remaining["category"].value_counts().to_string())

print("\nREMAINING RECORDS BY LANGUAGE:")
print(remaining["language"].value_counts().to_string())

print("\nREMAINING RECORDS BY SENTIMENT:")
print(remaining["sentiment"].value_counts().to_string())

print("\nSAMPLE OF REMAINING TEXTS:")
print(
    remaining.groupby(["category", "language"], group_keys=False)
    .head(1)[["text", "category", "language", "sentiment"]]
    .to_string(index=False)
)
