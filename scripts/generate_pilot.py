import pandas as pd
from itertools import product

templates = {
"Roads & Infrastructure": {
"English": {
"Negative": ["The road is badly damaged and needs urgent repair.", "Large potholes are making travel difficult.", "Road conditions have worsened in our area.", "The broken road is causing problems for residents.", "We are disappointed with the poor road maintenance."],
"Neutral": ["The road in our area requires inspection.", "Residents have reported potholes on the main road.", "Road repair work is currently pending.", "The condition of the street needs assessment.", "The road maintenance issue has been reported."],
"Positive": ["The road has been repaired and travel is easier now.", "We appreciate the improved road conditions.", "The new road surface has made commuting better.", "Road maintenance has improved in our area.", "Thank you for repairing the damaged street."]
},
"Urdu": {
"Negative": ["ہماری سڑک بری طرح ٹوٹ پھوٹ کا شکار ہے۔", "سڑک کے گڑھوں کی وجہ سے سفر مشکل ہو گیا ہے۔", "علاقے میں سڑکوں کی حالت خراب ہو چکی ہے۔", "ٹوٹے ہوئے راستے سے رہائشی پریشان ہیں۔", "سڑکوں کی ناقص مرمت پر ہمیں شکایت ہے۔"],
"Neutral": ["ہماری سڑک کا معائنہ کرنے کی ضرورت ہے۔", "مرکزی سڑک پر گڑھوں کی اطلاع دی گئی ہے۔", "سڑک کی مرمت کا کام ابھی باقی ہے۔", "گلی کی حالت کا جائزہ لینا ضروری ہے۔", "سڑک کی دیکھ بھال کا مسئلہ رپورٹ کیا گیا ہے۔"],
"Positive": ["ہماری سڑک کی مرمت کر دی گئی ہے۔", "سڑک کی بہتر حالت پر ہم شکر گزار ہیں۔", "نئی سڑک سے سفر آسان ہو گیا ہے۔", "علاقے میں سڑکوں کی دیکھ بھال بہتر ہوئی ہے۔", "خراب گلی کی مرمت کرنے پر شکریہ۔"]
},
"Roman Urdu": {
"Negative": ["Hamari sarak bohat kharab hai aur foran marammat chahiye.", "Sarak ke garhon ki wajah se safar mushkil hai.", "Hamare ilaqay mein sarak ki halat kharab ho gayi hai.", "Tooti hui sarak se rehaishi pareshan hain.", "Sarak ki naaqis marammat par humein shikayat hai."],
"Neutral": ["Hamari sarak ka muaina karne ki zaroorat hai.", "Markazi sarak par garhon ki report di gayi hai.", "Sarak ki marammat ka kaam abhi baqi hai.", "Gali ki halat ka jaiza lena zaroori hai.", "Sarak ki dekh bhaal ka masla report hua hai."],
"Positive": ["Hamari sarak ki marammat kar di gayi hai.", "Behtar sarak ki wajah se safar asaan ho gaya hai.", "Nayi sarak se aamad o raft mein behtari aayi hai.", "Ilaqay mein sarak ki dekh bhaal behtar hui hai.", "Tooti gali theek karne par shukriya."]
}
}
}

# First category pilot: verify multilingual sentiment templates before expanding all categories.
rows = []
for language, sentiment in product(["English", "Urdu", "Roman Urdu"], ["Negative", "Neutral", "Positive"]):
    for i, text in enumerate(templates["Roads & Infrastructure"][language][sentiment], 1):
        rows.append({
            "id": f"PILOT_{language[:2]}_{sentiment[:2]}_{i:02d}",
            "text": text,
            "category": "Roads & Infrastructure",
            "sentiment": sentiment,
            "priority": "High" if sentiment == "Negative" else "Medium" if sentiment == "Neutral" else "Low",
            "language": language,
            "source": "Synthetic",
            "manually_reviewed": False
        })

df = pd.DataFrame(rows)
df.to_csv("data/processed/roads_multilingual_pilot.csv", index=False, encoding="utf-8-sig")

print("PILOT DATASET CREATED")
print("Rows:", len(df))
print("\nLanguage and sentiment balance:")
print(pd.crosstab(df["language"], df["sentiment"]))
print("\nSaved: data/processed/roads_multilingual_pilot.csv")
print("\nSamples:")
print(df[["language", "sentiment", "text"]].to_string(index=False))
