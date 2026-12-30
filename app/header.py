
import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    /* Main application background */
    .stApp {
        background: #E8F0F1;
        color: #263B46;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #DCE7E8;
        border-right: 1px solid #C5D5D7;
    }

    /* Sidebar navigation spacing */
    [data-testid="stSidebarNav"] {
        padding-top: 0px !important;
        margin-top: 0px !important;
    }

    /* Main content spacing */
    .block-container {
        max-width: 1250px;
        padding-top: 120px !important;
        padding-bottom: 3rem;
    }

    /* Fixed common header */
    .sticky-header {
        position: fixed;
        top: 0;
        left: 21rem;
        right: 0;
        height: 95px;
        z-index: 100;
        background: #E8F0F1;
        padding: 10px 25px;
        border-bottom: 1px solid #C5D5D7;
        box-sizing: border-box;

        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    /* Main heading */
    .page-heading {
        color: #087E8B;
        font-size: 27px;
        font-weight: 850;
        letter-spacing: 0.5px;
        margin-bottom: 5px;
    }

    /* Subtitle */
    .page-subheading {
        color: #526B73;
        font-size: 16px;
        font-weight: 750;
        letter-spacing: 2px;
    }

    /* Description */
    .page-description {
        color: #526B73;
        font-size: 14px;
        margin-top: 7px;
    }

    /* Section cards */
    .section-card {
        background: #F8FAFA;
        border: 1px solid #C9DADB;
        border-left: 5px solid #087E8B;
        border-radius: 14px;
        padding: 20px;
        margin: 12px 0;
        box-shadow: 0 3px 10px rgba(16, 36, 58, 0.05);
    }

    /* Buttons */
    div.stButton > button,
    div.stFormSubmitButton > button {
        background: #087E8B;
        color: white;
        border: none;
        border-radius: 9px;
        font-weight: 700;
        min-height: 44px;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover {
        background: #06636D;
        color: white;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: #F8FAFA;
        border: 1px solid #C9DADB;
        border-radius: 12px;
        padding: 16px;
    }

    /* Hide Streamlit top toolbar and Deploy button */
    [data-testid="stHeader"] {
        display: none !important;
    }

    [data-testid="stToolbar"] {
        display: none !important;
    }

    /* Hide Streamlit menu */
    #MainMenu {
        display: none !important;
    }

    /* Hide footer */
    footer {
        display: none !important;
    }

    /* Responsive layout */
    @media (max-width: 768px) {

        .sticky-header {
            left: 0;
            height: 95px;
            padding: 10px 18px;
        }

        .page-heading {
            font-size: 22px;
        }

        .page-subheading {
            font-size: 12px;
        }

        .page-description {
            font-size: 11px;
        }

        .block-container {
            padding-top: 120px !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)


def render_header():

    apply_theme()

    st.html("""
    <div class="sticky-header">

        <div class="page-heading">
            💰 OPTIMAL PRICE PREDICTION
        </div>

        <div class="page-subheading">
            USING DECISION TREE
        </div>

        <div class="page-description">
            Smart pricing recommendations powered by machine learning
        </div>

    </div>
    """)
