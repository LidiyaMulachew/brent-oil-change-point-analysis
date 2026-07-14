from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)

# Allow React frontend to access Flask API
CORS(app)


# Load datasets
prices_df = pd.read_csv("data/BrentOilPrices.csv")

events_df = pd.read_csv("data/geopolitical_events.csv")

change_point_df = pd.read_csv("data/change_point_results.csv")


# Convert dates
prices_df["observation_date"] = pd.to_datetime(
    prices_df["observation_date"]
)

events_df["Date"] = pd.to_datetime(
    events_df["Date"]
)


# Home endpoint
@app.route("/")
def home():
    return jsonify({
        "message": "Brent Oil Analysis API is running"
    })


# Historical prices endpoint
@app.route("/prices")
def get_prices():

    data = prices_df.copy()

    data["observation_date"] = (
        data["observation_date"]
        .dt.strftime("%Y-%m-%d")
    )

    return jsonify(
        data.to_dict(orient="records")
    )


# Events endpoint
@app.route("/events")
def get_events():

    data = events_df.copy()

    data["Date"] = (
        data["Date"]
        .dt.strftime("%Y-%m-%d")
    )

    return jsonify(
        data.to_dict(orient="records")
    )


# Change point results endpoint
@app.route("/change-point")
def get_change_point():

    return jsonify(
        change_point_df.to_dict(
            orient="records"
        )
    )


if __name__ == "__main__":
    app.run(
        debug=True,
        port=5000
    )