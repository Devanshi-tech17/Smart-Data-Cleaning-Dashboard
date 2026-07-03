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

cleaning_option = st.selectbox(
    "Choose Cleaning Operation",
    (
        "Remove Duplicates",
        "Drop Missing Rows",
        "Fill Numeric Missing Values"
    )
)

if st.button("Apply Cleaning"):

    before = len(df)

    if cleaning_option == "Remove Duplicates":
        df = df.drop_duplicates()

    elif cleaning_option == "Drop Missing Rows":
        df = df.dropna()

    elif cleaning_option == "Fill Numeric Missing Values":

        numeric_cols = df.select_dtypes(include="number").columns

        df[numeric_cols] = df[numeric_cols].fillna(
            df[numeric_cols].mean()
        )

    after = len(df)

    removed = before - after

    st.success(f"✅ {cleaning_option} completed successfully!")
    st.subheader("📋 Cleaning Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Rows Before", before)
col2.metric("Rows After", after)
col3.metric("Rows Removed", removed)
st.subheader("📊 Updated Dataset Information")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", df.shape[0])
c2.metric("Columns", df.shape[1])
c3.metric("Missing Values", df.isnull().sum().sum())
c4.metric("Duplicate Rows", df.duplicated().sum())
st.subheader("👀 Final Cleaned Dataset")

st.dataframe(
    df,
    use_container_width=True
)
# st.subheader("📊 Final Dataset Information")

# c1, c2, c3, c4 = st.columns(4)

# c1.metric("Rows", df.shape[0])
# c2.metric("Columns", df.shape[1])
# c3.metric("Missing Values", df.isnull().sum().sum())
# c4.metric("Duplicate Rows", df.duplicated().sum())
st.subheader("👀 Final Cleaned Dataset")

rows = st.slider(
    "Rows to Preview",
    min_value=5,
    max_value=min(100, len(df)),
    value=10,
    step=5
)

st.dataframe(
    df.head(rows),
    use_container_width=True
)
st.subheader("📊 Final Dataset Information")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", df.shape[0])
c2.metric("Columns", df.shape[1])
c3.metric("Missing Values", df.isnull().sum().sum())
c4.metric("Duplicate Rows", df.duplicated().sum())
st.subheader("💾 Download Cleaned Dataset")

csv = df.to_csv(index=False)

st.download_button(
    label="⬇️ Download Cleaned CSV",
    data=csv,
    file_name="cleaned_dataset.csv",
    mime="text/csv"
)