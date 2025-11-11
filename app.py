import streamlit as st

st.title("santosh IT Interactive App")

name = st.text_input("Your Name:")
rating = st.slider("Rate us (1 to 5 ⭐)", 1, 5)
feedback = st.text_area("Any feedback:")

if st.button("Submit"):
    st.success(f"Thanks {name} for rating us {rating} ⭐")
    st.write("Your feedback:")
    st.info(feedback)
