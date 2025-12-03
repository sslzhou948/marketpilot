import yaml
from typing import Dict, Optional
from app.data.provider import MarketDataProvider
from app.data.yfinance_provider import YFinanceProvider
from app.data.akshare_provider import AKShareProvider
from app.data.generic_provider import GenericHttpProvider
import os

class ProviderFactory:
    _instances: Dict[str, MarketDataProvider] = {}

    @classmethod
    def get_provider(cls, name: str) -> Optional[MarketDataProvider]:
        if name in cls._instances:
            return cls._instances[name]
        
        # Built-in providers
        if name == "yfinance":
            instance = YFinanceProvider()
            cls._instances[name] = instance
            return instance
        elif name == "akshare":
            instance = AKShareProvider()
            cls._instances[name] = instance
            return instance
        
        # Check for custom providers in config
        return cls._load_custom_provider(name)

    @classmethod
    def _load_custom_provider(cls, name: str) -> Optional[MarketDataProvider]:
        config_path = "providers.yaml"
        if not os.path.exists(config_path):
            return None
        
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                config = yaml.safe_load(f)
            
            providers_config = config.get("providers", {})
            if name in providers_config:
                provider_config = providers_config[name]
                instance = GenericHttpProvider(provider_config)
                cls._instances[name] = instance
                return instance
        except Exception as e:
            print(f"Error loading provider {name}: {e}")
        
        return None
