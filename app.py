import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Employee Attrition Dashboard", layout="wide")
st.title("Employee Attrition Analysis Dashboard")
st.write("Interactive overview of cleaned employee attrition data (`clean_data.csv`).")

df = pd.read_csv("notebooks/clean_data.csv")

# Sidebar filter
selected_cities = st.sidebar.multiselect(
    "Filter by City:",
    options=sorted(df["City"].unique()),
    default=sorted(df["City"].unique())
)
filtered_df = df[df["City"].isin(selected_cities)]

# Display two charts side by side
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Attrition Rate (%) by City")
    city_attr = filtered_df.groupby("City")["LeaveOrNot"].mean() * 100
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    bars = ax1.bar(city_attr.index, city_attr.values, color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    ax1.set_xlabel("City")
    ax1.set_ylabel("Attrition Rate (%)")
    ax1.set_ylim(0, 65)
    for bar in bars:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 1.5, f"{yval:.1f}%", ha="center", fontweight="bold")
    st.pyplot(fig1)

with col2:
    st.subheader("2. Employee Age Distribution")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.hist(filtered_df["Age"], bins=10, color="#1f77b4", edgecolor="white", alpha=0.9)
    ax2.axvline(filtered_df["Age"].median(), color="#ff7f0e", linestyle="--", linewidth=2,
                label=f"Median: {filtered_df['Age'].median():.0f} yrs")
    ax2.set_xlabel("Age (Years)")
    ax2.set_ylabel("Number of Employees")
    ax2.legend()
    st.pyplot(fig2)
