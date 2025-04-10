import tensorflow as tf
import numpy as np
import torch
import os
from dqn_agent import DQNAgent

# Load GRU Model
def load_gru_model():
    model_path = "models/best_gru_model2.keras"
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"GRU model not found at {model_path}")
    model = tf.keras.models.load_model(model_path)
    return model

# Predict stock trend using GRU
def predict_gru(model, input_data):
    input_tensor = np.array(input_data).reshape(1, -1, 1)  # Ensure correct shape
    prediction = model.predict(input_tensor)[0][0]
    return prediction

# Load DQN Model
def load_dqn_model(state_size=3, action_size=3):
    model_path = "models/dqn_trading_model.pth"
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"DQN model not found at {model_path}")

    agent = DQNAgent(state_size, action_size)
    agent.model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
    agent.model.eval()
    return agent

# Predict Buy/Sell/Hold using DQN
def predict_dqn(agent, state):
    state_tensor = torch.tensor(np.array(state).reshape(1, -1), dtype=torch.float32)
    with torch.no_grad():
        action = agent.model(state_tensor).argmax().item()  # 0=Hold, 1=Buy, 2=Sell
    return action
