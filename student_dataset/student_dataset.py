
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("student_dataset.csv")
    return df

df = load_data()

# Dashboard title
st.title("🎓 Student Performance Dashboard")
st.write("Analyze student marks and attendance")

st.divider()

# Calculate average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Sidebar filters
st.sidebar.header("Student Filters")

gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

students = st.sidebar.multiselect(
    "Select Students",
    options=df["Name"].unique(),
    default=df["Name"].unique()
)

filtered_df = df[
    (df["Gender"].isin(gender)) &
    (df["Name"].isin(students))
]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_df))

if len(filtered_df) > 0:
    col2.metric(
        "Average Marks",
        round(filtered_df["Average"].mean(), 2)
    )

    col3.metric(
        "Average Attendance",
        str(round(filtered_df["Attendance"].mean(), 2)) + "%"
    )

    col4.metric(
        "Highest Marks",
        round(filtered_df["Average"].max(), 2)
    )
else:
    col2.metric("Average Marks", "N/A")
    col3.metric("Average Attendance", "N/A")
    col4.metric("Highest Marks", "N/A")

st.divider()

# Subject performance
st.subheader("📊 Subject-wise Average Performance")

if len(filtered_df) > 0:
    subject_data = pd.DataFrame({
        "Subject": ["Math", "Science", "English"],
        "Average Marks": [
            filtered_df["Math"].mean(),
            filtered_df["Science"].mean(),
            filtered_df["English"].mean()
        ]
    })

    fig1 = px.bar(
        subject_data,
        x="Subject",
        y="Average Marks",
        color="Subject",
        text_auto=".2f",
        title="Average Marks by Subject"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Student performance
    st.subheader("📈 Student-wise Performance")

    fig2 = px.bar(
        filtered_df,
        x="Name",
        y="Average",
        color="Gender",
        text_auto=".2f",
        title="Average Marks of Each Student"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Attendance chart
    st.subheader("📅 Student Attendance")

    fig3 = px.bar(
        filtered_df,
        x="Name",
        y="Attendance",
        color="Attendance",
        title="Attendance Percentage"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Student data
    st.subheader("📋 Student Records")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

else:
    st.warning("No students found. Please change your filters.")

st.divider()

st.caption("Student Performance Analysis | Created using Python and Streamlit")
