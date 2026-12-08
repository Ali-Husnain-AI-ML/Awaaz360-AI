from transformers import pipeline

print("Loading multilingual sentiment transformer...")

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
)

samples = [
    "The road is badly damaged and needs urgent repair.",
    "ہم اپنے علاقے میں پانی کی بہتر فراہمی چاہتے ہیں۔",
    "Hamare ilaqay mein bijli ka masla hal ho gaya hai."
]

for text in samples:
    result = classifier(text, truncation=True)
    print("\nText:", text)
    print("Transformer output:", result)
