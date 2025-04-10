import yfinance as yf
import pandas as pd

def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    df = stock.history(period="30d")  # Get last 30 days of data
    return df[['Open', 'High', 'Low', 'Close', 'Volume']]

def preprocess_stock_data(df):
    df = df[['Close']].values  # Keep only closing prices
    df = (df - df.mean()) / df.std()  # Normalize data
    return df.reshape(1, -1)  # Reshape for model input
