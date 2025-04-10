import torch
import torch.optim as optim
import torch.nn as nn
import numpy as np
from dqn_agent import DQNAgent

# Create and train the model
state_size = 3
action_size = 3
agent = DQNAgent(state_size, action_size)

# Dummy training loop (replace with real training)
optimizer = optim.Adam(agent.model.parameters(), lr=0.001)
loss_fn = nn.MSELoss()

for _ in range(100):  # Small dummy training
    state = torch.rand(1, state_size)
    target = torch.rand(1, action_size)
    prediction = agent.model(state)
    loss = loss_fn(prediction, target)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

# Save the trained model
torch.save(agent.model.state_dict(), "models/dqn_trading_model.pth")
print("✅ Model saved successfully at models/dqn_trading_model.pth")
