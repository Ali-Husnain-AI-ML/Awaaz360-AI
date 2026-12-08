import pandas as pd

path = "data/processed/multilingual_template_dataset.csv"
df = pd.read_csv(path)

extra = {
"English": {
"Negative": [
"The poor {topic} is affecting daily life.",
"Residents are struggling because of inadequate {topic}."
],
"Neutral": [
"Residents are requesting information about {topic}.",
"The department has received a request regarding {topic}."
],
"Positive": [
"The improved {topic} has benefited local residents.",
"Residents welcome the recent progress in {topic}."
]
},
"Urdu": {
"Negative": [
"ناقص {topic} روزمرہ زندگی کو متاثر کر رہی ہے۔",
"رہائشی خراب {topic} کی وجہ سے مشکلات کا سامنا کر رہے ہیں۔"
],
"Neutral": [
"رہائشی {topic} کے بارے میں معلومات چاہتے ہیں۔",
"محکمے کو {topic} کے حوالے سے درخواست موصول ہوئی ہے۔"
],
"Positive": [
"بہتر {topic} سے مقامی رہائشیوں کو فائدہ ہوا ہے۔",
"رہائشی {topic} میں حالیہ پیش رفت کا خیر مقدم کرتے ہیں۔"
]
},
"Roman Urdu": {
"Negative": [
"Naqis {topic} rozmarra zindagi ko mutasir kar rahi hai.",
"Rehaishi kharab {topic} ki wajah se mushkilat ka samna kar rahe hain."
],
"Neutral": [
"Rehaishi {topic} ke baray mein maloomat chahtay hain.",
"Mehkame ko {topic} ke hawalay se darkhwast mili hai."
],
"Positive": [
"Behtar {topic} se maqami rehaishiyon ko faida hua hai.",
"Rehaishi {topic} mein haal hi ki taraqqi ka khair maqdam karte hain."
]
}
}

topic_map = {
"Water Supply": {"English":"water supply","Urdu":"پانی کی فراہمی","Roman Urdu":"pani ki farahmi"},
"Electricity": {"English":"electricity service","Urdu":"بجلی کی فراہمی","Roman Urdu":"bijli ki farahmi"},
"Sanitation": {"English":"sanitation services","Urdu":"صفائی کی خدمات","Roman Urdu":"safai ki khidmaat"},
"Healthcare": {"English":"healthcare services","Urdu":"صحت کی خدمات","Roman Urdu":"sehat ki khidmaat"},
"Education": {"English":"education facilities","Urdu":"تعلیمی سہولیات","Roman Urdu":"taleemi sahuliyat"},
"Traffic": {"English":"traffic management","Urdu":"ٹریفک کا انتظام","Roman Urdu":"traffic ka intizam"},
"General Complaints": {"English":"public services","Urdu":"عوامی خدمات","Roman Urdu":"awami khidmaat"}
}

rows = []
for category, topics in topic_map.items():
    for language in ["English", "Urdu", "Roman Urdu"]:
        for sentiment in ["Negative", "Neutral", "Positive"]:
            for template in extra[language][sentiment]:
                rows.append({
                    "text": template.format(topic=topics[language]),
                    "category": category,
                    "sentiment": sentiment,
                    "priority": "Medium",
                    "language": language,
                    "source": "Synthetic",
                    "manually_reviewed": False
                })

new = pd.DataFrame(rows)
combined = pd.concat([df, new], ignore_index=True)
combined = combined.drop_duplicates(subset=["text"], keep="first")
combined["id"] = [f"AWZ_{i:04d}" for i in range(1, len(combined)+1)]

out = "data/processed/multilingual_balanced_360.csv"
combined.to_csv(out, index=False, encoding="utf-8-sig")

print("BALANCED DATASET REPORT")
print("Total:", len(combined))
print("\nCategory counts:\n", combined["category"].value_counts().to_string())
print("\nLanguage counts:\n", combined["language"].value_counts().to_string())
print("\nSentiment counts:\n", combined["sentiment"].value_counts().to_string())
print("\nDuplicates:", combined["text"].duplicated().sum())
print("Saved:", out)
