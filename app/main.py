
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.schemas import ProductInput
from app.service import predict_price
from app.database import engine, Base, SessionLocal
from app.models import PredictionHistory


# Initialize database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Optimal Price Prediction API",
    description="API for predicting optimal product prices using Decision Tree Regression",
    version="1.0.0"
)


# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Optimal Price Prediction API"
    }


# Prediction endpoint
@app.post("/predict")
def predict(product: ProductInput, db: Session = Depends(get_db)):

    # Convert input into dictionary
    product_data = product.model_dump()

    # Generate prediction
    predicted_price = predict_price(product_data)

    # Create database record
    history = PredictionHistory(
        unit_cost_usd=product_data["unit_cost_usd"],
        msrp_usd=product_data["msrp_usd"],
        product_category=product_data["product_category"],
        brand_tier=product_data["brand_tier"],
        region=product_data["region"],
        predicted_price_usd=predicted_price
    )

    # Save prediction in PostgreSQL
    db.add(history)
    db.commit()
    db.refresh(history)

    return {
        "predicted_optimal_price_usd": predicted_price,
        "message": "Prediction saved successfully"
    }
from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session

from app.models import PredictionHistory


@app.get("/history")
def get_prediction_history(db: Session = Depends(get_db)):

    history = (
        db.query(PredictionHistory)
        .order_by(PredictionHistory.created_at.desc())
        .all()
    )

    return history
