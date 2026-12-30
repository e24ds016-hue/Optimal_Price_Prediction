

import streamlit as st
import requests
import sys
from pathlib import Path

# Add project root to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2])
)

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/predict"



# Reset function
def reset_form():

    input_keys = [
        "unit_cost",
        "msrp",
        "warehouse_stock",
        "competitor_price",
        "demand_strength",
        "brand_strength",
        "price_elasticity",
        "trend",
        "promotion_effectiveness",
        "channel_strength",
        "monthly_sales",
        "inventory_turnover",
        "return_rate",
        "customer_rating",
        "marketing_spend",
        "supplier_reliability",
        "lead_time",
        "discount",
        "ecommerce_share",
        "competitor_count",
        "seasonality",
        "profit_margin",
        "data_drift",
        "product_category",
        "brand_tier",
        "region",
        "customer_segment",
        "year",
        "month",
        "day"
    ]

    for key in input_keys:
        st.session_state.pop(key, None)

    st.session_state.pop("last_prediction", None)


# Page heading
st.subheader("Enter Your Product Information")

st.write(
    "Complete the fields below to get an estimated "
    "optimal selling price."
)


# Product input form
with st.form("product_form"):

    st.markdown("### 📦 Product Information")

    col1, col2 = st.columns(2)

    with col1:

        unit_cost_usd = st.number_input(
            "Unit Cost (USD)",
            min_value=0.0,
            value=50.0,
            key="unit_cost"
        )

        msrp_usd = st.number_input(
            "MSRP (USD)",
            min_value=0.0,
            value=120.0,
            key="msrp"
        )

        warehouse_depth_units = st.number_input(
            "Warehouse Stock",
            min_value=0.0,
            value=500.0,
            key="warehouse_stock"
        )

        product_category = st.selectbox(
            "Product Category",
            ["Beauty", "Electronics", "Fashion",
             "Grocery", "Home", "Sports"],
            key="product_category"
        )

        brand_tier = st.selectbox(
            "Brand Tier",
            ["Budget", "Luxury", "Mid", "Premium"],
            key="brand_tier"
        )

        region = st.selectbox(
            "Region",
            ["Central", "East", "North", "South", "West"],
            key="region"
        )

        customer_segment = st.selectbox(
            "Customer Segment",
            ["Business", "Mass", "Premium", "Value"],
            key="customer_segment"
        )

    with col2:

        competitor_price_index = st.number_input(
            "Competitor Price Index",
            value=95.0,
            key="competitor_price"
        )

        demand_strength_score = st.number_input(
            "Demand Strength Score",
            value=80.0,
            key="demand_strength"
        )

        brand_strength_score = st.number_input(
            "Brand Strength Score",
            value=75.0,
            key="brand_strength"
        )

        price_elasticity_index = st.number_input(
            "Price Elasticity Index",
            value=1.2,
            key="price_elasticity"
        )

        trend_score = st.number_input(
            "Trend Score",
            value=70.0,
            key="trend"
        )

        promotion_effectiveness_score = st.number_input(
            "Promotion Effectiveness Score",
            value=65.0,
            key="promotion_effectiveness"
        )

        channel_strength_score = st.number_input(
            "Channel Strength Score",
            value=80.0,
            key="channel_strength"
        )

    st.divider()

    st.markdown("### 📊 Sales and Market Information")

    col1, col2 = st.columns(2)

    with col1:

        monthly_sales_units = st.number_input(
            "Monthly Sales Units",
            min_value=0.0,
            value=1200.0,
            key="monthly_sales"
        )

        inventory_turnover_ratio = st.number_input(
            "Inventory Turnover Ratio",
            min_value=0.0,
            value=5.0,
            key="inventory_turnover"
        )

        return_rate_pct = st.number_input(
            "Return Rate (%)",
            min_value=0.0,
            value=5.0,
            key="return_rate"
        )

        customer_rating = st.number_input(
            "Customer Rating",
            min_value=0.0,
            max_value=5.0,
            value=4.2,
            key="customer_rating"
        )

        marketing_spend_usd = st.number_input(
            "Marketing Spend (USD)",
            min_value=0.0,
            value=5000.0,
            key="marketing_spend"
        )

    with col2:

        supplier_reliability_score = st.number_input(
            "Supplier Reliability Score",
            value=90.0,
            key="supplier_reliability"
        )

        lead_time_days = st.number_input(
            "Lead Time (Days)",
            min_value=0.0,
            value=7.0,
            key="lead_time"
        )

        discount_pct = st.number_input(
            "Discount (%)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            key="discount"
        )

        ecommerce_share_pct = st.number_input(
            "E-commerce Share (%)",
            value=60.0,
            key="ecommerce_share"
        )

        competitor_count = st.number_input(
            "Competitor Count",
            min_value=0.0,
            value=8.0,
            key="competitor_count"
        )

    st.divider()

    st.markdown("### 💹 Pricing and Date Information")

    col1, col2 = st.columns(2)

    with col1:

        seasonality_index = st.number_input(
            "Seasonality Index",
            value=1.5,
            key="seasonality"
        )

        profit_margin_pct = st.number_input(
            "Profit Margin (%)",
            value=25.0,
            key="profit_margin"
        )

        data_drift_indicator = st.selectbox(
            "Data Drift Indicator",
            [0, 1],
            key="data_drift"
        )

    with col2:

        year = st.number_input(
            "Year",
            min_value=2000,
            value=2026,
            key="year"
        )

        month = st.number_input(
            "Month",
            min_value=1,
            max_value=12,
            value=12,
            key="month"
        )

        day = st.number_input(
            "Day",
            min_value=1,
            max_value=31,
            value=27,
            key="day"
        )

    submit = st.form_submit_button(
        "🚀 Predict Optimal Price",
        use_container_width=True
    )


# Reset button outside the form
st.button(
    "🔄 Reset",
    use_container_width=True,
    on_click=reset_form
)


# Generate prediction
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

            st.session_state["last_prediction"] = {
                "predicted_price": predicted_price,
                "product_data": product_data
            }

            st.success("Prediction completed successfully!")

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


# Display prediction result on the same page
if "last_prediction" in st.session_state:

    st.divider()

    st.markdown("## 📊 Prediction Analysis Result")

    predicted_price = st.session_state[
        "last_prediction"
    ]["predicted_price"]

    st.html(f"""
    <div style="
        background: linear-gradient(135deg, #087E8B, #3A9298);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-top: 15px;
        margin-bottom: 20px;
    ">
        <p style="
            font-size: 18px;
            margin-bottom: 10px;
        ">
            Predicted Optimal Selling Price
        </p>

        <h1 style="
            font-size: 42px;
            color: white;
            margin: 0;
        ">
            ${predicted_price:,.2f}
        </h1>

        <p style="
            font-size: 14px;
            margin-top: 10px;
        ">
            Decision Tree Regression Prediction
        </p>
    </div>
    """)

    st.info(
        "Your prediction has been saved successfully "
        "in the PostgreSQL database."
    )
