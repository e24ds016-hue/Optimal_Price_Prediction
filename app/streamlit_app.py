
import streamlit as st
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

st.set_page_config(
    page_title="OptiPrice | Home",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

from app.header import render_header


def home_page():

    # Display common heading and theme
    render_header()

    # Welcome section
    st.html("""
    <div style="
        background: linear-gradient(120deg, #087E8B, #3A9298);
        padding: 40px;
        border-radius: 18px;
        color: white;
        margin: 15px 0 25px 0;
    ">

        <div style="
            font-size: 13px;
            letter-spacing: 2px;
            font-weight: 700;
        ">
            WELCOME TO OPTIPRICE
        </div>

        <div style="
            font-size: 36px;
            font-weight: 800;
            margin: 15px 0;
        ">
            Make Smarter Pricing Decisions
        </div>

        <div style="font-size: 17px;">
            Estimate the optimal selling price of your products
            using machine learning.
        </div>

    </div>
    """)

    # Project introduction
    st.subheader("A Simpler Way to Estimate Product Prices")

    st.write(
        "OptiPrice helps retailers and business users "
        "estimate suitable product selling prices using "
        "product, cost, demand and market information."
    )

    # Feature cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.html("""
        <div style="
            background: #FFFFFF;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #C8D8D8;
            min-height: 130px;
        ">
            <h3 style="color: #087E8B;">📦 Product Details</h3>
            <p>Enter your product and market information.</p>
        </div>
        """)

    with col2:
        st.html("""
        <div style="
            background: #FFFFFF;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #C8D8D8;
            min-height: 130px;
        ">
            <h3 style="color: #087E8B;">🌳 Machine Learning</h3>
            <p>Get a price estimate using the Decision Tree model.</p>
        </div>
        """)

    with col3:
        st.html("""
        <div style="
            background: #FFFFFF;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #C8D8D8;
            min-height: 130px;
        ">
            <h3 style="color: #087E8B;">📊 Prediction Results</h3>
            <p>View and review your predicted product prices.</p>
        </div>
        """)

    # How it works section
    st.subheader("How It Works")

    steps = st.columns(4)

    labels = [
        "Enter Details",
        "Submit Form",
        "Get Prediction",
        "Review Result"
    ]

    for i, column in enumerate(steps):

        with column:
            st.html(f"""
            <div style="
                background: #FFFFFF;
                padding: 20px;
                border-radius: 12px;
                border: 1px solid #C8D8D8;
                text-align: center;
                min-height: 110px;
            ">
                <h2 style="color: #087E8B;">0{i+1}</h2>
                <p>{labels[i]}</p>
            </div>
            """)

    st.write("")

    # Navigate to prediction page
    if st.button(
        "Start Price Prediction →",
        use_container_width=True
    ):
        st.switch_page("pages/1_Predict_Price.py")

    # Footer
    st.caption(
        "OptiPrice | Optimal Price Prediction Using Decision Tree"
    )


# SIDEBAR PROJECT TITLE

st.sidebar.html("""
<div style="
    text-align: center;
    padding: 15px 5px;
    color: #087E8B;
">
    <h3 style="margin-top: 5px;">
        💰 OPTIMAL PRICE PREDICTION
    </h3>

    <p style="
        font-size: 12px;
        font-weight: 600;
        color: #526B73;
        line-height: 1.6;
    ">
        OPTIMAL PRICE PREDICTION
        <br>
        USING DECISION TREE
    </p>
</div>
""")


st.sidebar.divider()

# ---------------------------------
# PAGE NAVIGATION
# ---------------------------------

home = st.Page(
    home_page,
    title="Home",
    icon="🏠",
    default=True
)

predict = st.Page(
    "pages/1_Predict_Price.py",
    title="Predict Price",
    icon="💰"
)

result = st.Page(
    "pages/2_Prediction_Result.py",
    title="Prediction Result",
    icon="📊"
)

history = st.Page(
    "pages/3_Prediction_History.py",
    title="Prediction History",
    icon="🕘"
)


# Display navigation menu
pg = st.navigation(
    [home, predict, result, history]
)

pg.run()
