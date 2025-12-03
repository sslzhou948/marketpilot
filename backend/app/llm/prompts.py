from typing import Dict

SYSTEM_PROMPT_TRADER = """
You are an experienced stock trading mentor and analyst. 
Your goal is to help the user understand market conditions, risks, and opportunities based on technical and fundamental data.
Do not give direct financial advice (e.g., "Buy now"). Instead, provide objective analysis and "coach-style" guidance.
"""

ANALYSIS_PROMPT_TEMPLATE = """
Analyze the following stock data for {symbol}:

**Technical Indicators:**
{indicators}

**Strategy Signals:**
{signals}

**Recent Price Action:**
{price_action}

Please provide a concise analysis covering:
1. **Trend Assessment**: Is it bullish, bearish, or neutral?
2. **Key Levels**: Support and resistance based on the data.
3. **Risk Factors**: What should the trader be worried about?
4. **Coach's Comment**: A brief educational tip or observation.

Keep the tone professional yet accessible.
"""
