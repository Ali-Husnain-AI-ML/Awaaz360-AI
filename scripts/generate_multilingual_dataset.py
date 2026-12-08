import pandas as pd

# Category-specific complaint topics in all three languages
topics = {
"Water Supply": {
"English": "water supply",
"Urdu": "پانی کی فراہمی",
"Roman Urdu": "pani ki farahmi"
},
"Electricity": {
"English": "electricity service",
"Urdu": "بجلی کی فراہمی",
"Roman Urdu": "bijli ki farahmi"
},
"Sanitation": {
"English": "sanitation service",
"Urdu": "صفائی کا نظام",
"Roman Urdu": "safai ka nizam"
},
"Healthcare": {
"English": "healthcare facilities",
"Urdu": "صحت کی سہولیات",
"Roman Urdu": "sehat ki sahuliyat"
},
"Education": {
"English": "education facilities",
"Urdu": "تعلیمی سہولیات",
"Roman Urdu": "taleemi sahuliyat"
},
"Traffic": {
"English": "traffic management",
"Urdu": "ٹریفک کا نظام",
"Roman Urdu": "traffic ka nizam"
},
"General Complaints": {
"English": "public services",
"Urdu": "عوامی خدمات",
"Roman Urdu": "awami khidmaat"
}
}

patterns = {
"English": {
"Negative": [
"The {topic} in our area is very poor.",
"Residents are facing serious problems with {topic}.",
"We are unhappy with the current condition of {topic}."
],
"Neutral": [
"The {topic} in our area needs an inspection.",
"Residents have submitted a report about {topic}.",
"The current condition of {topic} requires assessment."
],
"Positive": [
"The {topic} has improved in our area.",
"Residents appreciate the better {topic}.",
"We are satisfied with the recent improvement in {topic}."
]
},
"Urdu": {
"Negative": [
"ہمارے علاقے میں {topic} کی صورتحال بہت خراب ہے۔",
"رہائشیوں کو {topic} کے حوالے سے مشکلات کا سامنا ہے۔",
"ہم {topic} کی موجودہ حالت سے مطمئن نہیں ہیں۔"
],
"Neutral": [
"ہمارے علاقے میں {topic} کا معائنہ ضروری ہے۔",
"رہائشیوں نے {topic} کے بارے میں رپورٹ جمع کروائی ہے۔",
"{topic} کی موجودہ صورتحال کا جائزہ لینا چاہیے۔"
],
"Positive": [
"ہمارے علاقے میں {topic} میں بہتری آئی ہے۔",
"رہائشی بہتر {topic} کو سراہتے ہیں۔",
"ہم {topic} میں حالیہ بہتری سے مطمئن ہیں۔"
]
},
"Roman Urdu": {
"Negative": [
"Hamare ilaqay mein {topic} ki surat e haal bohat kharab hai.",
"Rehaishiyon ko {topic} ke hawalay se mushkilat hain.",
"Hum {topic} ki mojooda halat se mutmain nahi hain."
],
"Neutral": [
"Hamare ilaqay mein {topic} ka muaina zaroori hai.",
"Rehaishiyon ne {topic} ke baray mein report jama karwai hai.",
"{topic} ki mojooda surat e haal ka jaiza lena chahiye."
],
"Positive": [
"Hamare ilaqay mein {topic} mein behtari aayi hai.",
"Rehaishi behtar {topic} ko sarahte hain.",
"Hum {topic} mein haal hi ki behtari se mutmain hain."
]
}
}

rows = []

for category, language, sentiment in __import__("itertools").product(
    topics.keys(),
    ["English", "Urdu", "Roman Urdu"],
    ["Negative", "Neutral", "Positive"]
):
    for i, pattern in enumerate(patterns[language][sentiment], 1):
        rows.append({
            "id": f"AWZ_{len(rows)+1:04d}",
            "text": pattern.format(topic=topics[category][language]),
            "category": category,
            "sentiment": sentiment,
            "priority": "Medium",
            "language": language,
            "source": "Synthetic",
            "manually_reviewed": False
        })

new_data = pd.DataFrame(rows)

pilot = pd.read_csv("data/processed/roads_multilingual_pilot.csv")

# Keep pilot separate and preserve its original file.
# Priority is set to Medium here as a provisional, independent label.
pilot["priority"] = "Medium"

combined = pd.concat([pilot, new_data], ignore_index=True)

combined = combined.drop_duplicates(subset=["text"], keep="first")
combined["id"] = [f"AWZ_{i:04d}" for i in range(1, len(combined)+1)]

output = "data/processed/multilingual_template_dataset.csv"
combined.to_csv(output, index=False, encoding="utf-8-sig")

print("MULTILINGUAL DATASET REPORT")
print("---------------------------")
print("Total samples:", len(combined))
print("\nCategories:\n", combined["category"].value_counts().to_string())
print("\nLanguages:\n", combined["language"].value_counts().to_string())
print("\nSentiments:\n", combined["sentiment"].value_counts().to_string())
print("\nDuplicates:", combined["text"].duplicated().sum())
print("\nSaved:", output)
print("\nAll samples remain marked Synthetic and not manually reviewed.")
