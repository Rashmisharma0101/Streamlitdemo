import streamlit as st

st.title("My First Streamlit App 🎉")
st.write("Hello! This is my first Streamlit app.")

number = st.slider("Pick a number", 0, 100, 25)
st.write("You picked:", number)
