import streamlit as st
import pandas as pd
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Credit Card Application",
    page_icon="💳",
    layout="wide"
)

# Custom CSS for nice UI
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #1e3c72, #2a5298);
        color: white;
    }
    .stButton>button {
        background-color: #ff9800;
        color: white;
        border-radius: 10px;
        height: 50px;
        width: 100%;
        font-size: 18px;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.title("💳 Get Pre-Approved Credit Card in 24 Hours")
st.write("### Enjoy 5% Cashback • Free Airport Lounge • Instant Approval")

st.markdown("---")

# Layout Columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("Why Choose This Card?")
    st.write("✔ Up to AED 1000 Cashback")
    st.write("✔ Free Airport Lounge Access")
    st.write("✔ No Annual Fee")
    st.write("✔ 24 Hour Approval")

with col2:
    st.subheader("Apply Now")

    name = st.text_input("Full Name")
    phone = st.text_input("Mobile Number")
    salary = st.selectbox("Salary Range", 
                          ["Select", "AED 5,000 - 8,000", 
                           "AED 8,000 - 15,000", 
                           "AED 15,000+"])
    company = st.text_input("Company Name")

    if st.button("Submit Application"):

        if name and phone and salary != "Select":
            data = {
                "Name": name,
                "Phone": phone,
                "Salary": salary,
                "Company": company,
                "Time": datetime.now()
            }

            df = pd.DataFrame([data])
            df.to_csv("leads.csv", mode='a', header=False, index=False)

            st.success("✅ Application Submitted Successfully!")
        else:
            st.error("Please fill all required fields.")

st.markdown("---")
st.caption("© 2026 Credit Card Lead Generation | Powered by Your Company")
