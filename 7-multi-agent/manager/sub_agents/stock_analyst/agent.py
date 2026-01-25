from datetime import datetime
import yfinance as yf
from google.adk.agents import Agent
import os
from google.adk.models.lite_llm import LiteLlm

model =  LiteLlm(
    model = "openrouter/openai/gpt-oss-120b",
    api_key = os.getenv("OPENROUTER_API_KEY"),
)


def get_stock_price(ticker:str):
    """Retrives current stock price and saves it to session state."""
    print(f"--Tool:get_stock_price called for {ticker}---")

    try:
        stock = yf.Ticker(ticker)
        current_price = stock.fast_info.get("last_price")
        del stock
        if current_price is None:
            return{
                "status":"error",
                "error_message":f"Could not fetch price for {ticker}",
            }
        return{
            "status":"success",
            "ticker":ticker,
            "price":float(current_price),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    except Exception as e:
        return{
            "status":"error",
            "error_message":f"Error fetching stock data: {str(e)}",
        }

#create root agent
stock_analyst = Agent(
    name ="stock_analyst",
    model = model,
    description  = "An agent that can look up stock prices and track them over time.",
    instruction=""" 
    You are a helpful stock market asssistant that helps users track their stocks of interest.
    When asked about stock prices:
    1. Use the get_stock_price tool to fetch the latest price for the required stock(s).
    2. Format the response to show each stock's current price and the time it was fetched
    3. If a stock price couldn't be fetched, mention in your response
    
    Example response format:
    "Here are the current prices for your stocks:
    -GOOG: $175.34 (updated at 2024-04-21 16:30:00)
    - TSLA: $156.78 (updated at 2024-04-21 16:30:00)
    - META: $123.45 (updated at 2024-04-21 16:30:00)"
    """,
    tools = [get_stock_price],
)