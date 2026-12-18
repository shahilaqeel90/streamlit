
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# LOAD CSV DATASET
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "student_dataset.csv"

@st.cache_data
def load_data():
    if not CSV_FILE.exists():
        st.error(
            f"Dataset not found at: {CSV_FILE}"
        )
        st.stop()

    data = pd.read_csv(CSV_FILE)
    return data

df = load_data()

# --------------------------------
# DATA PROCESSING
# --------------------------------

required_columns = [
    "Student_ID", "Name", "Age", "Gender",
    "Math", "Science", "English", "Attendance"
]

if not all(col in df.columns for col in required_columns):
    st.error("CSV columns do not match the required format.")
    st.stop()

df["Average"] = df[
    ["Math", "Science", "English"]
].mean(axis=1).round(2)

# --------------------------------
# DASHBOARD HEADER
# --------------------------------

st.title("🎓 Student Performance Dashboard")

st.markdown(
    "### Analyze Student Academic Performance and Attendance"
)

st.divider()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("Dashboard Filters")

gender_options = st.sidebar.multiselect(
    "Select Gender",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

name_options = st.sidebar.multiselect(
    "Select Students",
    df["Name"].unique(),
    default=df["Name"].unique()
)

filtered_df = df[
    (df["Gender"].isin(gender_options)) &
    (df["Name"].isin(name_options))
]

# --------------------------------
# KPI CARDS
# --------------------------------

st.subheader("📌 Overall Performance")

col1, col2, col3, col4 = st.columns(4)

total_students = len(filtered_df)

if total_students > 0:

    avg_marks = round(filtered_df["Average"].mean(), 2)

    avg_attendance = round(
        filtered_df["Attendance"].mean(), 2
    )

    highest_marks = round(
        filtered_df["Average"].max(), 2
    )

    col1.metric("Total Students", total_students)
    col2.metric("Average Marks", avg_marks)
    col3.metric("Average Attendance", f"{avg_attendance}%")
    col4.metric("Highest Average", highest_marks)

else:
    col1.metric("Total Students", 0)
    col2.metric("Average Marks", "N/A")
    col3.metric("Average Attendance", "N/A")
    col4.metric("Highest Average", "N/A")

st.divider()

# --------------------------------
# SUBJECT-WISE PERFORMANCE
# --------------------------------

st.subheader("📊 Subject-wise Performance")

if total_students > 0:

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

    fig1.update_layout(
        yaxis_title="Average Marks",
        xaxis_title="Subjects"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # --------------------------------
    # STUDENT PERFORMANCE
    # --------------------------------

    st.subheader("📈 Individual Student Performance")

    fig2 = px.bar(
        filtered_df,
        x="Name",
        y="Average",
        color="Gender",
        text="Average",
        title="Student-wise Average Marks"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # --------------------------------
    # ATTENDANCE ANALYSIS
    # --------------------------------

    st.subheader("📅 Attendance Analysis")

    fig3 = px.bar(
        filtered_df,
        x="Name",
        y="Attendance",
        color="Attendance",
        text="Attendance",
        title="Student Attendance Percentage",
        color_continuous_scale="Blues"
    )

    fig3.update_layout(
        yaxis_title="Attendance (%)"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # --------------------------------
    # MARKS DISTRIBUTION
    # --------------------------------

    st.subheader("📉 Marks Distribution")

    marks_data = filtered_df.melt(
        id_vars=["Name"],
        value_vars=["Math", "Science", "English"],
        var_name="Subject",
        value_name="Marks"
    )

    fig4 = px.box(
        marks_data,
        x="Subject",
        y="Marks",
        color="Subject",
        title="Subject-wise Marks Distribution"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # --------------------------------
    # STUDENT RECORDS
    # --------------------------------

    st.subheader("📋 Student Records")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------
    # DOWNLOAD FILTERED DATA
    # --------------------------------

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Student Report",
        data=csv_data,
        file_name="student_performance_report.csv",
        mime="text/csv"
    )

else:
    st.warning("No student records found. Change the filters.")

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Student Performance Dashboard | "
    "Developed using Python, Pandas, Plotly and Streamlit"
)

