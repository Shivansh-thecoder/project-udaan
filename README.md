# 🎓 Project Udaan: Educational Vulnerability Assessment Platform

## Overview

Project Udaan is an AI-powered Educational Vulnerability Assessment Platform designed to identify at-risk students and recommend targeted interventions before academic failure or dropout occurs.

The project combines:

* Exploratory Data Analysis (EDA)
* Feature Engineering
* Educational Vulnerability Index (EVI)
* Machine Learning (XGBoost)
* Explainable Risk Segmentation
* Large Language Model (LLM) Recommendations
* Interactive Streamlit Dashboard

Rather than only predicting whether a student will drop out, Project Udaan provides a comprehensive vulnerability assessment framework that enables educational institutions, NGOs, and policymakers to prioritize interventions and improve student outcomes.

---

# Problem Statement

Student dropout is a significant challenge across higher education systems worldwide.

Traditional approaches often identify students only after academic failure has already occurred.

Project Udaan aims to answer:

> Which students are most vulnerable, why are they vulnerable, and what interventions can help improve their educational outcomes?

The goal is not merely prediction, but actionable decision support.

---

# Objectives

* Identify key drivers of student vulnerability.
* Predict educational outcomes using machine learning.
* Develop a transparent Educational Vulnerability Index (EVI).
* Segment students into risk categories.
* Generate AI-powered intervention recommendations.
* Build an interactive dashboard for decision-makers.

---

# Dataset

## Source

Student Performance Dataset (Higher Education)

The dataset contains academic, demographic, socioeconomic, and financial information for students enrolled in higher education programs.

## Target Classes

* Graduate
* Enrolled
* Dropout

## Dataset Size

* 4,424 students
* Multiple academic and socioeconomic variables

---

# Project Workflow

## 1. Data Audit

Performed comprehensive data quality assessment including:

* Missing value analysis
* Duplicate record detection
* Data type verification
* Consistency checks
* Feature categorization

---

## 2. Exploratory Data Analysis (EDA)

EDA was conducted across multiple dimensions.

### Academic Factors

Analyzed:

* Curricular units enrolled
* Curricular units approved
* Grades
* Academic performance indicators

### Financial Factors

Analyzed:

* Scholarship status
* Tuition fee status
* Debtor status

### Demographic Factors

Analyzed:

* Age at enrollment
* Gender
* Marital status
* Nationality

### Family Factors

Analyzed:

* Parents' education
* Parents' occupation

### Key Findings

* Academic performance is the strongest predictor of educational outcomes.
* Financial stress significantly increases dropout risk.
* Students with overdue tuition payments exhibit substantially higher dropout rates.
* Academic success and approval efficiency are highly correlated with graduation outcomes.

---

# Feature Engineering

To improve interpretability and predictive performance, multiple domain-driven features were engineered.

## Academic Success Rate

Measures student academic effectiveness.

Academic_Success_Rate = Approved Units / Enrolled Units

Purpose:

* Captures overall academic success.
* Strongest engineered feature.

---

## Approval Efficiency

Measures how efficiently a student converts enrollment into successful completion.

Purpose:

* Reflects academic consistency.
* Highly predictive of educational outcomes.

---

## Academic Performance Score

Composite academic performance metric.

Combines:

* Academic results
* Approval counts
* Academic achievement indicators

Purpose:

* Represents overall educational standing.

---

## Financial Risk Score

Captures student financial vulnerability.

Built using:

* Scholarship status
* Debtor status
* Tuition fee status

Purpose:

* Identifies financially vulnerable students.

---

## Performance Trend

Measures improvement or decline in academic trajectory.

Purpose:

* Detects deteriorating academic performance.
* Enables early intervention.

---

# Machine Learning Pipeline

## Models Evaluated

The following models were trained and compared:

* Logistic Regression
* Random Forest
* Extra Trees Classifier
* Gradient Boosting Classifier
* XGBoost Classifier

---

## Evaluation Metrics

Models were evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score
* Weighted F1 Score

---

## Best Model

### XGBoost Classifier

Performance:

* Weighted F1 Score ≈ 0.775
* Strong multiclass classification performance
* Robust handling of educational outcome prediction

Predicted Classes:

* Graduate
* Enrolled
* Dropout

---

# Feature Importance Analysis

Feature importance analysis revealed that the strongest predictors were:

1. Academic Success Rate
2. Approval Efficiency
3. Academic Performance Score
4. Financial Risk Indicators
5. Tuition Fee Status

This validated the findings from the exploratory analysis.

---

# Educational Vulnerability Index (EVI)

## Motivation

While machine learning can predict outcomes, educational institutions require a more interpretable and actionable framework.

Therefore, an Educational Vulnerability Index (EVI) was developed.

The EVI quantifies overall student vulnerability on a scale from 0 to 100.

---

## EVI Components

### Academic Risk

Derived from:

* Academic Success Rate
* Approval Efficiency
* Academic Performance

### Financial Risk

Derived from:

* Financial Risk Score
* Tuition Fee Status
* Debtor Status

### Trend Risk

Derived from:

* Performance Trend

### Model Risk

Derived from:

* XGBoost Dropout Probability

---

## EVI Formula

The final EVI combines multiple weighted risk dimensions:

* Academic Risk
* Financial Risk
* Trend Risk
* Predictive Risk

Higher EVI values indicate greater educational vulnerability.

---

# Risk Segmentation

Students are categorized into four risk groups:

| Category | EVI Range |
| -------- | --------- |
| Low      | 0 – 20    |
| Medium   | 20 – 40   |
| High     | 40 – 60   |
| Critical | 60+       |

---

# EVI Validation

The Educational Vulnerability Index was validated against actual student outcomes.

## Dropout Rate by Risk Category

| Risk Category | Dropout Rate |
| ------------- | ------------ |
| Low           | 2.31%        |
| Medium        | 8.83%        |
| High          | 48.97%       |
| Critical      | 84.03%       |

## Graduation Rate by Risk Category

| Risk Category | Graduation Rate |
| ------------- | --------------- |
| Low           | 94.30%          |
| Medium        | 71.07%          |
| High          | 9.12%           |
| Critical      | 7.10%           |

## Key Insight

Students classified as Critical Risk exhibited an 84% dropout rate compared to only 2.3% among Low Risk students.

This demonstrates the effectiveness of the Educational Vulnerability Index as a student intervention prioritization framework.

---

# Dashboard

The project includes an interactive Streamlit dashboard.

## Dashboard Features

### Overview Dashboard

Displays:

* Total Students
* Average EVI
* Risk Distribution
* Dropout Statistics

### Student Explorer

Provides:

* Student Profile
* Educational Background
* Risk Assessment
* EVI Score
* Risk Drivers
* Outcome Outlook

### Educational Vulnerability Gauge

Visual representation of:

* Low Risk
* Medium Risk
* High Risk
* Critical Risk

---

# AI Intervention Assistant

Project Udaan integrates Groq-powered LLM recommendations.

## Model

* Llama 3.3 70B

## Purpose

Generate actionable intervention plans based on:

* EVI Score
* Academic Success
* Financial Risk
* Performance Trends
* Student Profile

---

## Example Output

The AI assistant provides:

### Risk Summary

Explains overall student vulnerability.

### Key Vulnerability Factors

Identifies primary risk drivers.

### Intervention Priority

Classifies urgency as:

* Low
* Medium
* High
* Immediate

### Recommended Actions

Examples:

* Financial aid review
* Academic mentoring
* Attendance monitoring
* Counseling support
* Career guidance

### Expected Impact

Predicts potential benefits of intervention.

---

# Tech Stack

## Data Science

* Python
* Pandas
* NumPy
* Scikit-Learn
* XGBoost

## Visualization

* Matplotlib
* Seaborn
* Plotly

## Dashboard

* Streamlit

## AI

* Groq API
* Llama 3.3 70B

## Model Persistence

* Joblib

---

# Project Structure

```text
Project_Udaan/

├── app.py
│
├── data/
│   ├── data.csv
│   ├── processed_data.csv
│   └── final_student_risk_dataset.csv
│
├── models/
│   └── xgboost_model.pkl
│
├── pages/
│   ├── Dashboard.py
│   ├── Student_Explorer.py
│   └── AI_Intervention.py
│
├── utils/
│   ├── load_data.py
│   ├── helper.py
│   ├── mappings.py
│   └── llm.py
│
├── notebooks/
│   ├── data_audit.ipynb
│   ├── eda.ipynb
│   ├── feature_engineering.ipynb
│   └── model_training.ipynb
│
└── README.md
```

---

# Future Improvements

Potential enhancements include:

* Real-time student monitoring
* PDF intervention reports
* Multi-student prioritization queues
* Cohort-level analytics
* Integration with educational policy knowledge bases
* Retrieval-Augmented Generation (RAG)
* Power BI integration
* Institutional deployment

---

# Conclusion

Project Udaan demonstrates how data science, machine learning, explainable risk scoring, and generative AI can be combined to address educational inequality and student dropout challenges.

By transforming raw student data into actionable insights and intervention recommendations, the platform enables educational institutions and NGOs to proactively support vulnerable students and improve educational outcomes.
