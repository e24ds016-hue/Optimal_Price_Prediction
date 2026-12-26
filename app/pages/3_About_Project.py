
import streamlit as st

st.set_page_config(
    page_title="OptiPrice | About Project",
    page_icon="📘",
    layout="wide"
)
from app.header import render_header

render_header()

st.title("📘 About the Project")
st.write("Learn about the objectives and purpose of OptiPrice.")

st.divider()

# Project overview
st.header("💡 Project Overview")

st.write("""
OptiPrice is a Machine Learning based application developed to predict
the optimal selling price of products.

It uses product-related, pricing, sales and market information to
generate an estimated optimal price using a trained Decision Tree
Regression model.
""")

# Problem statement
st.header("🎯 Problem Statement")

st.markdown("""
Determining the optimal selling price of a product is challenging because
it depends on several factors, including product cost, market demand,
competitor pricing, brand strength and sales information.

This project aims to develop a Machine Learning model that predicts
optimal product prices based on these factors.
""")

st.divider()

# Objectives
st.header("🚀 Project Objectives")

col1, col2 = st.columns(2)

with col1:
    st.info("""
    **01. Price Prediction**

    Predict suitable product prices using Machine Learning.
    """)

    st.info("""
    **02. Data Analysis**

    Analyze product, sales and market-related information.
    """)

with col2:
    st.info("""
    **03. Model Development**

    Train and evaluate a Decision Tree Regression model.
    """)

    st.info("""
    **04. Application Development**

    Develop a user-friendly interface connected to a prediction API.
    """)

st.divider()

# Proposed solution
st.header("💻 Proposed Solution")

st.write("""
The proposed application accepts product details from the user through
a Streamlit interface. These details are sent to a FastAPI backend,
which processes the input and uses the trained Decision Tree Regression
model to predict the optimal product price.
""")

# Workflow
st.subheader("Application Workflow")

st.markdown("""
1. User enters product information.
2. Streamlit sends the information to FastAPI.
3. FastAPI processes the input features.
4. The trained Decision Tree model predicts the price.
5. The predicted price is displayed to the user.
""")

st.divider()

# Benefits
st.header("✨ Key Benefits")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
    **Faster Prediction**

    Generates price estimates quickly.
    """)

with col2:
    st.success("""
    **Data-Based Insights**

    Uses product and market information.
    """)

with col3:
    st.success("""
    **Easy to Use**

    Provides a simple web interface.
    """)

st.divider()

# Technologies
st.header("🛠️ Technologies Used")

technologies = {
    "Programming Language": "Python",
    "Data Processing": "Pandas, NumPy",
    "Visualization": "Matplotlib, Seaborn",
    "Machine Learning": "Scikit-learn",
    "Backend": "FastAPI",
    "Frontend": "Streamlit",
    "Model Storage": "Pickle"
}

for category, technology in technologies.items():
    st.markdown(f"**{category}:** {technology}")

st.divider()

st.markdown("""
<div style="text-align:center; padding:25px; color:#526879;">
    <h3>OPTIMAL PRICE PREDICTION</h3>
    Optimal Price Prediction Using Decision Trees
    <p>Machine Learning Based Product Pricing Application</p>
</div>
""", unsafe_allow_html=True)