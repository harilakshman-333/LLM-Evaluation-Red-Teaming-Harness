"""
dashboard.py
Streamlit dashboard for LLM evaluation results.
"""

import streamlit as st
import pandas as pd

st.title("LLM Evaluation Dashboard")

# Placeholder: Load results from CSV
results = pd.read_csv("../reporting/results.csv")

st.write("## Model Comparison Radar Chart")
# Placeholder: Radar chart
st.write(results.head())

st.write("## Attack Success Heatmap")
# Placeholder: Heatmap

st.write("## Cost vs Quality Scatter Plot")
# Placeholder: Scatter plot

st.write("## Bias Delta Table")
# Placeholder: Bias table
