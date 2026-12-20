import streamlit as st
import pandas as pd

df=pd.read_csv("Employ.csv",index_col=None)

st.title("Welcome to my Page")

name=st.text_input("Enter your name")

age=st.slider('Select age',0,100,25)

if name:
    st.write(f'Hello {name}')
    st.write(f"{name}'s age is:{age}")
    st.write(df)