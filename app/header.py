
import streamlit as st

def render_header():

    # Add space below the Streamlit toolbar
    st.markdown(
        "<div style='height: 80px;'></div>",
        unsafe_allow_html=True
    )

    st.markdown("""
        <style>
        .main-heading {
            font-size: 36px;
            font-weight: 900;
            color: #10243A;
            letter-spacing: 1px;
            margin-top: 10px;
            margin-bottom: 15px;
            line-height: 1.4;
        }
        </style>

        <div class="main-heading">
            OPTIMAL PRICE PREDICTION
        </div>
        """, unsafe_allow_html=True)

    st.divider()
