import pandas as pd
from pathlib import Path

source = Path("data/raw/feedback_dataset.csv")
output = Path("data/processed/manual_review_queue.csv")

df = pd.read_csv(source)

review = (
    df.groupby("category", group_keys=False)
      .sample(n=50, random_state=42)
      .sort_values(["category", "id"])
      .copy()
)

review["reviewed_text"] = ""
review["reviewed_category"] = ""
review["reviewed_sentiment"] = ""
review["reviewed_priority"] = ""
review["reviewer_notes"] = ""
review["manually_reviewed"] = False

review.to_csv(output, index=False, encoding="utf-8-sig")

print("Awaaz360 Review Queue Updated!")
print("Total records:", len(review))
print("\nCategory distribution:")
print(review["category"].value_counts())
print("\nSaved:", output)
