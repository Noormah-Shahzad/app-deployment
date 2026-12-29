import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Blum Fast Food",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Blum Fast Food")

choice = st.sidebar.selectbox(
    "Choose Application",
    ["Customer", "Owner"]
)

if choice == "Customer":
    file = "blum-customer.html"
else:
    file = "blum-owner.html"

with open(file, encoding="utf-8") as f:
    html = f.read()

components.html(html, height=1000, scrolling=True)
