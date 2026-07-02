import streamlit as st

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