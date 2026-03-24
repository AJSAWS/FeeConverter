import pandas as pd
import re
from openpyxl import Workbook
from openpyxl.styles import Font

# ── Load source files ─────────────────────────────────────────────────────────
TargetA = pd.read_csv('Data/AJS Global (2).csv')
TargetB = pd.read_excel('Data/MARCH.xlsx', header=None)

# ── Extract C numbers + Updated dates from Column T & O ───────────────────────
pattern = r'C\d{5}'
org_col = TargetA['Custom field (Organizations)']
updated_col = TargetA['Updated']

rows = []  # list of (account_number, date)
for org, updated in zip(org_col, updated_col):
    if isinstance(org, str):
        match = re.search(pattern, org)
        if match:
            # Parse date string e.g. "11/Mar/26 12:42 PM" → datetime
            try:
                date_val = pd.to_datetime(updated, format='%d/%b/%y %I:%M %p')
            except Exception:
                date_val = updated  # keep raw if parsing fails
            rows.append((match.group(), date_val))

print(f"Extracted {len(rows)} account number / date pairs:")
for acct, dt in rows:
    print(f"  {acct}  →  {dt}")

# ── Read column headers from MARCH.xlsx (row index 1 = Excel row 2) ───────────
headers = TargetB.iloc[1].tolist()   # ['Account Number', 'Date', 'Feebook', 'Code', 'Narration', 'Units']

# ── Build new workbook following MARCH.xlsx structure ─────────────────────────
#   Excel row 1  → blank  (matches MARCH.xlsx)
#   Excel row 2  → column headers
#   Excel row 3+ → one row per extracted account number (Column A populated)

wb = Workbook()
ws = wb.active
ws.title = "Fee Converter"

# Row 1: blank
ws.append([None] * len(headers))

# Row 2: headers (bold to match typical template style)
ws.append(headers)
for cell in ws[2]:
    cell.font = Font(bold=True)

# Row 3+: account number in Column A, date in Column B, FEEBOOK in Column C, remaining columns blank
for acct, dt in rows:
    row = [acct, dt, 307] + [None] * (len(headers) - 3)
    ws.append(row)

# ── Save to FeeConverter directory ────────────────────────────────────────────
output_path = 'FeeConverter_Output.xlsx'
wb.save(output_path)
print(f"\nOutput saved to: {output_path}")


