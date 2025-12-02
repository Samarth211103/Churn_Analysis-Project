import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("Cleaned_Preprocessed_Dataset_Week1.csv")
df['Learner SignUp DateTime'] = pd.to_datetime(df['Learner SignUp DateTime'])
df['SignUp_Month_Year'] = df['Learner SignUp DateTime'].dt.to_period('M').astype(str)

# 1. Line Chart: Signups per Month
signup_trend = df['SignUp_Month_Year'].value_counts().sort_index()
plt.figure(figsize=(10, 5))
sns.lineplot(x=signup_trend.index, y=signup_trend.values, marker="o")
plt.xticks(rotation=45)
plt.title("Signups Per Month")
plt.xlabel("Month-Year")
plt.ylabel("Number of Signups")
plt.tight_layout()
plt.savefig("line_chart_signups.png")
plt.close()

# 2. Heatmap: Monthly Signup Distribution
signup_heatmap = df[['Learner SignUp DateTime']].copy()
signup_heatmap['Day'] = signup_heatmap['Learner SignUp DateTime'].dt.day
signup_heatmap['Month'] = signup_heatmap['Learner SignUp DateTime'].dt.month
heatmap_data = signup_heatmap.groupby(['Month', 'Day']).size().unstack(fill_value=0)
plt.figure(figsize=(12, 6))
sns.heatmap(heatmap_data, cmap="YlGnBu")
plt.title("Signup Heatmap (Month vs Day)")
plt.xlabel("Day of Month")
plt.ylabel("Month")
plt.tight_layout()
plt.savefig("heatmap_signups.png")
plt.close()

# 3. Bar Chart: Completion Status
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='Status Description', hue='Status Description', order=df['Status Description'].value_counts().index, palette='Set2', legend=False)
plt.title("Completion Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("bar_chart_completion_status.png")
plt.close()

# 4. Box Plot: Engagement Duration
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, y='Engagement_Duration_Days')
plt.title("Engagement Duration Distribution")
plt.ylabel("Days")
plt.tight_layout()
plt.savefig("box_plot_engagement.png")
plt.close()

# 5. Scatter Plot: Signup vs Completion Duration
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Learner SignUp DateTime', y='Engagement_Duration_Days', hue='Status Description')
plt.title("Signup vs Engagement Duration")
plt.xlabel("Signup Date")
plt.ylabel("Engagement Duration (Days)")
plt.tight_layout()
plt.savefig("scatter_plot_signup_completion.png")
plt.close()

# 6. Gender Distribution
plt.figure(figsize=(5, 4))
sns.countplot(data=df, x='Gender', hue='Gender', palette='coolwarm', legend=False)
plt.title("Gender Distribution")
plt.tight_layout()
plt.savefig("demographic_gender.png")
plt.close()

# 7. Country Distribution
top_countries = df['Country'].value_counts().nlargest(8)
plt.figure(figsize=(7, 5))
sns.barplot(x=top_countries.index, y=top_countries.values, hue=top_countries.index, palette='viridis')
plt.title("Top Countries by Participation")
plt.xticks(rotation=45)
plt.ylabel("Number of Users")
plt.tight_layout()
plt.savefig("demographic_country.png")
plt.close()

# 8. Age Distribution
plt.figure(figsize=(6, 4))
sns.histplot(data=df, x='Age', bins=15, kde=True, color='teal')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("demographic_age.png")
plt.close()
