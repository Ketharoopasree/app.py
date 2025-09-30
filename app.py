import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Simple App", layout="centered")
st.title("🚀 My Streamlit App")

# User input
name = st.text_input("Enter your name", "John Doe")
number = st.slider("Pick a number", 1, 100, 50)

# Display
st.write(f"Hello {name}! Your number is {number}")

# Sample chart
data = pd.DataFrame({
    'x': np.arange(1, 101),
    'y': np.random.randn(100).cumsum()
})
st.line_chart(data, x='x', y='y')
