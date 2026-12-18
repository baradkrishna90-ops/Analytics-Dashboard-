import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")
st.title("🎓 Student Academic Performance & Attendance Dashboard")

CSV_FILENAME = "StudentPerformanceFactors.csv"
USER = "baradkrishna90-ops"
REPO = "Analytics-Dashboard-"
DOMAIN = "raw." + "githubusercontent.com"
GITHUB_RAW_URL = f"https://"raw." + "githubusercontent.com"/baradkrishna90-ops/Analytics-Dashboard-/main/StudentPerformanceFactors.csv"



@st.cache_data
def load_data(source):
    df = pd.read_csv(source)
    for col in ["Teacher_Quality", "Parental_Education_Level", "Distance_from_Home"]:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")
    return df

if os.path.exists(CSV_FILENAME)
    df = load_data(CSV_FILENAME)
else:
    try:
        df = load_data(GITHUB_RAW_URL)
    except Exception:
        uploaded = st.file_uploader(f"Upload {CSV_FILENAME}", type=["csv"])
        if uploaded is None:
            st.stop()
        df = load_data(uploaded)

st.sidebar.header("Filter Students")
school_filter = st.sidebar.multiselect(
    "School Type",
    options=df["School_Type"].unique(),
    default=df["School_Type"].unique()
)
involvement_filter = st.sidebar.multiselect(
    "Parental Involvement",
    options=df["Parental_Involvement"].unique(),
    default=df["Parental_Involvement"].unique()
)
internet_filter = st.sidebar.multiselect(
    "Internet Access",
    options=df["Internet_Access"].unique(),
    default=df["Internet_Access"].unique()
)

filtered_df = df[
    (df["School_Type"].isin(school_filter)) &
    (df["Parental_Involvement"].isin(involvement_filter)) &
    (df["Internet_Access"].isin(internet_filter))
]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Students", f"{len(filtered_df):,}")
c2.metric("Avg Exam Score", f"{filtered_df['Exam_Score'].mean():.1f}")
c3.metric("Avg Attendance", f"{filtered_df['Attendance'].mean():.1f}%")
c4.metric("Avg Study Hours/Wk", f"{filtered_df['Hours_Studied'].mean():.1f} hrs")

st.divider()

col1, col2 = st.columns(2)
with col1:
    fig_scatter = px.scatter(
        filtered_df,
        x="Hours_Studied",
        y="Exam_Score",
        color="Motivation_Level",
        opacity=0.6,
        title="Study Hours vs. Exam Score by Motivation Level"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with col2:
    avg_by_res = filtered_df.groupby("Access_to_Resources", as_index=False)["Exam_Score"].mean()
    fig_bar = px.bar(
        avg_by_res,
        x="Access_to_Resources",
        y="Exam_Score",
        color="Access_to_Resources",
        title="Average Exam Score by Access to Resources",
        text_auto=".1f"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    fig_att = px.scatter(
        filtered_df,
        x="Attendance",
        y="Exam_Score",
        color="School_Type",
        opacity=0.5,
        title="Attendance % vs. Exam Score"
    )
    st.plotly_chart(fig_att, use_container_width=True)

with col4:
    fig_box = px.box(
        filtered_df,
        x="Parental_Education_Level",
        y="Exam_Score",
        color="Parental_Education_Level",
        title="Score Distribution by Parental Education Level"
    )
    st.plotly_chart(fig_box, use_container_width=True)

with st.expander("View Filtered Student Data"):
    st.dataframe(filtered_df, use_container_width=True)
