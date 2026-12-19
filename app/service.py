
import pandas as pd
import pickle
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the saved Decision Tree model
MODEL_PATH = BASE_DIR / "models" / "decision_tree_model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Load training data to get the exact feature names and order
DATA_PATH = BASE_DIR / "data" / "processed" / "train_test_data.csv"

data = pd.read_csv(DATA_PATH)

train_data = data[data["dataset_type"] == "train"]

feature_columns = train_data.drop(
    columns=["optimal_price_usd", "dataset_type"]
).columns


def predict_price(product_data):

    # Convert input data into a DataFrame
    input_df = pd.DataFrame([product_data])

    # Apply One-Hot Encoding
    categorical_columns = [
        "product_category",
        "brand_tier",
        "region",
        "customer_segment"
    ]

    input_df = pd.get_dummies(
        input_df,
        columns=categorical_columns,
        dtype=int
    )

    # Match the training feature names and order
    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict the optimal price
    prediction = model.predict(input_df)

    return round(float(prediction[0]), 2)
