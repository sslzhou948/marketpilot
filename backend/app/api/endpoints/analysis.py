from fastapi import APIRouter, HTTPException, Depends
from app.data.factory import ProviderFactory
from app.engine.indicators import calculate_sma, calculate_rsi
from app.llm.client import llm_client
from app.llm.prompts import SYSTEM_PROMPT_TRADER, ANALYSIS_PROMPT_TEMPLATE
from datetime import date, timedelta
import pandas as pd

router = APIRouter()

@router.get("/analyze/{symbol}")
async def analyze_stock(symbol: str, provider: str = "yfinance"):
    """
    Get AI-powered analysis for a specific stock.
    """
    data_provider = ProviderFactory.get_provider(provider)
    if not data_provider:
        raise HTTPException(status_code=400, detail="Invalid data provider")

    # Fetch data (last 100 days for analysis)
    end_date = date.today()
    start_date = end_date - timedelta(days=150) # Buffer for indicators
    
    df = await data_provider.get_historical_data(symbol, start_date, end_date)
    if df.empty:
        raise HTTPException(status_code=404, detail="Data not found")

    # Calculate Indicators
    df['SMA_50'] = calculate_sma(df['Close'], 50)
    df['RSI'] = calculate_rsi(df['Close'], 14)
    
    # Prepare context for LLM
    latest = df.iloc[-1]
    indicators_summary = f"RSI: {latest['RSI']:.2f}, SMA_50: {latest['SMA_50']:.2f}, Close: {latest['Close']:.2f}"
    
    # Simple signal logic for context
    signal = "Neutral"
    if latest['RSI'] < 30: signal = "Oversold"
    elif latest['RSI'] > 70: signal = "Overbought"
    
    price_action = f"Last 5 days close: {df['Close'].tail(5).tolist()}"

    prompt = ANALYSIS_PROMPT_TEMPLATE.format(
        symbol=symbol,
        indicators=indicators_summary,
        signals=signal,
        price_action=price_action
    )

    # Call LLM
    analysis = await llm_client.generate_text(prompt, system_prompt=SYSTEM_PROMPT_TRADER)

    return {
        "symbol": symbol,
        "price": latest['Close'],
        "analysis": analysis,
        "timestamp": date.today().isoformat()
    }
