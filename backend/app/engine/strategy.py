from abc import ABC, abstractmethod
import pandas as pd
from typing import Dict, Any

class BaseStrategy(ABC):
    def __init__(self, params: Dict[str, Any]):
        self.params = params

    @abstractmethod
    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Takes a DataFrame with OHLCV data and appends 'Signal' column.
        Signal: 1 (Buy), -1 (Sell), 0 (Hold/Neutral)
        """
        pass

    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Run the strategy and return analysis results.
        """
        signals = self.generate_signals(data)
        # Further analysis logic here
        return {"signals": signals}
