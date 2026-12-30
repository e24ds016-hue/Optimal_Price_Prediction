
import streamlit as st
import sys
from pathlib import Path
import pandas as pd
import requests

# Project path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[2])
)

API_URL = "http://127.0.0.1:8000/history"

st.subheader("Your Prediction History")

st.write(
    "Review, search and filter all your previous product price predictions."
)

try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    history = response.json()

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
                "pages/1_Prediction_Analysis.py"
            )

    else:

        # Convert history into DataFrame
        df = pd.DataFrame(history)

        # Convert date into datetime
        df["created_at"] = pd.to_datetime(
            df["created_at"],
            errors="coerce",
            utc=True
        )

        # Convert to Indian Standard Time
        df["created_at"] = df["created_at"].dt.tz_convert(
            "Asia/Kolkata"
        )

        # Sort newest predictions first
        df = df.sort_values(
            by="created_at",
            ascending=False
        ).reset_index(drop=True)

        # ---------------------------------
        # SUMMARY METRICS
        # ---------------------------------

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Predictions",
            len(df)
        )

        col2.metric(
            "Latest Predicted Price",
            f"${float(df.iloc[0]['predicted_price_usd']):,.2f}"
        )

        st.divider()

        # ---------------------------------
        # SEARCH AND FILTER SECTION
        # ---------------------------------

        st.markdown("### 🔎 Search and Filter Predictions")

        search = st.text_input(
            "Search predictions",
            placeholder="Search by ID, category, region or brand tier..."
        )

        filter_col1, filter_col2, filter_col3 = st.columns(3)

        with filter_col1:
            category_filter = st.selectbox(
                "Product Category",
                ["All Categories"] + sorted(
                    df["product_category"].dropna().unique().tolist()
                )
            )

        with filter_col2:
            region_filter = st.selectbox(
                "Region",
                ["All Regions"] + sorted(
                    df["region"].dropna().unique().tolist()
                )
            )

        with filter_col3:
            brand_filter = st.selectbox(
                "Brand Tier",
                ["All Brand Tiers"] + sorted(
                    df["brand_tier"].dropna().unique().tolist()
                )
            )

        sort_option = st.selectbox(
            "Sort Predictions By",
            [
                "Newest First",
                "Oldest First",
                "Highest Predicted Price",
                "Lowest Predicted Price"
            ]
        )

        if st.button("Clear Filters", use_container_width=True):
            st.session_state["history_search"] = ""
            st.session_state["history_category"] = "All Categories"
            st.session_state["history_region"] = "All Regions"
            st.session_state["history_brand"] = "All Brand Tiers"
            st.session_state["history_sort"] = "Newest First"
            st.rerun()

        # ---------------------------------
        # APPLY FILTERS
        # ---------------------------------

        filtered_df = df.copy()

        # Search
        if search.strip():

            search_value = search.strip().lower()

            search_columns = [
                "id",
                "product_category",
                "region",
                "brand_tier"
            ]

            search_mask = pd.Series(
                False,
                index=filtered_df.index
            )

            for column in search_columns:
                search_mask |= (
                    filtered_df[column]
                    .fillna("")
                    .astype(str)
                    .str.lower()
                    .str.contains(search_value, regex=False)
                )

            filtered_df = filtered_df[search_mask]

        # Category filter
        if category_filter != "All Categories":
            filtered_df = filtered_df[
                filtered_df["product_category"] == category_filter
            ]

        # Region filter
        if region_filter != "All Regions":
            filtered_df = filtered_df[
                filtered_df["region"] == region_filter
            ]

        # Brand filter
        if brand_filter != "All Brand Tiers":
            filtered_df = filtered_df[
                filtered_df["brand_tier"] == brand_filter
            ]

        # Sorting
        if sort_option == "Newest First":
            filtered_df = filtered_df.sort_values(
                "created_at",
                ascending=False
            )

        elif sort_option == "Oldest First":
            filtered_df = filtered_df.sort_values(
                "created_at",
                ascending=True
            )

        elif sort_option == "Highest Predicted Price":
            filtered_df = filtered_df.sort_values(
                "predicted_price_usd",
                ascending=False
            )

        elif sort_option == "Lowest Predicted Price":
            filtered_df = filtered_df.sort_values(
                "predicted_price_usd",
                ascending=True
            )

        # ---------------------------------
        # DISPLAY FILTERED RESULTS
        # ---------------------------------

        st.divider()

        st.markdown("### 📊 Previous Predictions")

        st.caption(
            f"Showing {len(filtered_df)} of {len(df)} predictions"
        )

        if filtered_df.empty:

            st.warning(
                "No predictions match your search or filter criteria."
            )

        else:

            # Create display DataFrame
            display_df = filtered_df.rename(columns={
                "id": "ID",
                "product_category": "Category",
                "region": "Region",
                "unit_cost_usd": "Unit Cost (USD)",
                "msrp_usd": "MSRP (USD)",
                "brand_tier": "Brand Tier",
                "predicted_price_usd": "Predicted Price (USD)",
                "created_at": "Prediction Date & Time"
            })

            # Format date and time
            display_df["Prediction Date & Time"] = (
                display_df["Prediction Date & Time"]
                .dt.strftime("%d-%m-%Y %H:%M:%S")
            )

            # Required column order
            display_df = display_df[
                [
                    "ID",
                    "Category",
                    "Region",
                    "Unit Cost (USD)",
                    "MSRP (USD)",
                    "Brand Tier",
                    "Predicted Price (USD)",
                    "Prediction Date & Time"
                ]
            ]

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "ID": st.column_config.NumberColumn(
                        "ID",
                        format="%d"
                    ),
                    "Unit Cost (USD)": st.column_config.NumberColumn(
                        "Unit Cost (USD)",
                        format="$%.2f"
                    ),
                    "MSRP (USD)": st.column_config.NumberColumn(
                        "MSRP (USD)",
                        format="$%.2f"
                    ),
                    "Predicted Price (USD)": st.column_config.NumberColumn(
                        "Predicted Price (USD)",
                        format="$%.2f"
                    )
                }
            )

            # ---------------------------------
            # DOWNLOAD FILTERED HISTORY
            # ---------------------------------

            st.download_button(
                "📥 Download History (CSV)",
                data=display_df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="optiprice_prediction_history.csv",
                mime="text/csv"
            )

except requests.exceptions.RequestException:

    st.error(
        "Unable to retrieve prediction history. "
        "Please check whether the FastAPI backend is running."
    )

except (ValueError, KeyError, TypeError) as e:

    st.error(
        f"Unable to process prediction history: {e}"
    )

st.caption(
    "Prediction history is permanently stored in PostgreSQL "
    "and retrieved through the FastAPI backend."
)
