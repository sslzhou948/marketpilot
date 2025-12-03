import pandas as pd
import numpy as np
from typing import Dict

class Backtester:
    def __init__(self, initial_capital: float = 100000.0, commission: float = 0.001):
        self.initial_capital = initial_capital
        self.commission = commission

    def run(self, data: pd.DataFrame) -> Dict:
        """
        Run backtest on data with 'Signal' column.
        Assumes 'Signal' is 1 (Long), -1 (Short), 0 (Neutral).
        """
        if "Signal" not in data.columns:
            raise ValueError("Data must contain 'Signal' column")

        df = data.copy()
        
        # Calculate daily returns
        df['Returns'] = df['Close'].pct_change()
        
        # Strategy Returns
        # Shift signal by 1 because we trade at the next open (or close of next day depending on assumption)
        # Simplified: Trade at Close of the signal day (impossible) or Open of next day.
        # Let's assume we trade at Close of the same day for simplicity in vectorized, 
        # BUT usually we use lagged signal.
        # Signal today -> Trade tomorrow.
        df['Strategy_Returns'] = df['Signal'].shift(1) * df['Returns']
        
        # Equity Curve
        df['Equity'] = (1 + df['Strategy_Returns']).cumprod() * self.initial_capital
        
        # Metrics
        total_return = (df['Equity'].iloc[-1] / self.initial_capital) - 1
        annualized_return = (1 + total_return) ** (252 / len(df)) - 1
        max_drawdown = (df['Equity'] / df['Equity'].cummax() - 1).min()
        
        return {
            "total_return": total_return,
            "annualized_return": annualized_return,
            "max_drawdown": max_drawdown,
            "equity_curve": df['Equity'].tolist(),
            "dates": df.index.astype(str).tolist()
        }
