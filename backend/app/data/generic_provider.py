import httpx
import pandas as pd
from datetime import date
from typing import Dict, Any, List, Optional
from app.data.provider import MarketDataProvider
import json

class GenericHttpProvider(MarketDataProvider):
    """
    A generic data provider that can be configured via a dictionary/YAML.
    """
    def __init__(self, config: Dict[str, Any]):
        """
        config example:
        {
            "name": "MyCustomSource",
            "base_url": "https://api.example.com",
            "endpoints": {
                "historical": {
                    "path": "/history",
                    "params": {
                        "symbol": "{symbol}",
                        "from": "{start_date}",
                        "to": "{end_date}"
                    },
                    "response_mapping": {
                        "data_key": "data.candles",  # Dot notation for nested keys
                        "date": "t",
                        "open": "o",
                        "high": "h",
                        "low": "l",
                        "close": "c",
                        "volume": "v"
                    }
                }
            }
        }
        """
        self.config = config
        self.base_url = config.get("base_url", "").rstrip("/")
        self.headers = config.get("headers", {})

    async def _make_request(self, path: str, params: Dict[str, Any]) -> Any:
        url = f"{self.base_url}{path}"
        async with httpx.AsyncClient() as client:
            resp = await client.get(url, params=params, headers=self.headers)
            resp.raise_for_status()
            return resp.json()

    def _extract_data(self, data: Any, key_path: str) -> List[Any]:
        """Extract list of data points from nested response using dot notation."""
        if not key_path:
            return data if isinstance(data, list) else []
        
        keys = key_path.split(".")
        curr = data
        for k in keys:
            if isinstance(curr, dict) and k in curr:
                curr = curr[k]
            else:
                return []
        return curr if isinstance(curr, list) else []

    async def get_historical_data(
        self, 
        symbol: str, 
        start_date: date, 
        end_date: date, 
        interval: str = "1d"
    ) -> pd.DataFrame:
        endpoint_config = self.config.get("endpoints", {}).get("historical")
        if not endpoint_config:
            print(f"No historical endpoint configured for {self.config.get('name')}")
            return pd.DataFrame()

        # Prepare params
        params = {}
        for k, v in endpoint_config.get("params", {}).items():
            if isinstance(v, str):
                # Simple template substitution
                v = v.replace("{symbol}", symbol)
                v = v.replace("{start_date}", start_date.isoformat())
                v = v.replace("{end_date}", end_date.isoformat())
                v = v.replace("{interval}", interval)
            params[k] = v

        try:
            raw_data = await self._make_request(endpoint_config["path"], params)
            
            mapping = endpoint_config.get("response_mapping", {})
            data_list = self._extract_data(raw_data, mapping.get("data_key", ""))
            
            if not data_list:
                return pd.DataFrame()

            # Convert to DataFrame
            df = pd.DataFrame(data_list)
            
            # Rename columns
            rename_map = {}
            for std_col, map_col in mapping.items():
                if std_col != "data_key":
                    rename_map[map_col] = std_col.capitalize() # date -> Date, open -> Open
            
            df = df.rename(columns=rename_map)
            
            # Ensure required columns exist
            required_cols = ["Date", "Open", "High", "Low", "Close", "Volume"]
            for col in required_cols:
                if col not in df.columns:
                    # Try case insensitive match or default
                    pass 

            if "Date" in df.columns:
                df["Date"] = pd.to_datetime(df["Date"])
                df.set_index("Date", inplace=True)
            
            return df[["Open", "High", "Low", "Close", "Volume"]] if set(["Open", "High", "Low", "Close", "Volume"]).issubset(df.columns) else df

        except Exception as e:
            print(f"Error in GenericHttpProvider: {e}")
            return pd.DataFrame()

    async def get_latest_price(self, symbol: str) -> float:
        # Implementation similar to get_historical_data but for 'latest' endpoint
        return 0.0

    async def get_ticker_info(self, symbol: str) -> Dict:
        return {"symbol": symbol}
