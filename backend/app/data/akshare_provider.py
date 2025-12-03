import akshare as ak
import pandas as pd
from datetime import date
from typing import Dict
from app.data.provider import MarketDataProvider

class AKShareProvider(MarketDataProvider):
    """
    Data provider using AKShare for A-shares (China).
    """

    async def get_historical_data(
        self, 
        symbol: str, 
        start_date: date, 
        end_date: date, 
        interval: str = "1d"
    ) -> pd.DataFrame:
        # AKShare symbol format usually needs adjustment depending on the specific function
        # For stock_zh_a_hist, it takes '000001' etc.
        # Assuming symbol is passed as '000001'
        
        start_str = start_date.strftime("%Y%m%d")
        end_str = end_date.strftime("%Y%m%d")
        
        try:
            # stock_zh_a_hist is for A-share history
            df = ak.stock_zh_a_hist(symbol=symbol, period="daily", start_date=start_str, end_date=end_str, adjust="qfq")
            
            if df.empty:
                return pd.DataFrame()
            
            # Rename columns to standard
            # AKShare columns: 日期, 开盘, 收盘, 最高, 最低, 成交量, ...
            df = df.rename(columns={
                "日期": "Date",
                "开盘": "Open",
                "最高": "High",
                "最低": "Low",
                "收盘": "Close",
                "成交量": "Volume"
            })
            
            df["Date"] = pd.to_datetime(df["Date"])
            df.set_index("Date", inplace=True)
            
            return df[["Open", "High", "Low", "Close", "Volume"]]
            
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")
            return pd.DataFrame()

    async def get_latest_price(self, symbol: str) -> float:
        # stock_zh_a_spot_em returns real-time data for all stocks, might be slow to filter
        # Alternatively use stock_zh_a_hist for yesterday's close if real-time not critical
        # For now, let's try to get a single quote if possible, or just use latest history
        # Optimization: In a real app, we might maintain a local snapshot of latest prices
        
        # Using stock_zh_a_spot_em for now (careful with frequency)
        try:
            df = ak.stock_zh_a_spot_em()
            row = df[df["代码"] == symbol]
            if not row.empty:
                return float(row.iloc[0]["最新价"])
        except:
            pass
        return 0.0

    async def get_ticker_info(self, symbol: str) -> Dict:
        try:
            df = ak.stock_individual_info_em(symbol=symbol)
            # df has columns: item, value
            info_dict = dict(zip(df["item"], df["value"]))
            
            return {
                "symbol": symbol,
                "name": info_dict.get("股票简称"),
                "sector": info_dict.get("行业"), # Might need another API for sector
                "currency": "CNY"
            }
        except:
            return {"symbol": symbol}
