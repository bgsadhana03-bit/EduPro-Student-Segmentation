
import pandas as pd
import streamlit as st
from pathlib import Path

# 1. Page settings
st.set_page_config(
    page_title="EduPro Dashboard",
    page_icon="🎓",
    layout="wide"
)

# 2. Load project data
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

# 3. Clean course ratings for display
courses["CourseRating"] = pd.to_numeric(
    courses["CourseRating"], errors="coerce"
)

# 4. Dashboard heading
st.title("🎓 EduPro Learning Analytics")
st.subheader("Student Segmentation & Personalized Course Recommendations")

st.write(
    "An intelligent learning platform that analyzes learner behavior "
    "and suggests relevant courses."
)

st.divider()

# 5. Summary cards
st.header("Platform Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Learners", f"{learners['UserID'].nunique():,}")
col2.metric("Total Courses", f"{courses['CourseID'].nunique():,}")
col3.metric("Total Transactions", f"{transactions['TransactionID'].nunique():,}")

st.divider()

# 6. Learner profile
st.header("Learner Profile")

user_id = st.selectbox(
    "Select a Learner:",
    sorted(learners["UserID"].unique())
)

learner = learners[
    learners["UserID"] == user_id
].iloc[0]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Age", int(learner["Age"]))
col2.metric("Segment", int(learner["Segment"]))
col3.metric("Transactions", int(learner["TransactionCount"]))
col4.metric("Frequent Category", str(learner["MostFrequentCategory"]))

st.divider()

# 7. Personalized course recommendations
st.header("⭐ Recommended Courses")

history = transactions[
    transactions["UserID"] == user_id
]

seen_courses = set(history["CourseID"])

available = courses[
    ~courses["CourseID"].isin(seen_courses)
].copy()

preferred_category = learner["MostFrequentCategory"]

available["CategoryMatch"] = (
    available["CourseCategory"] == preferred_category
)

recommendations = available.sort_values(
    ["CategoryMatch", "CourseRating"],
    ascending=[False, False],
    na_position="last"
).head(5)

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
    "Recommendations prioritize the learner's frequent category "
    "and then course rating. Previous transactions are excluded."
)

st.divider()

# 8. Learner segment analysis
st.header("📊 Learner Segment Analysis")

segment_counts = (
    learners["Segment"]
    .value_counts()
    .sort_index()
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Learners in Each Segment")
    st.bar_chart(segment_counts)

with col2:
    st.subheader("Segment Distribution (%)")
    segment_percentages = (
        segment_counts / len(learners) * 100
    )
    st.bar_chart(segment_percentages)

st.divider()

# 9. Course category analysis
st.header("📚 Course Category Analysis")

category_counts = (
    courses["CourseCategory"]
    .value_counts()
)

st.bar_chart(category_counts)

st.caption("Number of available courses in each category.")

# 10. Footer
st.divider()
st.caption("EduPro Student Segmentation & Personalized Course Recommendation System")
