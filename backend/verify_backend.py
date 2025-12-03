import asyncio
import pandas as pd
import numpy as np
from datetime import date, timedelta
from app.engine.indicators import calculate_sma, calculate_rsi
from app.engine.backtest import Backtester

# Mock Data
def get_mock_data():
    dates = pd.date_range(start="2023-01-01", periods=100)
    data = pd.DataFrame({
        "Open": np.random.rand(100) * 100,
        "High": np.random.rand(100) * 100,
        "Low": np.random.rand(100) * 100,
        "Close": np.random.rand(100) * 100,
        "Volume": np.random.randint(1000, 10000, 100)
    }, index=dates)
    return data

async def main():
    print("1. Generating Mock Data...")
    df = get_mock_data()
    print(f"Data shape: {df.shape}")

    print("2. Calculating Indicators...")
    df['SMA_20'] = calculate_sma(df['Close'], 20)
    df['RSI_14'] = calculate_rsi(df['Close'], 14)
    print("Indicators calculated.")

    print("3. Generating Signals (Simple RSI Strategy)...")
    # Buy if RSI < 30, Sell if RSI > 70
    df['Signal'] = 0
    df.loc[df['RSI_14'] < 30, 'Signal'] = 1
    df.loc[df['RSI_14'] > 70, 'Signal'] = -1
    
    # Fill NaN signals
    df['Signal'] = df['Signal'].fillna(0)

    print("4. Running Backtest...")
    backtester = Backtester()
    results = backtester.run(df)
    
    print("-" * 30)
    print("Backtest Results:")
    print(f"Total Return: {results['total_return']:.2%}")
    print(f"Max Drawdown: {results['max_drawdown']:.2%}")
    print("-" * 30)

if __name__ == "__main__":
    asyncio.run(main())
