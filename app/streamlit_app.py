
import streamlit as st
import sys
from pathlib import Path

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

st.set_page_config(
    page_title="Optimal Price | Home",
    page_icon="💰",
    layout="wide"
)

from app.header import render_header
render_header()

# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #F3F7FA, #E5F1F2);
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
.hero {
    background: linear-gradient(120deg, #10243A, #087E8B);
    padding: 55px 40px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white !important;
    font-size: 48px !important;
}
.hero p {
    color: #E0F5F3;
    font-size: 18px;
}
.info-card {
    background: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #DCE8EC;
    min-height: 175px;
}
.info-card h3 {
    color: #087E8B;
}
.info-card p {
    color: #40566B;
}
</style>
""", unsafe_allow_html=True)

st.divider()

# Hero section
st.markdown("""
<div class="hero">
    <h1>Smart Pricing Starts Here.</h1>
    <p>
        Discover optimal product prices using Machine Learning.
        Make smarter pricing decisions with our Decision Tree
        Regression model.
    </p>
</div>
""", unsafe_allow_html=True)

# Introduction
st.header("Welcome to OptiPrice")
st.write("""
OptiPrice is a Machine Learning based application designed to
predict the optimal selling price of products using product,
market and business-related information.
""")

# Feature cards
st.subheader("What Can You Do?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>💰 Price Prediction</h3>
        <p>Enter product details and get an estimated optimal price.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>🤖 Machine Learning</h3>
        <p>Uses a trained Decision Tree Regression model.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>📊 Smart Decisions</h3>
        <p>Understand product pricing through model predictions.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# How it works
st.header("How It Works")

st.markdown("""
1. **Enter Product Details** – Provide product and market information.
2. **Submit Information** – The application sends your inputs to FastAPI.
3. **Machine Learning Prediction** – The Decision Tree model predicts the price.
4. **View Result** – Get your predicted optimal product price.
""")

st.divider()

# Technology information
st.subheader("Technologies Used")

col1, col2, col3, col4 = st.columns(4)

col1.info("🐍 Python")
col2.info("🌳 Decision Tree")
col3.info("⚡ FastAPI")
col4.info("🎨 Streamlit")

# Footer
st.markdown("""
<div style="text-align:center; padding:25px; color:#526879;">
    <p>OptiPrice | Optimal Price Prediction Using Decision Trees</p>
    <p>Machine Learning Based Product Pricing Application</p>
</div>
""", unsafe_allow_html=True)
