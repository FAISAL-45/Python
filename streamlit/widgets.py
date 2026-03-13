import streamlit as st
import pandas as pd
st.title("streamlit text input")

# SLIDER
age=st.slider("select your age: ",1,100,25)
st.write(f"selected age is {age}")

#TEXT INPUT
name=st.text_input("enter your name: ")
if name:
    st.write(f"hello and welcome {name}")

#SELECTBOX
options=['java','python','javascript','sql','c++']
choice=st.selectbox("choose your favorite programming language",options)
st.write(f"yours favorite is {choice}")

# CSV FILEs
data={
    'player':['rohit','virat','dhoni'],
    'jersey':[45,18,7],
    'role':['opener','middle','finisher']
}

df=pd.DataFrame(data)
df.to_csv("sampledata.csv")
st.write(df)

uploaded_file=st.file_uploader("choose a csv file",type="csv")
if uploaded_file is not None:
    df=pd.read_csv(uploaded_file)
    st.write(df)