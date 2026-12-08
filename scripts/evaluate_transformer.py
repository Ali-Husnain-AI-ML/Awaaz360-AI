import pandas as pd
from transformers import pipeline

print("Loading Awaaz360 multilingual transformer...")

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
)

samples = [
    ("English", "The road is badly damaged and needs urgent repair."),
    ("English", "The water supply has improved in our area."),
    ("English", "The electricity service is acceptable."),
    ("Urdu", "ہمارے علاقے میں پانی کی فراہمی کا مسئلہ ہے۔"),
    ("Urdu", "ہم اپنے علاقے میں بہتر صفائی سے مطمئن ہیں۔"),
    ("Urdu", "سڑکوں کی حالت بہت خراب ہے۔"),
    ("Roman Urdu", "Hamare ilaqay mein bijli ka masla hal ho gaya hai."),
    ("Roman Urdu", "Hamari gali ki sarak bohat kharab hai."),
    ("Roman Urdu", "Pani ki supply theek hai.")
]

results = []

for language, text in samples:
    prediction = classifier(text, truncation=True)[0]
    results.append({
        "language": language,
        "text": text,
        "transformer_label": prediction["label"],
        "confidence": round(prediction["score"], 4)
    })
    print(f"\n{language}: {text}")
    print(f"Prediction: {prediction['label']} | Confidence: {prediction['score']:.4f}")

df = pd.DataFrame(results)
output = "outputs/transformer_test_results.csv"
df.to_csv(output, index=False, encoding="utf-8-sig")

print(f"\nReport saved: {output}")
