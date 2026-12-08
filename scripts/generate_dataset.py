import csv
from pathlib import Path

output_file = Path("data/raw/feedback_dataset.csv")

places = [
    "Lahore", "Faisalabad", "Multan", "Rawalpindi", "Gujranwala",
    "Sialkot", "Bahawalpur", "Sahiwal", "Okara", "Sheikhupura"
]

openings = [
    "Residents of {place} report that {issue}.",
    "Citizens in {place} have complained that {issue}.",
    "A public complaint from {place} states that {issue}.",
    "People living in {place} are facing a problem because {issue}.",
    "Local residents in {place} say that {issue}.",
    "According to citizens in {place}, {issue}.",
    "A citizen from {place} reported that {issue}.",
    "The community in {place} is concerned because {issue}."
]

categories = {
    "Roads & Infrastructure": [
        ("the main road is damaged and full of potholes", "High"),
        ("street construction has been left incomplete for months", "Medium"),
        ("broken roads are making daily travel difficult", "High"),
        ("a damaged bridge is creating safety concerns", "Urgent"),
        ("street lights are not working at night", "Medium"),
        ("footpaths are broken and difficult to use", "Low"),
        ("rainwater has damaged several roads", "High"),
        ("road repairs have been delayed despite repeated complaints", "Medium")
    ],
    "Water Supply": [
        ("residents have not received clean water for several days", "High"),
        ("tap water has an unpleasant smell and unusual color", "Urgent"),
        ("water pressure is extremely low in residential streets", "Medium"),
        ("a water pipeline has been leaking for many days", "High"),
        ("the area faces frequent water supply interruptions", "High"),
        ("water tankers are not arriving on the announced schedule", "Medium"),
        ("sewage water appears to be mixing with drinking water", "Urgent"),
        ("several homes have no access to a regular water supply", "High")
    ],
    "Electricity": [
        ("power outages are occurring repeatedly throughout the day", "High"),
        ("electricity supply has remained unavailable for several hours", "High"),
        ("low voltage is damaging household electrical appliances", "Medium"),
        ("a damaged electricity pole is creating a safety risk", "Urgent"),
        ("electricity bills contain unexpected and incorrect charges", "Medium"),
        ("transformer faults are causing repeated power failures", "High"),
        ("exposed electrical wires are dangerous for pedestrians", "Urgent"),
        ("the announced load shedding schedule is not being followed", "Medium")
    ],
    "Sanitation": [
        ("garbage has not been collected from the streets for days", "Medium"),
        ("sewage is overflowing outside residential houses", "Urgent"),
        ("open drains are producing a strong unpleasant smell", "High"),
        ("waste is scattered around the local market", "Medium"),
        ("blocked drainage is causing water to accumulate on roads", "High"),
        ("public dustbins are overflowing and attracting insects", "Medium"),
        ("street cleaning services are not visiting the area", "Low"),
        ("an uncovered sewer is creating a danger for pedestrians", "Urgent")
    ],
    "Healthcare": [
        ("the local government hospital lacks essential medicines", "High"),
        ("patients have to wait several hours for medical attention", "High"),
        ("the emergency department does not have enough staff", "Urgent"),
        ("medical equipment is unavailable or out of order", "High"),
        ("the hospital is not maintaining clean patient facilities", "Medium"),
        ("there are not enough doctors available for patients", "High"),
        ("ambulance services are taking too long to respond", "Urgent"),
        ("patients are facing difficulties obtaining basic treatment", "Medium")
    ],
    "Education": [
        ("the government school has insufficient classroom furniture", "Medium"),
        ("students are attending classes without enough teachers", "High"),
        ("the school building needs urgent maintenance", "High"),
        ("clean drinking water is unavailable at the school", "Medium"),
        ("students do not have access to functioning computer facilities", "Low"),
        ("classrooms are overcrowded and lack proper ventilation", "Medium"),
        ("the school toilets are damaged and unhygienic", "High"),
        ("students are not receiving their textbooks on time", "Medium")
    ],
    "Traffic": [
        ("traffic signals are not working at a busy intersection", "High"),
        ("illegal parking is blocking the main road", "Medium"),
        ("traffic congestion is causing long delays every day", "Medium"),
        ("road signs are missing near a school crossing", "High"),
        ("vehicles are driving in the wrong direction on a one-way road", "High"),
        ("pedestrian crossings are not clearly marked", "Medium"),
        ("traffic police are not managing congestion during peak hours", "Low"),
        ("a damaged traffic signal is creating accident risks", "Urgent")
    ],
    "General Complaints": [
        ("repeated complaints to the local office have received no response", "Medium"),
        ("the public service office is not resolving citizen requests", "Medium"),
        ("staff members are behaving unprofessionally with visitors", "Low"),
        ("citizens are facing unnecessary delays in official paperwork", "Medium"),
        ("the complaint helpline is not answering phone calls", "Medium"),
        ("public facilities are not being maintained properly", "Low"),
        ("an application has remained pending without an explanation", "Medium"),
        ("residents cannot get clear information about government services", "Low")
    ]
}

rows = []
counter = 1

for category, issues in categories.items():
    for issue, priority in issues:
        for index, place in enumerate(places):
            opening = openings[index % len(openings)]
            rows.append({
                "id": f"FB{counter:04d}",
                "text": opening.format(place=place, issue=issue),
                "category": category,
                "sentiment": "Negative",
                "priority": priority,
                "language": "English",
                "source": "Synthetic",
                "manually_reviewed": "False"
            })
            counter += 1

output_file.parent.mkdir(parents=True, exist_ok=True)

fieldnames = [
    "id", "text", "category", "sentiment", "priority",
    "language", "source", "manually_reviewed"
]

with output_file.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("\nAwaaz360 dataset generated successfully!")
print(f"Total samples: {len(rows)}")
print(f"Categories: {len(categories)}")
print(f"Saved to: {output_file}")

for category in categories:
    count = sum(1 for row in rows if row["category"] == category)
    print(f"{category}: {count}")
