
import streamlit as st


def apply_theme():

    st.markdown("""
<style>
.stApp {
    background: #E8F0F1;
    color: #263B46;
}

[data-testid="stSidebar"] {
    background: #DCE7E8;
    border-right: 1px solid #C5D5D7;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.page-heading {
    color: #087E8B;
    font-size: 34px;
    font-weight: 850;
    letter-spacing: 0.5px;
    margin-bottom: 5px;
}

.page-subheading {
    color: #526B73;
    font-size: 16px;
    font-weight: 750;
    letter-spacing: 2px;
}

.page-description {
    color: #526B73;
    font-size: 15px;
    margin-top: 10px;
}

.section-card {
    background: #F8FAFA;
    border: 1px solid #C9DADB;
    border-left: 5px solid #087E8B;
    border-radius: 14px;
    padding: 20px;
    margin: 12px 0;
    box-shadow: 0 3px 10px rgba(16,36,58,0.05);
}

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

div[data-testid="stMetric"] {
    background: #F8FAFA;
    border: 1px solid #C9DADB;
    border-radius: 12px;
    padding: 16px;
}

</style>
""", unsafe_allow_html=True)


def render_header():

    apply_theme()

    st.markdown(
        '<div class="page-heading">OPTIMAL PRICE PREDICTION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subheading">USING DECISION TREE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-description">'
        'Smart pricing recommendations powered by machine learning'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

