import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

source = "data/processed/multilingual_balanced_360.csv"
csv_out = "data/processed/Awaaz360_Review_200.csv"
xlsx_out = "data/processed/Awaaz360_Review_200.xlsx"

df = pd.read_csv(source)

# Select 25 samples from each category
review = (
    df.groupby("category", group_keys=False)
      .sample(n=25, random_state=42)
      .reset_index(drop=True)
)

review["reviewed_text"] = ""
review["reviewed_category"] = ""
review["reviewed_sentiment"] = ""
review["reviewed_priority"] = ""
review["reviewer_notes"] = ""
review["manually_reviewed"] = False

review.to_csv(csv_out, index=False, encoding="utf-8-sig")

wb = Workbook()
ws = wb.active
ws.title = "Review"

headers = list(review.columns)
ws.append(headers)

for row in review.itertuples(index=False, name=None):
    ws.append(list(row))

# Header styling
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.alignment = Alignment(wrap_text=True)

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

widths = {
    "A": 16, "B": 65, "C": 27, "D": 16,
    "E": 16, "F": 16, "G": 16, "H": 18,
    "I": 65, "J": 27, "K": 18, "L": 18,
    "M": 35, "N": 18
}
for col, width in widths.items():
    ws.column_dimensions[col].width = width

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(vertical="top", wrap_text=True)

category_options = '"' + ",".join(df["category"].unique()) + '"'

validations = [
    (DataValidation(type="list", formula1=category_options), "J2:J201"),
    (DataValidation(type="list", formula1='"Negative,Neutral,Positive"'), "K2:K201"),
    (DataValidation(type="list", formula1='"Low,Medium,High,Urgent"'), "L2:L201"),
    (DataValidation(type="list", formula1='"TRUE,FALSE"'), "N2:N201")
]

for validation, cell_range in validations:
    ws.add_data_validation(validation)
    validation.add(cell_range)

info = wb.create_sheet("Instructions")
instructions = [
    ["AWAAZ360 — MANUAL REVIEW"],
    ["1. Read each complaint carefully."],
    ["2. Correct the text in reviewed_text if needed."],
    ["3. Verify category and sentiment."],
    ["4. Assign priority based on actual urgency and impact."],
    ["5. Add notes if a label needs correction."],
    ["6. Set manually_reviewed to TRUE only after your own review."],
    ["All 200 records are synthetic examples, not real citizen complaints."]
]
for item in instructions:
    info.append(item)
info.column_dimensions["A"].width = 110

wb.save(xlsx_out)

print("REVIEW WORKBOOK CREATED")
print("Samples:", len(review))
print("\nCategory distribution:")
print(review["category"].value_counts().to_string())
print("\nExcel:", xlsx_out)
print("CSV:", csv_out)
