
import streamlit as st
import sys
from pathlib import Path

# Import project modules
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2])
)

from app.header import render_header


# Page heading
render_header()

st.subheader("Your Prediction Result")

# Get the latest prediction
record = st.session_state.get("last_prediction")


if not record:

    st.info(
        "You haven't generated a prediction yet. "
        "Enter product details to get started."
    )

    if st.button(
        "Go to Predict Price",
        use_container_width=True
    ):
        st.switch_page("pages/1_Predict_Price.py")


else:

    product = record["product_data"]
    price = record["predicted_price"]

    # ----------------------------------
    # PREDICTION RESULT CARD
    # ----------------------------------

    st.html(f"""
    <div style="
        background: linear-gradient(120deg, #087E8B, #3A9298);
        padding: 35px;
        border-radius: 18px;
        color: white;
        text-align: center;
        margin: 15px 0 25px 0;
        box-shadow: 0 5px 15px rgba(8,126,139,0.15);
    ">

        <div style="
            font-size: 14px;
            letter-spacing: 2px;
            font-weight: 700;
        ">
            RECOMMENDED PRICE ESTIMATE
        </div>

        <div style="
            font-size: 52px;
            font-weight: 850;
            margin: 15px 0;
        ">
            ${price:,.2f}
        </div>

        <div style="font-size: 16px;">
            Model-estimated optimal selling price
        </div>

    </div>
    """)

    # ----------------------------------
    # PRODUCT DETAILS
    # ----------------------------------

    st.markdown("### 📦 Product Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Unit Cost",
            f"${product['unit_cost_usd']:,.2f}"
        )

    with col2:
        st.metric(
            "MSRP",
            f"${product['msrp_usd']:,.2f}"
        )

    with col3:
        st.metric(
            "Competitor Price Index",
            f"{product['competitor_price_index']:,.2f}"
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric(
            "Product Category",
            product["product_category"]
        )

    with col5:
        st.metric(
            "Brand Tier",
            product["brand_tier"]
        )

    with col6:
        st.metric(
            "Region",
            product["region"]
        )

    st.divider()

    # ----------------------------------
    # ACTION BUTTONS
    # ----------------------------------

    left, right = st.columns(2)

    with left:

        if st.button(
            "＋ Predict Another Product",
            use_container_width=True
        ):
            st.switch_page(
                "pages/1_Predict_Price.py"
            )

    with right:

        csv_data = (
            "predicted_price_usd,created_at,unit_cost_usd,"
            "msrp_usd,category,brand_tier,region\n"
            f"{price},{record['created_at']},"
            f"{product['unit_cost_usd']},"
            f"{product['msrp_usd']},"
            f"{product['product_category']},"
            f"{product['brand_tier']},"
            f"{product['region']}\n"
        )

        st.download_button(
            "⬇ Download Result (CSV)",
            data=csv_data,
            file_name="optiprice_prediction.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.caption(
        "OptiPrice | Optimal Price Prediction Using Decision Tree"
    )

