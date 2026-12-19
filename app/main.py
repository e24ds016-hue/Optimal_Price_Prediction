
from fastapi import FastAPI

# Initialize FastAPI application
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
