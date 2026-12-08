import pandas as pd

excel = "data/processed/Awaaz360_Manual_Review.xlsx"
csv = "data/processed/manual_review_queue.csv"

book = pd.read_excel(excel, sheet_name="Review")
original = pd.read_csv(csv)

ids = book["id"].astype(str)
book["id"] = ids

reviewed = book[book["manually_reviewed"].astype(str).str.lower() == "true"]

for _, row in reviewed.iterrows():
    mask = original["id"].astype(str) == str(row["id"])
    if not mask.any():
        continue

    for col in [
        "reviewed_text", "reviewed_category",
        "reviewed_sentiment", "reviewed_priority",
        "reviewer_notes"
    ]:
        value = row.get(col)
        if pd.notna(value):
            original.loc[mask, col] = value

    original.loc[mask, "manually_reviewed"] = True

original.to_csv(csv, index=False)

print("CSV synchronized successfully!")
print("Reviewed:", int(original["manually_reviewed"].sum()), "/ 400")
print("Pending:", int((~original["manually_reviewed"]).sum()))
