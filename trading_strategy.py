# trading_strategy.py
import pandas_ta as ta

def apply_strategy(df):
    """
    Applies the trading strategy to the stock data.
    
    Args:
        df (pd.DataFrame): DataFrame with stock data.
        
    Returns:
        pd.DataFrame: DataFrame with strategy signals.
    """
    df_copy = df.copy()
    
    # Calculate Technical Indicators
    df_copy.ta.rsi(length=14, append=True)
    df_copy.ta.sma(length=20, append=True)
    df_copy.ta.sma(length=50, append=True)
    
    # Define Buy Signal
    # RSI is below 30
    buy_condition_1 = df_copy['RSI_14'] < 30
    # 20-DMA crosses above 50-DMA
    buy_condition_2 = (df_copy['SMA_20'] > df_copy['SMA_50']) & (df_copy['SMA_20'].shift(1) < df_copy['SMA_50'].shift(1))
    
    df_copy['signal'] = 0
    df_copy.loc[buy_condition_1 & buy_condition_2, 'signal'] = 1 # Buy Signal
    
    # For simplicity, we'll define a sell signal (e.g., when 20-DMA crosses below 50-DMA)
    sell_condition = (df_copy['SMA_20'] < df_copy['SMA_50']) & (df_copy['SMA_20'].shift(1) > df_copy['SMA_50'].shift(1))
    df_copy.loc[sell_condition, 'signal'] = -1 # Sell Signal
    
    return df_copy
