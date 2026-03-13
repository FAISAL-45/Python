import streamlit as st
import numpy as np
import pandas as pd

#TITLE
st.title("welcome to streamlit")

#DISPLAY SIMPLE TEXT
st.write("this is a simple text")

# CREATE A DATAFRAME
df=pd.DataFrame({
    'first-column':[1,2,3,4],
    'second-column':[5,6,7,8]
})

# DISPLAY THE DATAFRAME
st.write("here is the dataframe")
st.write(df)

# CREATE A LINE CHART
chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=['a','b','c']
)
st.line_chart(chart_data)