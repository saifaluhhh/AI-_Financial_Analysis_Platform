import yfinance as yf
from database.delta_client import save_to_delta
import pandas as pd

def data_agent_node(state):
    ticker = state["ticker"]
    print(f"--- Data Agent: Fetching data for {ticker} ---")
    
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1y")
    
    # Save to Delta Lake locally
    if not hist.empty:
        hist.reset_index(inplace=True)
        if 'Date' in hist.columns:
            hist['Date'] = hist['Date'].dt.tz_localize(None) # Remove timezone for Delta compatibility
        save_to_delta(hist, f"stocks_{ticker}")
        
        stock_data_summary = {
            "latest_close": hist['Close'].iloc[-1],
            "1y_high": hist['High'].max(),
            "1y_low": hist['Low'].min(),
            "volume_avg": hist['Volume'].mean()
        }
    else:
        stock_data_summary = {"latest_close": 0, "1y_high": 0, "1y_low": 0, "volume_avg": 0}
        
    financials = {
        "market_cap": stock.info.get("marketCap", 0),
        "pe_ratio": stock.info.get("trailingPE", 0)
    }

    return {"stock_data": stock_data_summary, "financials": financials}
