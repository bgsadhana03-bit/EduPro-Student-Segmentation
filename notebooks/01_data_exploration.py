
import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "EduPro Online Platform.xlsx"
if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")
sheets = pd.read_excel(DATA_FILE, sheet_name=None)
print("EDUPRO DATASET OVERVIEW")
print("-" * 30)
for sheet_name, df in sheets.items():
    print(f"\nSheet name: {sheet_name}")
    print(f"Number of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")
    print("Column names:", list(df.columns))
