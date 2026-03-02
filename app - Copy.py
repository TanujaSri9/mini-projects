import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Online Engagement Dashboard", layout="wide")

st.title("📊 Online Course Engagement Dashboard")

# Load data
df = pd.read_csv("data/online_course_data.csv")

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("Filter Options")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

completion_filter = st.sidebar.multiselect(
    "Completion Status",
    options=df["Completed"].unique(),
    default=df["Completed"].unique()
)

age_filter = st.sidebar.slider(
    "Select Age Range",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (int(df["Age"].min()), int(df["Age"].max()))
)

# Apply Filters
filtered_df = df[
    (df["Gender"].isin(gender_filter)) &
    (df["Completed"].isin(completion_filter)) &
    (df["Age"].between(age_filter[0], age_filter[1]))
]

# ---------------------------
# KPI Section
# ---------------------------
st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_df))
col2.metric("Avg Final Score", round(filtered_df["Final_Score"].mean(), 2))
col3.metric("Avg Watch Hours", round(filtered_df["Course_Hours_Watched"].mean(), 2))
col4.metric("Completion Rate (%)",
            round((filtered_df["Completed"] == "Yes").mean() * 100, 2))

# ---------------------------
# Charts
# ---------------------------
st.subheader("Watch Hours vs Final Score")

fig1, ax1 = plt.subplots()
sns.scatterplot(
    x="Course_Hours_Watched",
    y="Final_Score",
    hue="Completed",
    data=filtered_df,
    ax=ax1
)
st.pyplot(fig1)

st.subheader("Correlation Heatmap")

fig2, ax2 = plt.subplots(figsize=(8, 5))
sns.heatmap(filtered_df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm",
            ax=ax2)
st.pyplot(fig2)

# ---------------------------
# Student Search
# ---------------------------
st.subheader("Search Student by ID")

student_id = st.number_input("Enter Student ID", min_value=1, max_value=1000)

student_data = df[df["Student_ID"] == student_id]

if not student_data.empty:
    st.write(student_data)
else:
    st.write("No student found")

# ---------------------------
# Download Option
# ---------------------------
st.subheader("Download Filtered Data")

csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(
    "Download CSV",
    csv,
    "filtered_students.csv",
    "text/csv"
)