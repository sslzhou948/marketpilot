import yfinance as yf
import pandas as pd
from datetime import date, timedelta

def test_yfinance():
    symbol = "AAPL"
    print(f"Fetching data for {symbol}...")
    
    try:
        ticker = yf.Ticker(symbol)
        # Fetch last 10 days
        end_date = date.today()
        start_date = end_date - timedelta(days=10)
        
        df = ticker.history(start=start_date, end=end_date)
        
        if df.empty:
            print("❌ Data is empty. Yahoo Finance might be blocked or symbol is invalid.")
        else:
            print("✅ Data fetched successfully!")
            print(df.head())
            
    except Exception as e:
        print(f"❌ Error fetching data: {e}")

if __name__ == "__main__":
    test_yfinance()
