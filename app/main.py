
from fastapi import FastAPI
from app.schemas import ProductInput
from app.service import predict_price

# Initialize FastAPI
app = FastAPI(
    title="Optimal Price Prediction API",
    description="API for predicting optimal product prices using Decision Tree Regression",
    version="1.0.0"
)

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Optimal Price Prediction API"
    }

# Prediction endpoint
@app.post("/predict")
def predict(product: ProductInput):

    # Convert input into dictionary
    product_data = product.model_dump()

    # Generate prediction
    predicted_price = predict_price(product_data)

    return {
        "predicted_optimal_price_usd": predicted_price
    }
