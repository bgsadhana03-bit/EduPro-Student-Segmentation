import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "EduPro Online Platform.xlsx"
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
users = pd.read_excel(DATA_FILE, sheet_name="Users")
transactions = pd.read_excel(DATA_FILE, sheet_name="Transactions")
courses = pd.read_excel(DATA_FILE, sheet_name="Courses")
users = users[["UserID", "Age", "Gender"]]
merged_data = transactions.merge(
    users,
    on="UserID",
    how="left",
    validate="many_to_one"
)
merged_data = merged_data.merge(
    courses,
    on="CourseID",
    how="left",
    validate="many_to_one"
)
output_file = REPORTS_DIR / "merged_transactions.csv"
merged_data.to_csv(output_file, index=False)
print("STEP 5: DATA MERGING")
print("=" * 35)
print("Original transaction rows:", len(transactions))
print("Merged dataset rows:", len(merged_data))
print("Total columns:", len(merged_data.columns))
print("\nFirst five rows:")
print(merged_data.head().to_string(index=False))
print("\nMissing values after merging:")
print(merged_data.isnull().sum().to_string())
print("\nSaved file:", output_file)
print("STEP 5 COMPLETE")
