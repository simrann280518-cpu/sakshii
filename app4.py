import streamlit as st

st.set_page_config(page_title="Propose Day 💖")

st.title("💖 Happy Propose Day 💖")

st.write("A special message for you ❤️")

# Fixed Name
name = "You"

message = st.selectbox(
    "Choose Message",
    [
        "You are very special to me 💫",
        "You make my days brighter 😊",
        "I feel lucky to know you 🌸"
    ]
)

if st.button("Send Wish"):
    st.success(f"{name}, {message}")
