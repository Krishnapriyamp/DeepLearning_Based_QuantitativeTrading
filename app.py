import os
import numpy as np
import pandas as pd
import yfinance as yf
import torch
import torch.nn as nn
from flask import Flask, request, jsonify
from flask_cors import CORS  # 🚀 FIX: Import CORS
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # 🚀 FIX: Enable CORS for frontend requests

# Model paths
GRU_MODEL_PATH = "C:/Users/acer/Downloads/mini_proj/models/best_gru_model2.keras"
DQN_MODEL_PATH = "C:/Users/acer/Downloads/mini_proj/models/dqn_trading_model.pth"

# Load GRU model
gru_model = load_model(GRU_MODEL_PATH)

# Define correct DQN model architecture
class DQN(nn.Module):
    def __init__(self, input_dim=3, output_dim=3):  # Match your trained model (3 inputs)
        super(DQN, self).__init__()
        self.fc1 = nn.Linear(input_dim, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, output_dim)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

# Load trained DQN model
dqn_model = DQN(input_dim=3, output_dim=3)  # Ensure input size matches the saved model
dqn_model.load_state_dict(torch.load(DQN_MODEL_PATH, map_location=torch.device('cpu')))
dqn_model.eval()  # Set model to evaluation mode

# Fetch real-time stock data
def fetch_stock_data(stock_symbol, days=60):
    stock = yf.Ticker(stock_symbol)
    df = stock.history(period=f"{days}d")
    if df.empty:
        raise ValueError(f"No data found for stock: {stock_symbol}")
    return df[['Close']].dropna()

# Preprocess stock data for GRU model
def preprocess_data(df):
    scaler = MinMaxScaler()
    df_scaled = scaler.fit_transform(df)
    return df_scaled, scaler

# Predict stock trend using GRU model
def predict_stock_trend(df_scaled):
    input_data = np.expand_dims(df_scaled[-30:], axis=0)  # Last 30 days of data
    prediction = gru_model.predict(input_data)
    return prediction[0][0]  # Extract the predicted value

# Make DQN-based trading decision
def dqn_decision(prediction, budget, price):
    state = torch.tensor([prediction, price, budget], dtype=torch.float32)  # Match 3-input structure
    with torch.no_grad():
        q_values = dqn_model(state)
    action = torch.argmax(q_values).item()
    actions = {0: "Hold", 1: "Buy", 2: "Sell"}
    return actions[action]

# Flask API Route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    stock_symbol = data.get("stock")
    budget = float(data.get("budget", 10000))  # Default budget = $10,000

    if not stock_symbol:
        return jsonify({"error": "Stock symbol is required."}), 400
    
    try:
        df = fetch_stock_data(stock_symbol)
        df_scaled, scaler = preprocess_data(df)
        prediction = predict_stock_trend(df_scaled)
        current_price = df['Close'].iloc[-1]  # Get latest closing price

        decision = dqn_decision(prediction, budget, current_price)

        return jsonify({
            "stock": stock_symbol,
            "current_price": round(float(current_price), 2),
            "predicted_trend": round(float(prediction), 4),
            "budget": budget,
            "decision": decision
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ✅ NEW: Fetch stock data for chart visualization
@app.route('/stock_chart/<symbol>', methods=['GET'])
def stock_chart(symbol):
    try:
        stock = yf.Ticker(symbol)
        hist = stock.history(period="60d")  # Last 30 days

        if hist.empty:
            return jsonify({"error": "No stock data available"}), 400

        dates = hist.index.strftime('%Y-%m-%d').tolist()
        prices = hist['Close'].tolist()

        return jsonify({"dates": dates, "prices": prices})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Run Flask app
if __name__ == '__main__':
    app.run(debug=True)


"""
app.py

import os
import numpy as np
import pandas as pd
import yfinance as yf
import torch
import torch.nn as nn
from flask import Flask, request, jsonify
from flask_cors import CORS  # 🚀 FIX: Import CORS
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # 🚀 FIX: Enable CORS for frontend requests

# Model paths
GRU_MODEL_PATH = "C:/Users/acer/Downloads/mini_proj/models/best_gru_model2.keras"
DQN_MODEL_PATH = "C:/Users/acer/Downloads/mini_proj/models/dqn_trading_model.pth"

# Load GRU model
gru_model = load_model(GRU_MODEL_PATH)

# Define correct DQN model architecture
class DQN(nn.Module):
    def __init__(self, input_dim=3, output_dim=3):  # Match your trained model (3 inputs)
        super(DQN, self).__init__()
        self.fc1 = nn.Linear(input_dim, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, output_dim)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

# Load trained DQN model
dqn_model = DQN(input_dim=3, output_dim=3)  # Ensure input size matches the saved model
dqn_model.load_state_dict(torch.load(DQN_MODEL_PATH, map_location=torch.device('cpu')))
dqn_model.eval()  # Set model to evaluation mode

# Fetch real-time stock data
def fetch_stock_data(stock_symbol, days=60):
    stock = yf.Ticker(stock_symbol)
    df = stock.history(period=f"{days}d")
    if df.empty:
        raise ValueError(f"No data found for stock: {stock_symbol}")
    return df[['Close']].dropna()

# Preprocess stock data for GRU model
def preprocess_data(df):
    scaler = MinMaxScaler()
    df_scaled = scaler.fit_transform(df)
    return df_scaled, scaler

# Predict stock trend using GRU model
def predict_stock_trend(df_scaled):
    input_data = np.expand_dims(df_scaled[-30:], axis=0)  # Last 30 days of data
    prediction = gru_model.predict(input_data)
    return prediction[0][0]  # Extract the predicted value

# Make DQN-based trading decision
def dqn_decision(prediction, budget, price):
    state = torch.tensor([prediction, budget, price], dtype=torch.float32)  # Match 3-input structure
    with torch.no_grad():
        q_values = dqn_model(state)
    action = torch.argmax(q_values).item()
    actions = {0: "Hold", 1: "Buy", 2: "Sell"}
    return actions[action]

# Flask API Route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    stock_symbol = data.get("stock")
    budget = float(data.get("budget", 10000))  # Default budget = $10,000

    if not stock_symbol:
        return jsonify({"error": "Stock symbol is required."}), 400
    
    try:
        df = fetch_stock_data(stock_symbol)
        df_scaled, scaler = preprocess_data(df)
        prediction = predict_stock_trend(df_scaled)
        current_price = df['Close'].iloc[-1]  # Get latest closing price

        decision = dqn_decision(prediction, budget, current_price)

        return jsonify({
            "stock": stock_symbol,
            "current_price": round(float(current_price), 2),
            "predicted_trend": round(float(prediction), 4),
            "budget": budget,
            "decision": decision
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Run Flask app
if __name__ == '__main__':
    app.run(debug=True)
"""