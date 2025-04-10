from flask import Blueprint, request, jsonify
from utils.model_utils import load_gru_model, predict_gru, load_dqn_model, predict_dqn

trading_bp = Blueprint('trading', __name__)

# Load models
gru_model = load_gru_model()
dqn_agent = load_dqn_model(state_size=3, action_size=3)

@trading_bp.route('/predict', methods=['POST'])
def predict():
    data = request.json
    if 'stock_data' not in data:
        return jsonify({'error': 'Missing stock_data'}), 400
    
    stock_data = data['stock_data']  # List of past 30 days' stock prices
    if len(stock_data) > 30:
        return jsonify({'error': 'Stock data must contain exactly 30 values'}), 400

    # Predict trend using GRU
    trend_prediction = predict_gru(gru_model, stock_data)

    # Use trend as state input for DQN
    dqn_action = predict_dqn(dqn_agent, [trend_prediction])

    # Map action index to decision
    action_map = {0: "Hold", 1: "Buy", 2: "Sell"}
    decision = action_map[dqn_action]

    return jsonify({'trend_prediction': trend_prediction, 'decision': decision})
