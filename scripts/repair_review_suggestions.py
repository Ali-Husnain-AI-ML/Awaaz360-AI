import pandas as pd

path = "data/processed/Awaaz360_Priority_Review.csv"
df = pd.read_csv(path)

# Ensure text columns have string dtype
for col in ["suggested_priority", "suggested_text", "suggestion_notes"]:
    if col not in df.columns:
        df[col] = ""
    df[col] = df[col].fillna("").astype(str)

if "manually_reviewed" not in df.columns:
    df["manually_reviewed"] = False

if "priority_reviewed" not in df.columns:
    df["priority_reviewed"] = False

priority_map = {
    "Roads & Infrastructure": "High",
    "Water Supply": "Medium",
    "Electricity": "Medium",
    "Sanitation": "Medium",
    "Healthcare": "High",
    "Education": "Medium",
    "Traffic": "High",
    "General Complaints": "Medium"
}

corrections = {
    "The healthcare facilities in our area is very poor.":
    "Healthcare facilities in our area are very poor.",
    "The education facilities in our area is very poor.":
    "Educational facilities in our area are very poor.",
    "The public services in our area is very poor.":
    "Public services in our area are very poor.",
    "ہمارے علاقے میں صفائی کا نظام کی صورتحال بہت خراب ہے۔":
    "ہمارے علاقے میں صفائی کے نظام کی صورتحال بہت خراب ہے۔",
    "ہمارے علاقے میں ٹریفک کا نظام کی صورتحال بہت خراب ہے۔":
    "ہمارے علاقے میں ٹریفک کے نظام کی صورتحال بہت خراب ہے۔",
    "Hamare ilaqay mein safai ka nizam ki surat e haal bohat kharab hai.":
    "Hamare ilaqay mein safai ke nizam ki surat-e-haal bohat kharab hai.",
    "Hamare ilaqay mein traffic ka nizam ki surat e haal bohat kharab hai.":
    "Hamare ilaqay mein traffic ke nizam ki surat-e-haal bohat kharab hai."
}

# First record of each category-language combination
first_samples = df.groupby(
    ["category", "language"]
).cumcount().eq(0)

for idx in df[first_samples].index:
    category = df.at[idx, "category"]
    original = df.at[idx, "text"]

    df.at[idx, "suggested_priority"] = priority_map.get(category, "Medium")
    df.at[idx, "suggestion_notes"] = (
        "AI-assisted suggestion; human verification required."
    )
    df.at[idx, "suggested_text"] = corrections.get(original, original)

# Suggestions are not human approval
df["manually_reviewed"] = False
df["priority_reviewed"] = False

df.to_csv(path, index=False, encoding="utf-8-sig")

# Verify saved file independently
check = pd.read_csv(path)
suggestions = check["suggested_priority"].fillna("").astype(str).ne("").sum()
corrections_count = (
    check["suggested_text"].fillna("").astype(str) != check["text"].astype(str)
).sum()

print("UPDATED AND VERIFIED")
print("Total records:", len(check))
print("Priority suggestions:", suggestions)
print("Text corrections:", corrections_count)
print("Manually reviewed TRUE:",
      check["manually_reviewed"].astype(str).str.lower().eq("true").sum())
print("Remaining without priority suggestion:", len(check) - suggestions)
