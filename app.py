import pandas as pd
import streamlit as st

st.set_page_config(page_title="DataLens", page_icon="🔍", layout="wide")
st.title("🔍 DataLens")
st.write("Upload a file to explore your data.")

file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])

if file is None:
    st.info("Upload a file to begin.")
    st.stop()

try:
    if file.name.lower().endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)
except Exception as error:
    st.error(f"Could not read this file: {error}")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Rows", f"{len(df):,}")
col2.metric("Columns", len(df.columns))
col3.metric("Missing values", f"{int(df.isna().sum().sum()):,}")

st.subheader("Data preview")
st.dataframe(df.head(100))

st.subheader("Column summary")
summary = pd.DataFrame({
    "Type": df.dtypes.astype(str),
    "Missing": df.isna().sum(),
    "Unique": df.nunique(),
})
st.dataframe(summary)
