# backtesting.py
import pandas as pd
from trading_strategy import apply_strategy

def run_backtest(data, initial_capital=100000):
    """
    Runs a backtest on the provided stock data using the defined strategy.
    
    Args:
        data (pd.DataFrame): DataFrame with stock data.
        initial_capital (float): The starting capital for the backtest.
        
    Returns:
        tuple: A tuple containing the trade log (list of dicts) and performance summary (dict).
    """
    strategy_df = apply_strategy(data)
    trade_log = []
    in_position = False
    capital = initial_capital
    
    for i in range(1, len(strategy_df)):
        if strategy_df['signal'].iloc[i] == 1 and not in_position: # Buy Signal
            entry_price = strategy_df['Close'].iloc[i]
            entry_date = strategy_df.index[i]
            in_position = True
            
        elif strategy_df['signal'].iloc[i] == -1 and in_position: # Sell Signal
            exit_price = strategy_df['Close'].iloc[i]
            exit_date = strategy_df.index[i]
            
            pnl = exit_price - entry_price
            pnl_percent = (pnl / entry_price) * 100
            
            trade_log.append({
                'Entry Date': entry_date,
                'Entry Price': entry_price,
                'Exit Date': exit_date,
                'Exit Price': exit_price,
                'P&L': pnl,
                'P&L %': pnl_percent
            })
            in_position = False

    # Performance Calculation
    if not trade_log:
        return [], {'Total Trades': 0}
        
    trade_df = pd.DataFrame(trade_log)
    total_trades = len(trade_df)
    winning_trades = trade_df[trade_df['P&L'] > 0]
    win_ratio = (len(winning_trades) / total_trades) * 100 if total_trades > 0 else 0
    total_pnl = trade_df['P&L'].sum()
    
    performance = {
        'Total Trades': total_trades,
        'Winning Trades': len(winning_trades),
        'Losing Trades': total_trades - len(winning_trades),
        'Win Ratio (%)': win_ratio,
        'Total P&L': total_pnl
    }
    
    return trade_log, performance