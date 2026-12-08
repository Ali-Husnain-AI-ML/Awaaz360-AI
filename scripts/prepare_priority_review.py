import pandas as pd

source = "data/processed/multilingual_grammar_corrected.csv"
output = "data/processed/Awaaz360_Priority_Review.csv"

df = pd.read_csv(source)

df["suggested_priority"] = ""
df["priority_reviewed"] = False
df["priority_review_notes"] = ""

df.to_csv(output, index=False, encoding="utf-8-sig")

print("PRIORITY REVIEW FILE CREATED")
print("Records:", len(df))
print("Output:", output)
print("\nPriority guidelines:")
print("Low: Minor inconvenience or suggestion")
print("Medium: Normal service issue")
print("High: Major disruption or widespread impact")
print("Urgent: Immediate danger or critical safety risk")
