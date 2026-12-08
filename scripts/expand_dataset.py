import pandas as pd
from pathlib import Path

source = Path("data/raw/feedback_dataset.csv")
backup = Path("data/processed/feedback_dataset_backup.csv")

df = pd.read_csv(source)

if len(df) != 640:
    raise ValueError(f"Expected 640 records, found {len(df)}")

services = {
    "Roads & Infrastructure": ["road maintenance", "سڑکوں کی مرمت", "sarkon ki marammat"],
    "Water Supply": ["water supply", "پانی کی فراہمی", "pani ki farahmi"],
    "Electricity": ["electricity supply", "بجلی کی فراہمی", "bijli ki farahmi"],
    "Sanitation": ["waste collection", "صفائی کا نظام", "safai ka nizam"],
    "Healthcare": ["healthcare services", "صحت کی سہولیات", "sehat ki sahuliyat"],
    "Education": ["school facilities", "تعلیمی سہولیات", "taleemi sahuliyat"],
    "Traffic": ["traffic management", "ٹریفک کا نظام", "traffic ka nizam"],
    "General Complaints": ["public services", "عوامی خدمات", "awami khidmaat"]
}

templates = {
    "English": {
        "Negative": "Residents of {place} report serious problems with {service}.",
        "Neutral": "Residents of {place} submitted a request regarding {service}.",
        "Positive": "Residents of {place} appreciate recent improvements in {service}."
    },
    "Urdu": {
        "Negative": "{place} کے شہری {service} کے حوالے سے مسائل کی شکایت کر رہے ہیں۔",
        "Neutral": "{place} کے شہریوں نے {service} کے بارے میں درخواست جمع کروائی ہے۔",
        "Positive": "{place} کے شہری {service} میں بہتری کو سراہتے ہیں۔"
    },
    "Roman Urdu": {
        "Negative": "{place} ke shehri {service} ke hawale se masail ki shikayat kar rahe hain.",
        "Neutral": "{place} ke shehriyon ne {service} ke bare mein darkhwast di hai.",
        "Positive": "{place} ke shehri {service} mein behtari ko sarahte hain."
    }
}

places = [
    "Lahore", "Faisalabad", "Multan", "Rawalpindi", "Sialkot",
    "Gujranwala", "Okara", "Sahiwal", "Bahawalpur", "Sheikhupura"
]

new_rows = []
counter = 641

for category, service_options in services.items():
    for i in range(70):
        if i < 24:
            sentiment = "Negative"
        elif i < 47:
            sentiment = "Neutral"
        else:
            sentiment = "Positive"

        if i < 24:
            language = "English"
        elif i < 47:
            language = "Urdu"
        else:
            language = "Roman Urdu"

        service = service_options[["English", "Urdu", "Roman Urdu"].index(language)]
        place = places[i % len(places)]

        new_rows.append({
            "id": f"FB{counter:04d}",
            "text": templates[language][sentiment].format(
                place=place, service=service
            ),
            "category": category,
            "sentiment": sentiment,
            "priority": "High" if sentiment == "Negative" else (
                "Medium" if sentiment == "Neutral" else "Low"
            ),
            "language": language,
            "source": "Synthetic",
            "manually_reviewed": False
        })
        counter += 1

new_df = pd.DataFrame(new_rows)

backup.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(backup, index=False, encoding="utf-8-sig")

combined = pd.concat([df, new_df], ignore_index=True)

if combined["id"].duplicated().any():
    raise ValueError("Duplicate IDs detected")

combined.to_csv(source, index=False, encoding="utf-8-sig")

print("Dataset expansion successful!")
print("Old records:", len(df))
print("New records:", len(new_df))
print("Final records:", len(combined))
print("\nCategory distribution:")
print(combined["category"].value_counts())
print("\nLanguage distribution:")
print(combined["language"].value_counts())
print("\nSentiment distribution:")
print(combined["sentiment"].value_counts())
print("\nBackup saved:", backup)
