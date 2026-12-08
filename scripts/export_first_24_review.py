import pandas as pd

source = "data/processed/Awaaz360_Priority_Review.csv"
output = "data/processed/Awaaz360_First_24_Review.xlsx"

df = pd.read_csv(source)

review = df[
    df["suggested_priority"].fillna("").astype(str).ne("")
].copy()

review.to_excel(output, index=False)

print("24 RECORD REVIEW WORKBOOK CREATED")
print("Records:", len(review))
print("Output:", output)
print("\nPriority distribution:")
print(review["suggested_priority"].value_counts().to_string())
print("\nManual review status:")
print(review["manually_reviewed"].value_counts().to_string())
