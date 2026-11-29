
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Employee Workforce Analytics",
    page_icon=None,
    layout="wide"
)

st.title("Employee Workforce Segmentation Dashboard")
st.write("Interactive analysis of employee workforce clusters")

@st.cache_data
def load_data():
    return pd.read_csv("dashboard/employee_segmentation_data.csv")

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

clusters = sorted(df["KMeans_Cluster"].unique())

selected_clusters = st.sidebar.multiselect(
    "Select Workforce Clusters",
    clusters,
    default=clusters
)

filtered_df = df[
    df["KMeans_Cluster"].isin(selected_clusters)
]

# Key metrics
total_employees = len(filtered_df)
attrition_count = (filtered_df["Attrition"] == "Yes").sum()
attrition_rate = (
    attrition_count / total_employees * 100
    if total_employees else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", total_employees)
col2.metric("Employees with Attrition", attrition_count)
col3.metric("Attrition Rate", f"{attrition_rate:.2f}%")

st.divider()

# Cluster distribution
st.subheader("Employee Distribution Across Clusters")

cluster_counts = (
    filtered_df["KMeans_Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

cluster_counts.columns = ["Cluster", "Employees"]

fig1 = px.bar(
    cluster_counts,
    x="Cluster",
    y="Employees",
    color="Cluster",
    title="Employee Count by Cluster"
)

st.plotly_chart(fig1, use_container_width=True)

# Attrition analysis
st.subheader("Attrition Rate by Cluster")

attrition_data = (
    filtered_df.assign(
        Attrition_Flag=(filtered_df["Attrition"] == "Yes").astype(int)
    )
    .groupby("KMeans_Cluster")["Attrition_Flag"]
    .mean()
    .mul(100)
    .reset_index()
)

attrition_data.columns = ["Cluster", "Attrition Rate"]

fig2 = px.bar(
    attrition_data,
    x="Cluster",
    y="Attrition Rate",
    color="Cluster",
    title="Attrition Percentage by Cluster"
)

st.plotly_chart(fig2, use_container_width=True)

# Department analysis
st.subheader("Department Distribution")

department_data = (
    filtered_df.groupby(["KMeans_Cluster", "Department"])
    .size()
    .reset_index(name="Employees")
)

fig3 = px.bar(
    department_data,
    x="KMeans_Cluster",
    y="Employees",
    color="Department",
    barmode="stack",
    title="Department Composition by Cluster"
)

st.plotly_chart(fig3, use_container_width=True)

# Performance analysis
st.subheader("Performance Rating by Cluster")

performance_data = (
    filtered_df.groupby(
        ["KMeans_Cluster", "PerformanceRating"]
    )
    .size()
    .reset_index(name="Employees")
)

fig4 = px.bar(
    performance_data,
    x="KMeans_Cluster",
    y="Employees",
    color="PerformanceRating",
    barmode="group",
    title="Performance Rating Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

# PCA visualization
st.subheader("PCA Workforce Segmentation")

fig5 = px.scatter(
    filtered_df,
    x="PC1",
    y="PC2",
    color="KMeans_Cluster",
    hover_data=["Department", "JobRole", "Attrition"],
    title="Employee Clusters in Two-Dimensional PCA Space"
)

st.plotly_chart(fig5, use_container_width=True)

# Employee data
st.subheader("Employee Segmentation Records")

st.dataframe(filtered_df, use_container_width=True)

st.download_button(
    "Download Filtered Employee Data",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="employee_segmentation_data.csv",
    mime="text/csv"
)
