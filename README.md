# EduPro – Student Segmentation and Personalized Course Recommendation System

## Project Overview

EduPro is a Data Analytics and Machine Learning project developed as part of the Unified Mentor Data Analyst Internship. It focuses on analyzing student learning behavior, identifying learner segments using clustering techniques, and providing personalized course recommendations through a data-driven approach.

The project aims to understand different types of online learners, discover their learning preferences, and improve course discovery through personalized recommendations.

## Problem Statement

Traditional online learning platforms often provide generic course recommendations without considering individual learner behavior and preferences.

EduPro addresses this challenge by using data analytics and machine learning techniques to understand learner behavior, create meaningful learner segments, and recommend relevant courses.

## Project Objectives

- Analyze student enrollment and purchasing behavior.
- Identify different learner groups using clustering algorithms.
- Understand course preferences and learning patterns.
- Develop a personalized course recommendation system.
- Build an interactive dashboard for learner analytics and recommendations.

## Dataset Description

The project uses an Excel dataset containing four sheets:

**1. Users**
- UserID
- Age
- Gender

**2. Teachers**
- TeacherID
- TeacherName and teacher-related information

**3. Courses**
- CourseID
- CourseName
- CourseCategory
- CourseType
- CourseLevel
- CoursePrice
- CourseRating

**4. Transactions**
- UserID
- CourseID
- TransactionDate
- Amount

## Technologies and Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- K-Means Clustering
- Hierarchical Clustering
- Plotly
- Streamlit
- Joblib
- Jupyter Notebook

## Project Methodology

The project follows a structured Data Analytics and Machine Learning workflow.

1. Data Loading and Understanding
2. Exploratory Data Analysis (EDA)
3. Data Cleaning and Preprocessing
4. Learner-Level Data Aggregation
5. Feature Engineering
6. Numerical Feature Scaling
7. K-Means Clustering
8. Hierarchical Clustering Validation
9. Elbow Method and Silhouette Analysis
10. Learner Segmentation
11. Personalized Course Recommendation
12. Model Evaluation and Validation
13. Streamlit Dashboard Development

## Feature Engineering

Learner-level features were created to understand student behavior and preferences.

**Engagement Features**
- Total Transactions
- Unique Courses
- Enrollment Frequency
- Active Months

**Preference Features**
- Preferred Category
- Preferred Course Level
- Average Course Rating

**Behavioral Features**
- Total Spending
- Average Spending
- Category Diversity Score
- Learning Depth Index
- Beginner, Intermediate and Advanced Ratios
- Paid Enrollment Ratio

## Learner Segmentation Results

The final K-Means clustering model identified 7 distinct learner segments among 3,000 learners.

| Cluster | Learner Segment |
|---|---|
| 0 | Advanced Free Learners |
| 1 | Beginner Free Learners |
| 2 | Highly Engaged Explorers |
| 3 | Moderate Active Learners |
| 4 | Premium Occasional Learners |
| 5 | Low-Spending Casual Learners |
| 6 | Advanced Premium Learners |

**Clustering Performance:**
- Selected Clusters: 7
- K-Means Silhouette Score: 0.3740
- Davies-Bouldin Index: 1.1230
- Calinski-Harabasz Score: 1090.2641

## Personalized Course Recommendation System

A hybrid, cluster-aware recommendation approach was developed to recommend relevant courses to learners.

The recommendation logic uses four components:

| Recommendation Component | Weight |
|---|---:|
| Category Matching | 35% |
| Level Matching | 20% |
| Cluster Popularity | 25% |
| Course Rating | 20% |

The system generates five personalized course recommendations for each learner and excludes courses that the learner has already enrolled in.

## Recommendation Evaluation Results

The recommendation system was evaluated using a temporal train-test split.

| Metric | Result |
|---|---:|
| Total Learners | 3,000 |
| Total Courses | 60 |
| Total Recommendations | 15,000 |
| Recommendations per Learner | 5 |
| Precision@5 | 5.25% |
| Mean Recall@5 | 12.04% |
| Catalog Coverage | 100% |

The hybrid recommendation approach achieved the same Precision@5 as the cluster-popularity baseline in the current evaluation.

## Streamlit Dashboard

An interactive Streamlit dashboard was developed to explore learner segments and personalized recommendations.

**Dashboard Modules:**

1. Dashboard Overview
2. Learner Profile Explorer
3. Personalized Recommendations
4. Segment Comparison

The dashboard provides learner insights, visual analytics, segment comparisons, and course recommendation results.

## Project Structure

```text
EduPro-Student-Segmentation-and-Course-Recommendation/
│
├── Notebooks/
│   └── EduPro_Student_Segmentation_Final.ipynb
│
├── Source Code/
│
├── Models/
│
├── Visualizations/
│
├── Streamlit_App/
│
├── Research_Paper/
│
├── app.py
│
└── README.md
```

## Key Findings

- 3,000 learners were successfully segmented into 7 behavioral groups.
- The recommendation system generated 15,000 personalized recommendations.
- All 60 courses were represented in the recommendation catalog.
- The system provides five recommendations for every learner.
- Learner segmentation helps identify different learning and spending patterns.

## Limitations

- Actual course completion and engagement lift could not be measured because the dataset does not contain course completion or retention information.
- The recommendation evaluation is based on historical enrollment transactions.
- Temporal evaluation has a potential data leakage limitation because learner clustering features were calculated using the full-year dataset.
- The hybrid recommendation approach did not outperform the cluster-popularity baseline in Precision@5.

## Future Scope

- Incorporate course completion and learner feedback data.
- Explore collaborative filtering and advanced recommendation techniques.
- Improve recommendation relevance through further experimentation.
- Introduce real-time learner behavior tracking.
- Evaluate actual learner engagement and retention improvements.

## Conclusion

EduPro demonstrates how Data Analytics and Machine Learning can be used to understand online learner behavior and develop personalized course recommendations.

By combining learner segmentation, behavioral analysis, clustering techniques, and a recommendation system, the project provides a data-driven approach to improving course discovery and supporting personalized learning journeys.

## Project Information

**Project Name:** EduPro – Student Segmentation and Personalized Course Recommendation System

**Internship Organization:** Unified Mentor

**Project Domain:** Data Analytics and Machine Learning

**Application Framework:** Streamlit

**Project Type:** Data Analyst Internship Project

---

*Developed as part of the Unified Mentor Data Analyst Internship.*

