import pandas as pd

categories = [
    "Roads & Infrastructure",
    "Water Supply",
    "Electricity",
    "Sanitation",
    "Healthcare",
    "Education",
    "Traffic",
    "General Complaints"
]

languages = ["English", "Urdu", "Roman Urdu"]
sentiments = ["Negative", "Neutral", "Positive"]

rows = []

for category in categories:
    for language in languages:
        for sentiment in sentiments:
            rows.append({
                "category": category,
                "language": language,
                "sentiment": sentiment
            })

df = pd.DataFrame(rows)

print("DATASET DESIGN")
print("Categories:", len(categories))
print("Languages:", len(languages))
print("Sentiments:", len(sentiments))
print("Combinations:", len(df))
print("\nNext: Generate meaningful text samples for each combination.")
