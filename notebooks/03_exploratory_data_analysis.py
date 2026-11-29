import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "EduPro Online Platform.xlsx"
VISUALS_DIR = PROJECT_DIR / "visuals"
VISUALS_DIR.mkdir(parents=True, exist_ok=True)
sheets = pd.read_excel(DATA_FILE, sheet_name=None)
users = sheets["Users"]
courses = sheets["Courses"]
transactions = sheets["Transactions"].copy()
transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"], errors="coerce"
)
sns.set_theme(style="whitegrid")
def save_chart(filename):
    """Save the current chart and close it."""
    plt.tight_layout()
    plt.savefig(VISUALS_DIR / filename, dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()
plt.figure(figsize=(8, 5))
sns.histplot(data=users, x="Age", bins=10, kde=True)
plt.title("Distribution of Learner Ages")
plt.xlabel("Age")
plt.ylabel("Number of Learners")
save_chart("01_learner_age.png")
plt.figure(figsize=(10, 5))
sns.countplot(
    data=courses,
    y="CourseCategory",
    order=courses["CourseCategory"].value_counts().index
)
plt.title("Number of Courses by Category")
plt.xlabel("Number of Courses")
plt.ylabel("Course Category")
save_chart("02_courses_by_category.png")
plt.figure(figsize=(8, 5))
sns.countplot(
    data=courses,
    x="CourseLevel",
    order=courses["CourseLevel"].value_counts().index
)
plt.title("Number of Courses by Level")
plt.xlabel("Course Level")
plt.ylabel("Number of Courses")
plt.xticks(rotation=20)
save_chart("03_courses_by_level.png")
course_counts = transactions["CourseID"].value_counts().head(10)
course_names = courses[["CourseID", "CourseName"]].drop_duplicates()
top_courses = (
    course_counts.rename_axis("CourseID")
    .reset_index(name="Enrollments")
    .merge(course_names, on="CourseID", how="left")
)
plt.figure(figsize=(10, 6))
sns.barplot(data=top_courses, x="Enrollments", y="CourseName")
plt.title("Top 10 Courses by Transaction Count")
plt.xlabel("Number of Transactions")
plt.ylabel("Course")
save_chart("04_top_courses.png")
transactions["Amount Group"] = transactions["Amount"].apply(
    lambda amount: "Zero amount" if amount == 0 else "Positive amount"
)
plt.figure(figsize=(7, 5))
sns.countplot(data=transactions, x="Amount Group")
plt.title("Transactions by Amount Type")
plt.xlabel("Transaction Amount")
plt.ylabel("Number of Transactions")
save_chart("05_transaction_amounts.png")
monthly_activity = (
    transactions.dropna(subset=["TransactionDate"])
    .assign(Month=lambda df: df["TransactionDate"].dt.to_period("M").astype(str))
    .groupby("Month")
    .size()
    .reset_index(name="Transactions")
)
plt.figure(figsize=(12, 5))
sns.lineplot(data=monthly_activity, x="Month", y="Transactions", marker="o")
plt.title("Monthly Transaction Activity")
plt.xlabel("Month")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=45)
save_chart("06_monthly_activity.png")
print("\nEDUPRO EDA SUMMARY")
print("=" * 40)
print("\nLearner age summary:")
print(users["Age"].describe())
print("\nCourses by category:")
print(courses["CourseCategory"].value_counts())
print("\nCourses by level:")
print(courses["CourseLevel"].value_counts())
print("\nTop 10 courses by transaction count:")
print(top_courses[["CourseName", "Enrollments"]].to_string(index=False))
print("\nZero-value transactions:", (transactions["Amount"] == 0).sum())
print("Positive-value transactions:", (transactions["Amount"] > 0).sum())
print("\nCharts saved in:", VISUALS_DIR)
print("EDA COMPLETE")
