import pandas as pd

path = "data/processed/Awaaz360_Priority_Review.csv"

df = pd.read_csv(path)

# New suggestion columns
df["suggested_text"] = df["text"]
df["suggested_priority"] = ""
df["suggestion_notes"] = ""
df["priority_reviewed"] = False

# Suggested priority by category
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

# Identify first sample from every category-language group
first_samples = df.groupby(
    ["category", "language"]
).cumcount().eq(0)

# Add suggestions only to these 24 samples
for idx in df[first_samples].index:
    category = df.at[idx, "category"]
    df.at[idx, "suggested_priority"] = priority_map.get(
        category, "Medium"
    )
    df.at[idx, "suggestion_notes"] = (
        "AI-assisted suggestion; verify severity and impact manually."
    )

# Exact grammar corrections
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

# Apply corrections only to the 24 selected samples
for idx in df[first_samples].index:
    original = df.at[idx, "text"]

    if original in corrections:
        df.at[idx, "suggested_text"] = corrections[original]

# Keep human-review status unchanged / false
df["manually_reviewed"] = False
df["priority_reviewed"] = False

df.to_csv(path, index=False, encoding="utf-8-sig")

print("REVIEW FILE UPDATED SUCCESSFULLY")
print("Total records:", len(df))
print("Samples with priority suggestions:", 
      df["suggested_priority"].ne("").sum())
print("Grammar corrections suggested:",
      (df["suggested_text"] != df["text"]).sum())
print("Manually reviewed:", df["manually_reviewed"].sum())

print("\nSUGGESTION SUMMARY:")
print(df.loc[first_samples, [
    "category", "language", "suggested_priority",
    "text", "suggested_text"
]].to_string(index=False))

print("\nSaved:", path)
