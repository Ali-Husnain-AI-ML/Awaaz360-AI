import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
from openpyxl import load_workbook
from pathlib import Path

source = Path("data/processed/manual_review_queue.csv")
output = Path("data/processed/Awaaz360_Manual_Review.xlsx")

df = pd.read_csv(source)

# Ensure review columns exist
review_cols = [
    "reviewed_text", "reviewed_category", "reviewed_sentiment",
    "reviewed_priority", "reviewer_notes"
]

for col in review_cols:
    if col not in df.columns:
        df[col] = ""

df["manually_reviewed"] = df["manually_reviewed"].fillna(False).astype(bool)

# Preserve existing reviewed entries and prepare pending entries
columns = [
    "id", "text", "category", "sentiment", "priority", "language",
    "source", "manually_reviewed", "reviewed_text",
    "reviewed_category", "reviewed_sentiment",
    "reviewed_priority", "reviewer_notes"
]

wb = Workbook()
ws = wb.active
ws.title = "Review"

ws.append(columns)

for row in df[columns].itertuples(index=False, name=None):
    ws.append(list(row))

# Header formatting
for cell in ws[1]:
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.font = Font(color="FFFFFF", bold=True)
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Column widths
widths = {
    "A": 14, "B": 75, "C": 25, "D": 16, "E": 16,
    "F": 16, "G": 16, "H": 19, "I": 75, "J": 25,
    "K": 20, "L": 20, "M": 45
}
for col, width in widths.items():
    ws.column_dimensions[col].width = width

ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions
ws.row_dimensions[1].height = 30

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(vertical="top", wrap_text=True)

# Dropdowns for corrected labels
category_options = [
    "Roads & Infrastructure", "Water Supply", "Electricity",
    "Sanitation", "Healthcare", "Education", "Traffic",
    "General Complaints"
]

for col, formula in {
    "J": '"' + ",".join(category_options) + '"',
    "K": '"Positive,Negative,Neutral"',
    "L": '"Low,Medium,High,Urgent"',
    "H": '"TRUE,FALSE"'
}.items():
    dv = DataValidation(type="list", formula1=formula, allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"{col}2:{col}{ws.max_row}")

# Highlight completed and pending status
ws.conditional_formatting.add(
    f"H2:H{ws.max_row}",
    CellIsRule(operator="equal", formula=['"TRUE"'],
               fill=PatternFill("solid", fgColor="C6EFCE"))
)

# Instructions sheet
info = wb.create_sheet("Instructions")
instructions = [
    ["AWAAZ360 AI — MANUAL ANNOTATION"],
    ["Purpose", "Review all 400 citizen feedback samples."],
    ["Original columns", "Reference only. Do not overwrite original labels."],
    ["Reviewed Text", "Enter corrected text if necessary; otherwise copy original text."],
    ["Reviewed Category", "Select the correct complaint category."],
    ["Reviewed Sentiment", "Select Positive, Negative or Neutral."],
    ["Reviewed Priority", "Select Low, Medium, High or Urgent."],
    ["Reviewer Notes", "Explain corrections or important observations."],
    ["Manually Reviewed", "Set TRUE only after personally checking the complete row."],
    ["Important", "Synthetic data must remain identified as Synthetic."],
    ["Important", "AI suggestions do not count as manual human review."],
    ["Workflow", "Filter Manually Reviewed = FALSE to find pending samples."],
    ["Saving", "Save this workbook after every review session."]
]

for row in instructions:
    info.append(row)

info.column_dimensions["A"].width = 28
info.column_dimensions["B"].width = 100
info.freeze_panes = "A2"

for cell in info[1]:
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.font = Font(color="FFFFFF", bold=True, size=14)

for row in info.iter_rows():
    for cell in row:
        cell.alignment = Alignment(vertical="top", wrap_text=True)

# Summary sheet
summary = wb.create_sheet("Progress", 0)
summary.append(["AWAAZ360 REVIEW PROGRESS", "Count"])
summary.append(["Total Samples", "=COUNTA(Review!A2:A401)"])
summary.append(["Reviewed Samples", '=COUNTIF(Review!H2:H401,TRUE)'])
summary.append(["Pending Samples", "=B2-B3"])
summary.append(["Completion %", "=IFERROR(B3/B2,0)"])
summary["B5"].number_format = "0.0%"

for cell in summary[1]:
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.font = Font(color="FFFFFF", bold=True)

summary.column_dimensions["A"].width = 28
summary.column_dimensions["B"].width = 20

wb.save(output)

print("Workbook created successfully!")
print("File:", output.resolve())
print("Total samples:", len(df))
print("Already reviewed:", int(df["manually_reviewed"].sum()))
print("Pending:", int((~df["manually_reviewed"]).sum()))
