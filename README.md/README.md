# EduPro – Student Segmentation and Personalized Course Recommendation System

## Project Overview

EduPro is a data analytics and machine learning project designed to understand learner behaviour and provide personalized course recommendations.

The project analyzes learner information and course transaction history to identify different learner segments and recommend courses based on their interests and previous learning activity.

## Problem Statement

Online learning platforms offer many courses, but learners may find it difficult to identify courses that match their interests.

EduPro addresses this challenge by:
- Analyzing learner transaction behaviour.
- Grouping learners into meaningful segments.
- Recommending courses based on historical category preferences.
- Presenting insights through an interactive dashboard.

## Project Objectives

- Explore and understand learner and course datasets.
- Clean and combine data from multiple Excel sheets.
- Perform exploratory data analysis (EDA).
- Create learner-level features.
- Apply K-Means clustering to segment learners.
- Build a personalized course recommendation system.
- Evaluate recommendation coverage and category matching.
- Display results using a Streamlit dashboard.

## Technologies Used

- **Python** – Main programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib / Seaborn** – Data visualization
- **Scikit-learn** – Feature scaling and K-Means clustering
- **Streamlit** – Interactive dashboard
- **Excel** – Dataset source
- **Git and GitHub** – Version control and project hosting

## Dataset Description

The project uses an Excel workbook containing four datasets:

| Dataset | Number of Records | Description |
|---|---:|---|
| Users | 3,000 | Learner details |
| Teachers | 60 | Teacher information |
| Courses | 60 | Course details |
| Transactions | 10,000 | Learner course transactions |

The datasets are combined and analyzed to understand learner behaviour.

## Project Workflow

1. **Data Exploration:** Examined the structure, size, and columns of each dataset.
2. **Data Quality Checks:** Checked missing values, duplicate records, and data consistency.
3. **Exploratory Data Analysis:** Created charts to understand learner ages, course categories, course levels, and transaction patterns.
4. **Data Merging:** Combined transaction, user, and course information.
5. **Feature Engineering:** Created learner-level features such as transaction count, unique courses, total recorded transaction amount, and average course rating.
6. **Learner Segmentation:** Applied K-Means clustering to group learners based on selected features.
7. **Segment Interpretation:** Compared the characteristics of the identified learner groups.
8. **Course Recommendations:** Recommended courses based on learner category preferences while excluding previously transacted courses.
9. **Evaluation:** Measured recommendation coverage, category match rate, and average recommended course rating.
10. **Dashboard:** Built an interactive Streamlit application to explore learner segments and recommendations.

## Key Results

- **3,000** learners analyzed.
- **60** courses included.
- **10,000** transactions analyzed.
- **2** learner segments selected using silhouette-score comparison.
- **0.43** approximately, the silhouette score for the selected two-cluster model.
- **100%** recommendation coverage: every learner received recommendations.
- **73.86%** category match rate.
- **3.54** average rating of recommended courses.
- **0** previously transacted courses included in the generated recommendations.

## Learner Segmentation

The clustering analysis identified two groups:

- **Segment 0:** Learners with fewer recorded transactions.
- **Segment 1:** Learners with more recorded transactions.

The segments primarily differ in transaction activity and recorded transaction amounts. Their average ages and course ratings are quite similar.

## Streamlit Dashboard

The project includes an interactive dashboard that allows users to:

- Select a learner.
- View learner profile information.
- Explore personalized course recommendations.
- View learner segment distributions.
- Explore course category statistics.

To run the dashboard locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL displayed in your terminal, usually:

`http://localhost:8501`

## Project Structure

```text
EduPro_Project/
│
├── data/
│   └── EduPro Online Platform.xlsx
│
├── notebooks/
│   ├── 01_data_exploration.py
│   ├── 02_data_quality.py
│   ├── 03_exploratory_data_analysis.py
│   ├── 04_merge_datasets.py
│   ├── 05_learner_features.py
│   ├── 06_learner_segmentation.py
│   ├── 07_interpret_segments.py
│   ├── 08_course_recommendations.py
│   └── 09_evaluate_recommendations.py
│
├── reports/
│   ├── EduPro_Research_Paper.md
│   ├── EduPro_Executive_Summary.md
│   ├── merged_transactions.csv
│   ├── learner_features.csv
│   ├── learner_segments.csv
│   ├── segment_profile.csv
│   └── all_recommendations.csv
│
├── visuals/
│
├── app.py
├── requirements.txt
└── README.md
```

## Limitations

- The dataset does not contain course completion information.
- Recommendations are based on transaction history and course category preferences.
- Recommendation coverage indicates that suggestions were generated for every learner; it does not prove that learners liked or purchased them.
- Category match rate measures category alignment, not actual recommendation accuracy.
- Real user feedback, clicks, and conversion data would be needed for stronger evaluation.

## Future Enhancements

- Include course completion and learner feedback data.
- Improve recommendations using collaborative filtering.
- Add user login and personalized learner profiles.
- Deploy the dashboard online.
- Evaluate recommendations using real user interactions.

## Conclusion

EduPro demonstrates how data analytics and machine learning can be used to understand learner behaviour, segment learners, and generate personalized course recommendations.

The project combines data preprocessing, exploratory analysis, feature engineering, K-Means clustering, recommendation logic, evaluation, and interactive visualization in one end-to-end workflow.