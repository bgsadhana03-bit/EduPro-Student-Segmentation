import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "reports" / "merged_transactions.csv"
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
data = pd.read_csv(DATA_FILE)
learner_features = data.groupby("UserID").agg(
    Age=("Age", "first"),
    Gender=("Gender", "first"),
    TransactionCount=("TransactionID", "count"),
    UniqueCourses=("CourseID", "nunique"),
    TotalAmount=("Amount", "sum"),
    AverageCourseRating=("CourseRating", "mean")
).reset_index()
category_counts = (
    data.groupby(["UserID", "CourseCategory"])
    .size()
    .reset_index(name="CategoryCount")
    .sort_values(
        ["UserID", "CategoryCount", "CourseCategory"],
        ascending=[True, False, True]
    )
)
preferred_categories = (
    category_counts
    .drop_duplicates(subset="UserID")
    [["UserID", "CourseCategory"]]
    .rename(columns={"CourseCategory": "MostFrequentCategory"})
)
learner_features = learner_features.merge(
    preferred_categories,
    on="UserID",
    how="left",
    validate="one_to_one"
)
output_file = REPORTS_DIR / "learner_features.csv"
learner_features.to_csv(output_file, index=False)
print("STEP 6: LEARNER FEATURE SUMMARY")
print("=" * 40)
print("Unique learners in summary:", len(learner_features))
print("\nFirst five learners:")
print(learner_features.head().to_string(index=False))
print("\nSummary statistics:")
print(learner_features.describe().round(2).to_string())
print("\nMissing values:")
print(learner_features.isnull().sum().to_string())
print("\nSaved file:", output_file)
print("STEP 6 COMPLETE")
