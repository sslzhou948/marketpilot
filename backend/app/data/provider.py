from abc import ABC, abstractmethod
from typing import List, Dict, Optional
import pandas as pd
from datetime import date

class MarketDataProvider(ABC):
    """
    Abstract base class for market data providers.
    """

    @abstractmethod
    async def get_historical_data(
        self, 
        symbol: str, 
        start_date: date, 
        end_date: date, 
        interval: str = "1d"
    ) -> pd.DataFrame:
        """
        Fetch historical OHLCV data.
        Returns a DataFrame with columns: [Open, High, Low, Close, Volume] and DatetimeIndex.
        """
        pass

    @abstractmethod
    async def get_latest_price(self, symbol: str) -> float:
        """
        Get the latest price for a symbol.
        """
        pass

    @abstractmethod
    async def get_ticker_info(self, symbol: str) -> Dict:
        """
        Get basic information about the ticker (name, sector, etc).
        """
        pass
