import pandas as pd
import streamlit as st
from pathlib import Path
st.set_page_config(
    page_title="EduPro Course Recommendations",
    page_icon="🎓",
    layout="wide"
)
PROJECT_DIR = Path(__file__).resolve().parent
learners = pd.read_csv(
    PROJECT_DIR / "reports" / "learner_segments.csv"
)
transactions = pd.read_csv(
    PROJECT_DIR / "reports" / "merged_transactions.csv"
)
courses = pd.read_excel(
    PROJECT_DIR / "data" / "EduPro Online Platform.xlsx",
    sheet_name="Courses"
)
st.title("🎓 EduPro Student Segmentation")
st.subheader("Personalized Course Recommendation System")
st.write(
    "Explore learner profiles and discover personalized "
    "course recommendations based on historical transactions."
)
st.divider()
st.header("Learner Profile")
user_id = st.selectbox(
    "Select a learner ID:",
    sorted(learners["UserID"].unique())
)
learner = learners[
    learners["UserID"] == user_id
].iloc[0]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Age", int(learner["Age"]))
col2.metric("Segment", int(learner["Segment"]))
col3.metric(
    "Transactions",
    int(learner["TransactionCount"])
)
col4.metric(
    "Most Frequent Category",
    str(learner["MostFrequentCategory"])
)
st.divider()
history = transactions[
    transactions["UserID"] == user_id
]
seen_courses = set(history["CourseID"])
available_courses = courses[
    ~courses["CourseID"].isin(seen_courses)
].copy()
preferred_category = learner["MostFrequentCategory"]
available_courses["CategoryMatch"] = (
    available_courses["CourseCategory"] == preferred_category
)
recommendations = available_courses.sort_values(
    ["CategoryMatch", "CourseRating"],
    ascending=[False, False]
).head(5)
st.header("Recommended Courses")
if recommendations.empty:
    st.info("No new courses are available for this learner.")
else:
    st.dataframe(
        recommendations[
            [
                "CourseID",
                "CourseName",
                "CourseCategory",
                "CourseLevel",
                "CoursePrice",
                "CourseRating"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )
st.caption(
    "Recommendations prioritize the learner's most frequent "
    "historical category, followed by course rating. "
    "They are suggestions, not guarantees of suitability."
)
st.divider()
st.header("Learner Segment Overview")
segment_counts = (
    learners["Segment"]
    .value_counts()
    .sort_index()
)
st.bar_chart(segment_counts)
st.write("Number of learners in each segment:")
st.dataframe(
    segment_counts.rename("Number of Learners"),
    use_container_width=True
)