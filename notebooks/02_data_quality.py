
import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "EduPro Online Platform.xlsx"
sheets = pd.read_excel(DATA_FILE, sheet_name=None)
print("EDUPRO DATA QUALITY REPORT")
print("=" * 40)
for name, df in sheets.items():
    print(f"\n--- {name} ---")
    print("Rows and columns:", df.shape)
    print("Missing values per column:")
    print(df.isnull().sum())
    print("Duplicate rows:", df.duplicated().sum())
id_columns = {
    "Users": "UserID",
    "Courses": "CourseID",
    "Teachers": "TeacherID",
    "Transactions": "TransactionID",
}
print("\n--- ID CHECKS ---")
for name, id_col in id_columns.items():
    df = sheets[name]
    print(f"\n{name} - {id_col}")
    print("Missing IDs:", df[id_col].isnull().sum())
    print("Duplicate IDs:", df[id_col].duplicated().sum())
users = sheets["Users"]
courses = sheets["Courses"]
teachers = sheets["Teachers"]
transactions = sheets["Transactions"]
print("\n--- RELATIONSHIP CHECKS ---")
print(
    "Transactions with unknown users:",
    (~transactions["UserID"].isin(users["UserID"])).sum()
)
print(
    "Transactions with unknown courses:",
    (~transactions["CourseID"].isin(courses["CourseID"])).sum()
)
print(
    "Transactions with unknown teachers:",
    (~transactions["TeacherID"].isin(teachers["TeacherID"])).sum()
)
for name, df in sheets.items():
    print(f"\n--- {name}: DATA TYPES ---")
    print(df.dtypes)
print("\n--- NUMERICAL SUMMARY: USERS ---")
print(users[["Age"]].describe())
print("\n--- NUMERICAL SUMMARY: COURSES ---")
print(courses[["CoursePrice", "CourseDuration", "CourseRating"]].describe())
print("\n--- NUMERICAL SUMMARY: TRANSACTIONS ---")
print(transactions[["Amount"]].describe())
transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"], errors="coerce"
)
print("\nInvalid transaction dates:",
      transactions["TransactionDate"].isnull().sum())
print("\nDATA QUALITY CHECK COMPLETE")
