import torch
import torch.nn as nn
import torch.optim as optim
import random
import numpy as np
from collections import deque

class DQNAgent(nn.Module):
    def __init__(self, state_size=3, action_size=3):  # Change state_size from 5 to 3
        super(DQNAgent, self).__init__()
        self.fc1 = nn.Linear(3, 64)  # First hidden layer
        self.fc2 = nn.Linear(64, 64)  # Second hidden layer
        self.fc3 = nn.Linear(64, action_size)  # Output layer
        
        self.optimizer = optim.Adam(self.parameters(), lr=0.001)
        self.criterion = nn.MSELoss()
        
    def forward(self, state):
        x = torch.relu(self.fc1(state))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

    def act(self, state):
        state_tensor = torch.tensor(state, dtype=torch.float32).unsqueeze(0)
        with torch.no_grad():
            q_values = self.forward(state_tensor)
        return torch.argmax(q_values).item()  # Choose action with highest Q-value
