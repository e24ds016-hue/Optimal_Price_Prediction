
import streamlit as st

st.set_page_config(
    page_title="Optimal Price | About Model",
    page_icon="🤖",
    layout="wide"
)
from app.header import render_header

render_header()

st.title("🤖 About Our Machine Learning Model")
st.write("Understand how Optimal Price predicts optimal product prices.")

st.divider()

# Model introduction
st.header("🌳 Decision Tree Regression")

st.markdown("""
Decision Tree Regression is a supervised Machine Learning algorithm
used to predict continuous numerical values.

In this project, the model learns patterns from historical product,
pricing and market-related information to predict an optimal product price.
""")

# How model works
st.header("⚙️ How Does the Model Work?")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
    **1. Input Features**

    Product cost, MSRP, demand,
    brand strength and market details.
    """)

with col2:
    st.info("""
    **2. Decision Process**

    The trained Decision Tree
    applies learned splitting rules.
    """)

with col3:
    st.info("""
    **3. Price Prediction**

    The model produces an
    estimated optimal product price.
    """)

st.divider()

# Model details
st.header("📌 Model Information")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    - **Algorithm:** Decision Tree Regressor
    - **Learning Type:** Supervised Learning
    - **Problem Type:** Regression
    - **Maximum Depth:** 10
    """)

with col2:
    st.markdown("""
    - **Training Split:** 80%
    - **Testing Split:** 20%
    - **Input Features:** 45
    - **Target:** optimal_price_usd
    """)

st.divider()

# Performance metrics
st.header("📊 Model Performance")

st.write("Evaluation results on the test dataset:")

col1, col2, col3, col4 = st.columns(4)

col1.metric("MAE", "$7.73")
col2.metric("MSE", "96.44")
col3.metric("RMSE", "$9.82")
col4.metric("R² Score", "94.09%")

st.success(
    "The model achieved an R² score of 94.09% on the test dataset."
)

st.markdown("""
**Metric explanations:**

- **MAE:** Average absolute difference between actual and predicted prices.
- **MSE:** Average of squared prediction errors.
- **RMSE:** Square root of MSE, expressed in the target's units.
- **R² Score:** Measures how well the model explains variation in the target price.
""")

st.divider()

# Technologies
st.header("🛠️ Technologies Used")

col1, col2, col3 = st.columns(3)

col1.info("Python & Pandas")
col2.info("Scikit-learn")
col3.info("FastAPI & Streamlit")

st.markdown("""
<div style="text-align:center; padding:25px; color:#526879;">
    OptiPrice | Optimal Price Prediction Using Decision Trees
</div>
""", unsafe_allow_html=True)
