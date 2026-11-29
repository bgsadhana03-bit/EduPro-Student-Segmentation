# Student Segmentation and Personalized Course Recommendation System for EduPro

## Abstract

This project presents a Student Segmentation and Personalized Course Recommendation System for an online learning platform called EduPro. The main objective is to understand learner behavior, group learners based on their activity, and recommend suitable courses using historical transaction information.

The project uses Python, Pandas, data visualization, and the K-Means clustering algorithm. A recommendation system is developed using learners' most frequent course categories and course ratings. A Streamlit dashboard is also created to display learner profiles, course recommendations, and segment statistics.

The dataset contains 3,000 learners, 60 teachers, 60 courses, and 10,000 transactions.

## 1. Introduction

Online learning platforms provide many courses to learners. However, learners may find it difficult to identify courses that match their interests.

This project aims to solve this problem by analyzing learner transaction history and identifying groups of learners with similar characteristics.

The system also provides personalized course suggestions through an interactive dashboard.

## 2. Problem Statement

Learners have different interests and learning behaviors. Providing the same courses to everyone may not be useful.

EduPro needs a system that can:
- Analyze learner transaction history.
- Identify learner groups.
- Understand frequently selected course categories.
- Recommend courses that learners have not previously transacted for.
- Display results through a user-friendly dashboard.

## 3. Objectives

1. Explore and clean the available dataset.
2. Combine learner, course, and transaction information.
3. Extract useful learner features.
4. Apply K-Means clustering to segment learners.
5. Interpret the identified learner segments.
6. Recommend courses based on historical category preferences and ratings.
7. Evaluate the recommendation process.
8. Develop an interactive Streamlit dashboard.

## 4. Dataset Description

The EduPro dataset is stored in an Excel workbook containing four sheets.

| Dataset | Number of Records |
|---|---:|
| Users | 3,000 |
| Teachers | 60 |
| Courses | 60 |
| Transactions | 10,000 |

The transaction data contains learner IDs, course IDs, transaction dates, payment amounts, payment methods, and teacher IDs.

## 5. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Excel

## 6. Methodology

### 6.1 Data Exploration and Cleaning

The four datasets were examined to understand their structure, columns, and record counts.

The quality checks found no missing values or duplicate rows. Transaction references were also checked against the corresponding learner, course, and teacher records.

### 6.2 Exploratory Data Analysis

Charts were created to understand learner age distribution, course categories, course levels, popular courses, transaction amounts, and monthly activity.

### 6.3 Data Integration

The transaction dataset was combined with learner and course information using their respective IDs.

The resulting merged dataset contained 10,000 rows and 16 columns.

### 6.4 Feature Engineering

Learner-level features were created, including:
- Age
- Transaction count
- Number of unique courses
- Total recorded transaction amount
- Average course rating
- Most frequent course category

A total of 3,000 learner profiles were generated.

### 6.5 Learner Segmentation

K-Means clustering was applied using standardized numerical features and encoded course category information.

Different cluster counts were compared using silhouette scores. Two clusters produced the highest silhouette score among the tested values.

### 6.6 Personalized Course Recommendations

The recommendation process uses each learner's most frequent historical course category.

Previously transacted courses are excluded. Remaining courses are ranked by category match and course rating, and up to five recommendations are displayed.

## 7. Results and Discussion

The clustering process identified two learner segments.

| Metric | Segment 0 | Segment 1 |
|---|---:|---:|
| Learners | 2,546 | 454 |
| Average age | 24.99 | 24.91 |
| Average transactions | 1.54 | 13.37 |
| Average recorded amount | 134.43 | 1,253.43 |
| Average course rating | 3.14 | 3.12 |

Segment 0 contains learners with fewer recorded transactions, while Segment 1 contains learners with considerably more recorded transactions.

The recommendation evaluation produced the following results:

| Evaluation Metric | Result |
|---|---:|
| Total learners evaluated | 3,000 |
| Learners receiving recommendations | 3,000 |
| Recommendation coverage | 100% |
| Total recommendations | 15,000 |
| Average recommended course rating | 3.54 |
| Category match rate | 73.86% |
| Previously transacted courses recommended | 0 |

These results show that the recommendation process generated five suggestions for every learner and avoided courses already present in their transaction history.

## 8. Streamlit Dashboard

An interactive Streamlit application was developed to make the system easier to use.

The dashboard provides:
- Learner selection.
- Learner profile information.
- Personalized course recommendations.
- Learner segment statistics.
- Course category analysis.

## 9. Limitations

The current recommendation system uses historical category preferences and course ratings. It does not use course completion information, learner feedback, or advanced recommendation algorithms.

The recommendations should therefore be treated as suggestions rather than guaranteed indicators of learner suitability.

## 10. Future Enhancements

Future improvements may include:
- Collecting learner feedback.
- Incorporating course completion data.
- Using collaborative filtering.
- Improving recommendation evaluation with user interaction data.
- Deploying the application online.
- Adding more advanced visualizations.

## 11. Conclusion

The EduPro Student Segmentation and Personalized Course Recommendation System demonstrates how data analysis and machine learning can be used to understand learner behavior and provide personalized course suggestions.

The project successfully processed 3,000 learner profiles, identified two learner segments, generated 15,000 course recommendations, and achieved 100% recommendation coverage.

The Streamlit dashboard makes the results accessible through a simple interactive interface.

Overall, the project demonstrates the practical application of Python, data analysis, K-Means clustering, and recommendation techniques in an online education environment.