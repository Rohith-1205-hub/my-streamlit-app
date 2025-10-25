import streamlit as st
import pandas as pd
import numpy as np

st.title("Hello Streamlit 👋")

x = st.slider("Select a number", 0, 100, 50)
st.write(f"You selected: {x}")

chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)
