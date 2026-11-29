import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "EduPro Online Platform.xlsx"
LEARNER_FILE = PROJECT_DIR / "reports" / "learner_segments.csv"
TRANSACTION_FILE = PROJECT_DIR / "reports" / "merged_transactions.csv"
REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
learners = pd.read_csv(LEARNER_FILE)
transactions = pd.read_csv(TRANSACTION_FILE)
courses = pd.read_excel(DATA_FILE, sheet_name="Courses")
user_id = input("Enter a learner ID (example: U00003): ").strip()
learner_matches = learners[learners["UserID"] == user_id]

if learner_matches.empty:
    print("Learner ID not found. Please check the ID and try again.")
else:
    learner = learner_matches.iloc[0]
    learner_transactions = transactions[
        transactions["UserID"] == user_id
    ]
    already_seen = set(learner_transactions["CourseID"])
    preferred_category = learner["MostFrequentCategory"]
    available_courses = courses[
        ~courses["CourseID"].isin(already_seen)
    ].copy()
    available_courses["CategoryMatch"] = (
        available_courses["CourseCategory"] == preferred_category
    )
    recommendations = available_courses.sort_values(
        by=["CategoryMatch", "CourseRating"],
        ascending=[False, False]
    ).head(5)
    print("\nPERSONALIZED COURSE RECOMMENDATIONS")
    print("=" * 45)
    print("Learner ID:", user_id)
    print("Learner age:", learner["Age"])
    print("Learner segment:", learner["Segment"])
    print("Most frequent historical category:", preferred_category)
    print("Previously transacted courses:", len(already_seen))
    if recommendations.empty:
        print("\nNo new courses are available to recommend.")
    else:
        print("\nRecommended courses:")
        print(
            recommendations[
                [
                    "CourseID",
                    "CourseName",
                    "CourseCategory",
                    "CourseLevel",
                    "CoursePrice",
                    "CourseRating"
                ]
            ].to_string(index=False)
        )
        output_file = REPORTS_DIR / f"recommendations_{user_id}.csv"
        recommendations[
            [
                "CourseID",
                "CourseName",
                "CourseCategory",
                "CourseLevel",
                "CoursePrice",
                "CourseRating"
            ]
        ].to_csv(output_file, index=False)
        print("\nSaved recommendations to:", output_file)
    print("\nSTEP 9 COMPLETE")