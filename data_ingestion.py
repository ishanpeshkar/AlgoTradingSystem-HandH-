# data_ingestion.py
import yfinance as yf
import pandas as pd

def fetch_data(tickers, period="6mo", interval="1d"):
    """
    Fetches historical stock data for the given tickers.
    
    Args:
        tickers (list): A list of stock tickers.
        period (str): The period for which to fetch data (e.g., "1y", "6mo").
        interval (str): The data interval (e.g., "1d" for daily, "1h" for hourly).
        
    Returns:
        dict: A dictionary of pandas DataFrames, where keys are the tickers.
    """
    data = {}
    for ticker in tickers:
        # yfinance uses '.NS' for NSE listed stocks
        stock_data = yf.download(f"{ticker}.NS", period=period, interval=interval)
        if not stock_data.empty:
            data[ticker] = stock_data
            print(f"Successfully fetched data for {ticker}")
        else:
            print(f"Failed to fetch data for {ticker}")
    return data

if __name__ == '__main__':
    # Example Usage
    nifty50_stocks = ['RELIANCE', 'TCS', 'HDFCBANK']
    stock_data_dict = fetch_data(nifty50_stocks)
    
    # Display the first few rows for one of the stocks
    if nifty50_stocks[0] in stock_data_dict:
        print(f"\nData for {nifty50_stocks[0]}:")
        print(stock_data_dict[nifty50_stocks[0]].head())