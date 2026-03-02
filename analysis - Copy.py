import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/online_course_data.csv")

print("\nFirst 5 Records:\n")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nSummary Statistics:\n")
print(df.describe())

print("\nCompletion Count:\n")
print(df["Completed"].value_counts())

# ---------------------------
# Visualization 1: Completion Distribution
# ---------------------------
plt.figure()
df["Completed"].value_counts().plot(kind="bar")
plt.title("Course Completion Distribution")
plt.xlabel("Completed")
plt.ylabel("Number of Students")
plt.savefig("completion_distribution.png")
plt.show()

# ---------------------------
# Visualization 2: Watch Hours vs Final Score
# ---------------------------
plt.figure()
sns.scatterplot(x="Course_Hours_Watched", y="Final_Score", data=df)
plt.title("Watch Hours vs Final Score")
plt.savefig("watch_vs_score.png")
plt.show()

# ---------------------------
# Visualization 3: Correlation Heatmap
# ---------------------------
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAnalysis Completed Successfully!")