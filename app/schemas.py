
from pydantic import BaseModel
from typing import Literal


class ProductInput(BaseModel):

    # Numerical product features
    unit_cost_usd: float
    msrp_usd: float
    warehouse_depth_units: float
    competitor_price_index: float
    demand_strength_score: float
    brand_strength_score: float
    price_elasticity_index: float
    trend_score: float
    promotion_effectiveness_score: float
    channel_strength_score: float
    monthly_sales_units: float
    inventory_turnover_ratio: float
    return_rate_pct: float
    customer_rating: float
    marketing_spend_usd: float
    supplier_reliability_score: float
    lead_time_days: float
    discount_pct: float
    ecommerce_share_pct: float
    competitor_count: float
    seasonality_index: float
    profit_margin_pct: float
    data_drift_indicator: int

    # Categorical product features
    product_category: Literal[
        "Beauty", "Electronics", "Fashion",
        "Grocery", "Home", "Sports"
    ]

    brand_tier: Literal[
        "Budget", "Luxury", "Mid", "Premium"
    ]

    region: Literal[
        "Central", "East", "North", "South", "West"
    ]

    customer_segment: Literal[
        "Business", "Mass", "Premium", "Value"
    ]

    # Date features
    year: int
    month: int
    day: int
