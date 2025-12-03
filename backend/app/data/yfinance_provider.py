import yfinance as yf
import pandas as pd
from datetime import date
from typing import Dict
from app.data.provider import MarketDataProvider

class YFinanceProvider(MarketDataProvider):
    """
    Data provider using yfinance (Yahoo Finance) for US stocks.
    """

    async def get_historical_data(
        self, 
        symbol: str, 
        start_date: date, 
        end_date: date, 
        interval: str = "1d"
    ) -> pd.DataFrame:
        # yfinance expects string dates in YYYY-MM-DD
        ticker = yf.Ticker(symbol)
        df = ticker.history(start=start_date.isoformat(), end=end_date.isoformat(), interval=interval)
        
        if df.empty:
            return df
            
        # Ensure columns are standard
        df = df[["Open", "High", "Low", "Close", "Volume"]]
        return df

    async def get_latest_price(self, symbol: str) -> float:
        ticker = yf.Ticker(symbol)
        # fast_info is faster than info
        return ticker.fast_info.last_price

    async def get_ticker_info(self, symbol: str) -> Dict:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        return {
            "symbol": symbol,
            "name": info.get("shortName") or info.get("longName"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "currency": info.get("currency"),
        }
