import streamlit as st
#Title
st.title("Hello Streamlit")

#Text
st.text("Wellcome to my first streamlit app")

#Button
if st.button("Click Me!"):
    st.success("You Clicked the Button")