import streamlit as st
import pandas as pd

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="Smart Data Cleaning Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------------------
# Main Title
# ------------------------------
st.title("📊 Smart Data Cleaning & Analysis Dashboard")

# ------------------------------
# Welcome Message
# ------------------------------
st.write("""
Welcome to the **Smart Data Cleaning & Analysis Dashboard**.

This application allows you to:

- 📂 Upload CSV files
- 🧹 Clean datasets
- 📊 Visualize data
- 📈 Analyze statistics
- 💾 Download cleaned datasets

Let's get started by uploading a dataset.
""")
# ------------------------------
# Upload Section
# ------------------------------

st.header("📂 Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("✅ File uploaded successfully!")

    st.subheader("Dataset Preview")

    st.dataframe(df.head())
    # ------------------------------
# Dataset Information
# ------------------------------

st.subheader("📊 Dataset Information")

rows = df.shape[0]
columns = df.shape[1]
missing_values = df.isnull().sum().sum()
duplicate_rows = df.duplicated().sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Rows", rows)

with col2:
    st.metric("Columns", columns)

with col3:
    st.metric("Missing Values", missing_values)

with col4:
    st.metric("Duplicate Rows", duplicate_rows)
    # ------------------------------
# Column Information
# ------------------------------

st.subheader("📋 Column Information")

column_info = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str)
})

st.dataframe(column_info, use_container_width=True)
# ------------------------------
# Missing Value Analysis
# ------------------------------

st.subheader("🧹 Missing Value Analysis")

missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values,
    "Missing Percentage": (
        df.isnull().sum() / len(df) * 100
    ).round(2).values
})

st.dataframe(missing_df, use_container_width=True)
# ------------------------------
# Data Cleaning
# ------------------------------

st.subheader("🧹 Data Cleaning")
if st.button("Remove Duplicate Rows"):

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    removed = before - after

    st.success(f"✅ {removed} duplicate row(s) removed successfully!")

    st.dataframe(df.head())
    option = st.selectbox(
    "Choose a Cleaning Method",
    [
        "Remove Duplicates",
        "Drop Missing Values",
        "Fill Missing Values"
    ]
)

st.write("You selected:", option)