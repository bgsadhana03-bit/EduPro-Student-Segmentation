# Executive Summary
## EduPro — Student Segmentation and Personalized Course Recommendation System

### Project Overview

The EduPro Student Segmentation and Personalized Course Recommendation System is a Python-based machine learning project designed to analyze learner behavior, identify learner groups, and recommend relevant courses based on historical transaction patterns.

The project combines data analysis, machine learning, and an interactive web dashboard to demonstrate how online education platforms can provide more personalized learning suggestions.

### Problem

Online learning platforms offer many courses, but learners may find it difficult to identify courses matching their interests. EduPro addresses this challenge by analyzing learner transaction history and frequently selected course categories.

### Dataset

The project uses an Excel dataset containing:

- 3,000 learners
- 60 teachers
- 60 courses
- 10,000 transactions

### Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- K-Means clustering
- Streamlit
- Excel

### Project Implementation

The project follows these major stages:

1. Data exploration and quality checking.
2. Exploratory data analysis and visualization.
3. Integration of learner, course, and transaction datasets.
4. Learner feature engineering.
5. K-Means learner segmentation.
6. Interpretation of learner segments.
7. Personalized course recommendation.
8. Recommendation evaluation.
9. Development of an interactive Streamlit dashboard.

### Key Results

The K-Means algorithm identified two learner segments.

- Segment 0: 2,546 learners.
- Segment 1: 454 learners.

The recommendation evaluation achieved:

| Metric | Result |
|---|---:|
| Learners evaluated | 3,000 |
| Recommendation coverage | 100% |
| Total recommendations | 15,000 |
| Average recommended course rating | 3.54 |
| Category match rate | 73.86% |
| Previously transacted courses recommended | 0 |

### Main Outcome

The project successfully developed a learner segmentation and course recommendation workflow. Every learner received five course suggestions, and previously transacted courses were excluded.

An interactive Streamlit dashboard was created to display learner profiles, recommended courses, and learner segment statistics.

### Conclusion

EduPro demonstrates the practical use of Python, data analysis, and K-Means clustering in an online education environment. The project provides a foundation for more advanced recommendation systems that could incorporate learner feedback, course completion, and collaborative filtering in the future.