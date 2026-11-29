import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "reports" / "learner_segments.csv"
REPORTS_DIR = PROJECT_DIR / "reports"
VISUALS_DIR = PROJECT_DIR / "visuals"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
VISUALS_DIR.mkdir(parents=True, exist_ok=True)
learners = pd.read_csv(DATA_FILE)
profiles = learners.groupby("Segment").agg(
    LearnerCount=("UserID", "count"),
    AverageAge=("Age", "mean"),
    AverageTransactions=("TransactionCount", "mean"),
    AverageUniqueCourses=("UniqueCourses", "mean"),
    AverageRecordedAmount=("TotalAmount", "mean"),
    AverageCourseRating=("AverageCourseRating", "mean")
).round(2)
profiles["LearnerPercentage"] = (
    profiles["LearnerCount"] / len(learners) * 100
).round(2)
profiles["MostCommonCategory"] = (
    learners.groupby("Segment")["MostFrequentCategory"]
    .agg(lambda values: values.mode().iloc[0])
)
output_file = REPORTS_DIR / "segment_interpretation.csv"
profiles.to_csv(output_file)
print("STEP 8: SEGMENT INTERPRETATION")
print("=" * 40)
print("Total learners:", len(learners))
print("\nSegment profiles:")
print(profiles.to_string())
print("\nLearner counts by segment:")
print(learners["Segment"].value_counts().sort_index().to_string())
plt.figure(figsize=(8, 5))
plt.bar(
    profiles.index.astype(str),
    profiles["LearnerCount"]
)
plt.title("Number of Learners in Each Segment")
plt.xlabel("Segment")
plt.ylabel("Number of Learners")
plt.tight_layout()
chart_file = VISUALS_DIR / "08_segment_sizes.png"
plt.savefig(chart_file, dpi=300, bbox_inches="tight")
plt.show()
plt.close()
print("\nSaved profile:", output_file)
print("Saved chart:", chart_file)
print("STEP 8 COMPLETE")