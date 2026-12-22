

from pydantic import BaseModel, Field
from typing import Literal


class ProductInput(BaseModel):

    # Numerical product features
    unit_cost_usd: float = Field(ge=0)
    msrp_usd: float = Field(ge=0)
    warehouse_depth_units: float = Field(ge=0)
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
    customer_rating: float = Field(ge=0, le=5)
    marketing_spend_usd: float
    supplier_reliability_score: float
    lead_time_days: float = Field(ge=0)
    discount_pct: float = Field(ge=0, le=100)
    ecommerce_share_pct: float
    competitor_count: float = Field(ge=0)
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
    year: int = Field(ge=2000)
    month: int = Field(ge=1, le=12)
    day: int = Field(ge=1, le=31)
