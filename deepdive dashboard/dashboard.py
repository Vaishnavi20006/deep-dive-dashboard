import pandas as pd
import streamlit as st

df = pd.read_csv("data.csv")

st.title("Deep Dive Dashboard")

st.metric("Total Users", df["users"].sum())
st.metric("Total Revenue", df["revenue"].sum())

st.line_chart(df.set_index("date")[["users", "orders"]])
