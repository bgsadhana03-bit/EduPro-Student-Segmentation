
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_DIR / "reports"

learners = pd.read_csv(REPORTS_DIR / "learner_segments.csv")
transactions = pd.read_csv(REPORTS_DIR / "merged_transactions.csv")
courses = pd.read_excel(
    PROJECT_DIR / "data" / "EduPro Online Platform.xlsx",
    sheet_name="Courses"
)

all_recommendations = []

# Test the recommendation process for every learner
for _, learner in learners.iterrows():
    user_id = learner["UserID"]

    # Find courses already in this learner's transaction history
    learner_history = transactions[
        transactions["UserID"] == user_id
    ]

    seen_courses = set(learner_history["CourseID"])

    # Keep courses not previously transacted for
    available = courses[
        ~courses["CourseID"].isin(seen_courses)
    ].copy()

    # Check whether each course matches the learner's category
    preferred_category = learner["MostFrequentCategory"]

    available["CategoryMatch"] = (
        available["CourseCategory"] == preferred_category
    )

    # Matching categories first, then higher ratings
    recommended = available.sort_values(
        ["CategoryMatch", "CourseRating"],
        ascending=[False, False]
    ).head(5)

    for _, course in recommended.iterrows():
        all_recommendations.append({
            "UserID": user_id,
            "Segment": learner["Segment"],
            "CourseID": course["CourseID"],
            "CourseName": course["CourseName"],
            "CourseCategory": course["CourseCategory"],
            "CourseRating": course["CourseRating"],
            "CategoryMatch": course["CategoryMatch"],
            "PreviouslyTransacted": (
                course["CourseID"] in seen_courses
            )
        })

# Convert results into a table
results = pd.DataFrame(all_recommendations)

# Save recommendations for all learners
output_file = REPORTS_DIR / "all_recommendations.csv"
results.to_csv(output_file, index=False)

# Calculate evaluation checks
learners_with_recommendations = results["UserID"].nunique()

total_learners = learners["UserID"].nunique()

coverage = (
    learners_with_recommendations / total_learners * 100
)

category_match_rate = (
    results["CategoryMatch"].mean() * 100
    if not results.empty else 0
)

average_rating = (
    results["CourseRating"].mean()
    if not results.empty else 0
)

previously_seen_count = results[
    "PreviouslyTransacted"
].sum()

print("STEP 10: RECOMMENDATION EVALUATION")
print("=" * 45)
print("Total learners:", total_learners)
print("Learners receiving recommendations:",
      learners_with_recommendations)
print("Recommendation coverage (%):", round(coverage, 2))
print("Total recommendations:", len(results))
print("Average recommended course rating:",
      round(average_rating, 2))
print("Category match rate (%):",
      round(category_match_rate, 2))
print("Previously transacted courses recommended:",
      int(previously_seen_count))

print("\nRecommendations by segment:")
if not results.empty:
    print(results.groupby("Segment").size().to_string())

print("\nSaved recommendations:", output_file)
print("STEP 10 COMPLETE")
