import pandas as pd

path = "data/processed/multilingual_balanced_360.csv"
df = pd.read_csv(path)

corrections = {
    "The education facilities in our area needs an inspection.":
    "The education facilities in our area need an inspection.",

    "The education facilities has improved in our area.":
    "Education facilities have improved in our area.",

    "The poor education facilities is affecting daily life.":
    "Poor education facilities are affecting daily life.",

    "The improved education facilities has benefited local residents.":
    "Improved education facilities have benefited local residents.",

    "The public services in our area needs an inspection.":
    "Public services in our area need an inspection.",

    "The poor public services is affecting daily life.":
    "Poor public services are affecting daily life.",

    "The improved public services has benefited local residents.":
    "Improved public services have benefited local residents.",

    "The poor healthcare services is affecting daily life.":
    "Poor healthcare services are affecting daily life.",

    "The poor sanitation services is affecting daily life.":
    "Poor sanitation services are affecting daily life.",

    "ہمارے علاقے میں صفائی کا نظام کی صورتحال بہت خراب ہے۔":
    "ہمارے علاقے میں صفائی کے نظام کی صورتحال بہت خراب ہے۔",

    "ہم صفائی کا نظام کی موجودہ حالت سے مطمئن نہیں ہیں۔":
    "ہم صفائی کے نظام کی موجودہ حالت سے مطمئن نہیں ہیں۔",

    "ہمارے علاقے میں صفائی کا نظام کا معائنہ ضروری ہے۔":
    "ہمارے علاقے میں صفائی کے نظام کا معائنہ ضروری ہے۔",

    "ہمارے علاقے میں صفائی کا نظام میں حالیہ بہتری آئی ہے۔":
    "ہمارے علاقے میں صفائی کے نظام میں حالیہ بہتری آئی ہے۔",

    "ہمارے علاقے میں ٹریفک کا نظام کی صورتحال بہت خراب ہے۔":
    "ہمارے علاقے میں ٹریفک کے نظام کی صورتحال بہت خراب ہے۔",

    "ہم ٹریفک کا نظام میں حالیہ بہتری سے مطمئن ہیں۔":
    "ہم ٹریفک کے نظام میں حالیہ بہتری سے مطمئن ہیں۔"
}

df["reviewed_text"] = df["text"].replace(corrections)
df["text_correction_applied"] = df["text"] != df["reviewed_text"]

out = "data/processed/multilingual_grammar_corrected.csv"
df.to_csv(out, index=False, encoding="utf-8-sig")

print("GRAMMAR CORRECTION REPORT")
print("Total records:", len(df))
print("Corrections applied:", int(df["text_correction_applied"].sum()))
print("Original dataset preserved:", path)
print("New file:", out)

print("\nCORRECTED EXAMPLES:")
print(df.loc[df["text_correction_applied"],
             ["text", "reviewed_text"]].to_string(index=False))
