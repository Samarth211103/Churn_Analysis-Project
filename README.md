
# 🎓 Predicting Dropouts: Data-Driven Retention Strategies for Excelerate

This project analyzes learner engagement data from **Excelerate** to identify the most important factors behind user dropout and build an end-to-end **churn prediction system**.
The project includes **EDA, churn classification, machine learning modeling, and a recommendation engine**, based on insights from the project presentation .

---

## 📌 Project Overview

Excelerate provided a dataset containing every user who created an account on the platform.
Our objectives were:

* 🔍 Analyze user behavior and identify dropout trends
* 🧹 Clean and engineer churn labels
* 🤖 Build a predictive model to estimate dropout probability
* 🎯 Recommend strategies to reduce churn
* ⚙️ Design an automated retention intervention system

**Team 1407 AI – Team 3**

* **Samarth Gupta – Team Lead**
* Shady Hany – Project Manager
* Brijesh Janghel – Project Manager
* Kumar Gaurav – Project Lead
* Ahmed Ibrahim – Project Lead
* Nao Joy – Project Scribe

---

## 📊 Exploratory Data Analysis (EDA)

Key analyses included:

* User age distribution & its effect on churn
* Monthly signup trends
* Country-wise segmentation
* Course completion rates
* Average engagement timelines
* High-risk months (e.g., **June** and **August**)

These insights helped shape a preliminary hypothesis of why learners disengage.

---

## 🔄 Churn Classification

* Cleaned and prepared the dataset.
* Labeled each user as **“active”** or **“churned.”**
* Visualized churn correlations with:

  * Age groups
  * Signup months
  * Geographical regions

This helped us determine the strongest dropout signals.

---

## 🤖 Predictive Modeling

We built a **Random Forest Classification Model** to quantify dropout probability.

### 🔑 Key Findings:

* **Age** is the strongest predictor of churn.
* **Country** also plays a major role.
* Model evaluation using the confusion matrix showed strong performance.
* Feature importance analysis confirmed age as the #1 influencing factor.

---

## 🎯 Recommendation System

Based on model outputs and EDA insights, we designed a **Retention Intervention Engine**:

### 📌 Recommended Strategies:

* Early check-in emails during the first week
* Gamified challenges for engagement boosts
* Personalized support for **older learners**
* Pre-course onboarding for learners from **high-churn countries**
* Automated alerts for high-risk users based on model predictions

These targeted steps aim to reduce churn by addressing specific behavioral patterns.

---

## 🧠 Conclusion

* EDA + churn classification + ML modeling creates a strong predictive framework.
* Age, country, and signup month are **key churn signals**.
* Personalized, timely interventions can significantly **improve learner retention**.

---

## 🚀 Next Steps

* Perform A/B testing on engagement strategies
* Collect qualitative feedback from non-completers
* Expand model features using:

  * User behavior logs
  * Time-series engagement patterns
  * Text feedback (NLP-based sentiment)

---

## 🛠️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Matplotlib / Seaborn
* Machine Learning Classification
* Data Storytelling & Visualization

---

## 🤝 Contributions

Feel free to fork this repo, open issues, or suggest improvements!

---

## 📬 Contact

For collaboration or queries, connect via GitHub or LinkedIn.

---
