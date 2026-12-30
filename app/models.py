from sqlalchemy import Column, Integer, String, Numeric, DateTime
from sqlalchemy.sql import func

from app.database import Base


class PredictionHistory(Base):

    __tablename__ = "prediction_history"

    id = Column(Integer, primary_key=True, index=True)

    unit_cost_usd = Column(Numeric(10, 2))

    msrp_usd = Column(Numeric(10, 2))

    product_category = Column(String(50))

    brand_tier = Column(String(50))

    region = Column(String(50))

    predicted_price_usd = Column(Numeric(10, 2))

    created_at = Column(DateTime, server_default=func.now())