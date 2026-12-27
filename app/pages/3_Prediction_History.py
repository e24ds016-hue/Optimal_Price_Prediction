
import streamlit as st
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2])
)

from app.header import render_header

render_header()

st.subheader("Your Prediction History")

st.write(
    "Review the predictions generated during "
    "your current application session."
)

history = st.session_state.get(
    "prediction_history", []
)

if not history:

    st.info(
        "No prediction history yet. "
        "Your completed predictions will appear here."
    )

    if st.button(
        "Make Your First Prediction",
        use_container_width=True
    ):
        st.switch_page(
            "pages/1_Predict_Price.py"
        )

else:

    rows = []

    for item in history:

        product = item["product_data"]

        rows.append({
            "Date": item["created_at"],
            "Category": product["product_category"],
            "Brand Tier": product["brand_tier"],
            "Region": product["region"],
            "Unit Cost (USD)": product["unit_cost_usd"],
            "Predicted Price (USD)": item["predicted_price"]
        })

    df = pd.DataFrame(rows)

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Predictions",
        len(df)
    )

    col2.metric(
        "Latest Predicted Price",
        f"${history[0]['predicted_price']:,.2f}"
    )

    st.markdown("### Previous Predictions")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Unit Cost (USD)": st.column_config.NumberColumn(
                format="$%.2f"
            ),
            "Predicted Price (USD)": st.column_config.NumberColumn(
                format="$%.2f"
            )
        }
    )

    st.download_button(
        "Download History (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="optiprice_prediction_history.csv",
        mime="text/csv"
    )

    if st.button(
        "Clear Session History",
        type="secondary"
    ):

        st.session_state["prediction_history"] = []
        st.rerun()

st.caption(
    "Prediction history is currently stored in the "
    "active session. PostgreSQL can be integrated "
    "for permanent storage."
)
