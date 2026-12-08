import pandas as pd

path = "data/processed/Awaaz360_Priority_Review.csv"
df = pd.read_csv(path)

# Preserve original text as default suggestion for every record
df["suggested_text"] = df["text"].astype(str)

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

df["suggested_text"] = df["text"].replace(corrections)

df["manually_reviewed"] = False
df["priority_reviewed"] = False

df.to_csv(path, index=False, encoding="utf-8-sig")

# Independent verification
check = pd.read_csv(path)
changed = check["suggested_text"].astype(str).ne(check["text"].astype(str))

print("FINAL TEXT AUDIT")
print("Total records:", len(check))
print("Priority suggestions:", check["suggested_priority"].notna().sum() if "suggested_priority" in check else 0)
print("Actual text corrections:", int(changed.sum()))
print("Blank suggested texts:", int(check["suggested_text"].isna().sum()))
print("Manually reviewed TRUE:",
      check["manually_reviewed"].astype(str).str.lower().eq("true").sum())
