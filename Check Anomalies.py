# 📦 Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 🔧 Read the CSV
df = pd.read_csv('Cleaned_Preprocessed_Dataset_Week1.csv', parse_dates=['Learner SignUp DateTime', 'Apply Date', 'Opportunity Start Date'])

# 📋 Basic Overview
print("Shape of data:", df.shape)
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())
print("\nStatistical Summary:\n", df.describe(include='all'))

# 📊 Categorical Value Distribution
print("\nStatus Description Counts:\n", df['Status Description'].value_counts())
print("\nGender Distribution:\n", df['Gender'].value_counts())
print("\nTop Majors:\n", df['Current/Intended Major'].value_counts().head(10))

# 📈 Time-based Signups
df['SignUp Date'] = pd.to_datetime(df['Learner SignUp DateTime']).dt.date
df['SignUp Month'] = pd.to_datetime(df['Learner SignUp DateTime']).dt.month
df['SignUp Year'] = pd.to_datetime(df['Learner SignUp DateTime']).dt.year

plt.figure(figsize=(10,4))
sns.countplot(x='SignUp Month', data=df)
plt.title('Monthly Signup Trends')
plt.xlabel('Month')
plt.ylabel('Count')
plt.show()

# 🎯 Engagement Duration Distribution
plt.figure(figsize=(8,4))
sns.histplot(df['Engagement_Duration_Days'], bins=30, kde=True, color='skyblue')
plt.title('Distribution of Engagement Duration')
plt.xlabel('Days')
plt.show()

# 📌 Age vs Status Analysis
plt.figure(figsize=(10,5))
sns.boxplot(x='Status Description', y='Age', data=df)
plt.title('Age Distribution by Status')
plt.show()