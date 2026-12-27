
import streamlit as st
import requests
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2])
)

from app.header import render_header

render_header()

st.subheader("Enter Your Product Information")

st.write(
    "Complete the fields below to get an estimated "
    "optimal selling price."
)

API_URL = "http://127.0.0.1:8000/predict"


with st.form("product_form"):

    st.markdown("### 📦 Product Information")

    col1, col2 = st.columns(2)

    with col1:

        unit_cost_usd = st.number_input(
            "Unit Cost (USD)",
            min_value=0.0,
            value=50.0
        )

        msrp_usd = st.number_input(
            "MSRP (USD)",
            min_value=0.0,
            value=120.0
        )

        warehouse_depth_units = st.number_input(
            "Warehouse Stock",
            min_value=0.0,
            value=500.0
        )

        product_category = st.selectbox(
            "Product Category",
            ["Beauty", "Electronics", "Fashion",
             "Grocery", "Home", "Sports"]
        )

        brand_tier = st.selectbox(
            "Brand Tier",
            ["Budget", "Luxury", "Mid", "Premium"]
        )

        region = st.selectbox(
            "Region",
            ["Central", "East", "North", "South", "West"]
        )

        customer_segment = st.selectbox(
            "Customer Segment",
            ["Business", "Mass", "Premium", "Value"]
        )

    with col2:

        competitor_price_index = st.number_input(
            "Competitor Price Index",
            value=95.0
        )

        demand_strength_score = st.number_input(
            "Demand Strength Score",
            value=80.0
        )

        brand_strength_score = st.number_input(
            "Brand Strength Score",
            value=75.0
        )

        price_elasticity_index = st.number_input(
            "Price Elasticity Index",
            value=1.2
        )

        trend_score = st.number_input(
            "Trend Score",
            value=70.0
        )

        promotion_effectiveness_score = st.number_input(
            "Promotion Effectiveness Score",
            value=65.0
        )

        channel_strength_score = st.number_input(
            "Channel Strength Score",
            value=80.0
        )

    st.divider()

    st.markdown("### 📊 Sales and Market Information")

    col1, col2 = st.columns(2)

    with col1:

        monthly_sales_units = st.number_input(
            "Monthly Sales Units",
            min_value=0.0,
            value=1200.0
        )

        inventory_turnover_ratio = st.number_input(
            "Inventory Turnover Ratio",
            min_value=0.0,
            value=5.0
        )

        return_rate_pct = st.number_input(
            "Return Rate (%)",
            min_value=0.0,
            value=5.0
        )

        customer_rating = st.number_input(
            "Customer Rating",
            min_value=0.0,
            max_value=5.0,
            value=4.2
        )

        marketing_spend_usd = st.number_input(
            "Marketing Spend (USD)",
            min_value=0.0,
            value=5000.0
        )

    with col2:

        supplier_reliability_score = st.number_input(
            "Supplier Reliability Score",
            value=90.0
        )

        lead_time_days = st.number_input(
            "Lead Time (Days)",
            min_value=0.0,
            value=7.0
        )

        discount_pct = st.number_input(
            "Discount (%)",
            min_value=0.0,
            max_value=100.0,
            value=10.0
        )

        ecommerce_share_pct = st.number_input(
            "E-commerce Share (%)",
            value=60.0
        )

        competitor_count = st.number_input(
            "Competitor Count",
            min_value=0.0,
            value=8.0
        )

    st.divider()

    st.markdown("### 💹 Pricing and Date Information")

    col1, col2 = st.columns(2)

    with col1:

        seasonality_index = st.number_input(
            "Seasonality Index",
            value=1.5
        )

        profit_margin_pct = st.number_input(
            "Profit Margin (%)",
            value=25.0
        )

        data_drift_indicator = st.selectbox(
            "Data Drift Indicator",
            [0, 1]
        )

    with col2:

        year = st.number_input(
            "Year",
            min_value=2000,
            value=2026
        )

        month = st.number_input(
            "Month",
            min_value=1,
            max_value=12,
            value=12
        )

        day = st.number_input(
            "Day",
            min_value=1,
            max_value=31,
            value=27
        )

    submit = st.form_submit_button(
        "🚀 Predict Optimal Price",
        use_container_width=True
    )


# Prediction
if submit:

    product_data = {
        "unit_cost_usd": unit_cost_usd,
        "msrp_usd": msrp_usd,
        "warehouse_depth_units": warehouse_depth_units,
        "competitor_price_index": competitor_price_index,
        "demand_strength_score": demand_strength_score,
        "brand_strength_score": brand_strength_score,
        "price_elasticity_index": price_elasticity_index,
        "trend_score": trend_score,
        "promotion_effectiveness_score": promotion_effectiveness_score,
        "channel_strength_score": channel_strength_score,
        "monthly_sales_units": monthly_sales_units,
        "inventory_turnover_ratio": inventory_turnover_ratio,
        "return_rate_pct": return_rate_pct,
        "customer_rating": customer_rating,
        "marketing_spend_usd": marketing_spend_usd,
        "supplier_reliability_score": supplier_reliability_score,
        "lead_time_days": lead_time_days,
        "discount_pct": discount_pct,
        "ecommerce_share_pct": ecommerce_share_pct,
        "competitor_count": competitor_count,
        "seasonality_index": seasonality_index,
        "profit_margin_pct": profit_margin_pct,
        "data_drift_indicator": data_drift_indicator,
        "product_category": product_category,
        "brand_tier": brand_tier,
        "region": region,
        "customer_segment": customer_segment,
        "year": int(year),
        "month": int(month),
        "day": int(day)
    }

    try:

        with st.spinner(
            "Analyzing product details and predicting price..."
        ):

            response = requests.post(
                API_URL,
                json=product_data,
                timeout=10
            )

        if response.status_code == 200:

            predicted_price = float(
                response.json()["predicted_optimal_price_usd"]
            )

            record = {
                "predicted_price": predicted_price,
                "product_data": product_data,
                "created_at": datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                )
            }

            st.session_state["last_prediction"] = record

            st.session_state.setdefault(
                "prediction_history", []
            ).insert(0, record)

            st.success("Prediction completed successfully!")

            st.switch_page(
                "pages/2_Prediction_Result.py"
            )

        else:

            st.error(
                f"API Error: {response.status_code}"
            )

            try:
                st.json(response.json())
            except ValueError:
                st.write(response.text)

    except requests.exceptions.ConnectionError:

        st.error(
            "Cannot connect to FastAPI. "
            "Please start the backend server."
        )

    except requests.exceptions.Timeout:

        st.error(
            "Request timed out. Please try again."
        )

    except requests.exceptions.RequestException as e:

        st.error(f"Request error: {e}")
