def get_real_time_stock_data(symbol, days=60):
    """
    Fetches the last `days` of stock data for the given `symbol`.
    Returns a NumPy array with shape (days, 5) corresponding to stock OHLCV data.
    """
    import yfinance as yf
    import numpy as np
    
    try:
        stock = yf.Ticker(symbol)
        hist = stock.history(period=f"{days}d")
        
        if hist.empty:
            return None
        
        data = hist[['Open', 'High', 'Low', 'Close', 'Volume']].values
        return np.array(data)
    except Exception as e:
        print(f"❌ Error fetching stock data: {e}")
        return None
