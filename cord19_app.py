import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load data
df = pd.read_csv("metadata.csv")
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

# Year filter
years = st.slider("Select year range", 2010, 2022, (2019, 2021))
filtered = df[(df["year"] >= years[0]) & (df["year"] <= years[1])]

# Publications per year
year_counts = filtered["year"].value_counts().sort_index()
st.bar_chart(year_counts)

# Top Journals
st.write("### Top Journals")
st.write(filtered["journal"].value_counts().head(10))
