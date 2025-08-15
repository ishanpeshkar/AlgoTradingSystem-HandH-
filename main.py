# main.py
import pandas as pd
from data_ingestion import fetch_data
from backtesting import run_backtest
from gsheets_integration import get_gspread_client, update_gsheet
from ml_model import train_and_evaluate_model
# Import config for Telegram if you implement it later
# from telegram_integration import send_telegram_message 
# from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

def run_algo_system():
    """Main function to run the entire algo-trading system."""
    
    # --- Configuration ---
    STOCKS = ['RELIANCE', 'TCS', 'HDFCBANK']
    GOOGLE_SHEET_NAME = 'AlgoTrading_P&L' # The name of your Google Sheet
    
    # --- Initialize Google Sheets Client ---
    gsheet_client = get_gspread_client()
    
    # --- Data Ingestion ---
    print("Fetching latest stock data...")
    stock_data = fetch_data(STOCKS, period="6mo")
    
    all_trade_logs = []
    all_performance_summaries = []
    ml_predictions = []

    for stock in STOCKS:
        if stock in stock_data:
            print(f"\n--- Processing {stock} ---")
            data = stock_data[stock]
            
            # --- Backtesting ---
            print(f"Running backtest for {stock}...")
            trade_log, performance = run_backtest(data)
            
            if trade_log:
                trade_df = pd.DataFrame(trade_log)
                trade_df.insert(0, 'Stock', stock) # Add stock name to the log
                all_trade_logs.append(trade_df)
            
            performance['Stock'] = stock
            all_performance_summaries.append(performance)
            
            # --- ML Prediction ---
            print(f"Running ML model for {stock}...")
            model, accuracy, prediction = train_and_evaluate_model(data)
            ml_predictions.append({
                'Stock': stock,
                'Prediction for Next Day': prediction,
                'Model Accuracy (%)': accuracy * 100
            })

    # --- Consolidate and Log to Google Sheets ---
    if all_trade_logs:
        final_trade_log_df = pd.concat(all_trade_logs, ignore_index=True)
        update_gsheet(gsheet_client, GOOGLE_SHEET_NAME, 'Trade Log', final_trade_log_df)
    
    if all_performance_summaries:
        summary_df = pd.DataFrame(all_performance_summaries)
        summary_df = summary_df[['Stock', 'Total Trades', 'Winning Trades', 'Losing Trades', 'Win Ratio (%)', 'Total P&L']] # Reorder columns
        update_gsheet(gsheet_client, GOOGLE_SHEET_NAME, 'P&L Summary', summary_df)
    
    if ml_predictions:
        ml_df = pd.DataFrame(ml_predictions)
        update_gsheet(gsheet_client, GOOGLE_SHEET_NAME, 'ML Predictions', ml_df)

    print("\n--- System Run Complete ---")


    summary_report = summary_df.to_string()
    ml_report = ml_df.to_string()

    final_message = f"--- Algo-Trading Report ---\n\nP&L Summary:\n{summary_report}\n\nML Predictions:\n{ml_report}"

    send_telegram_message(TELEGRAM_TOKEN, TELEGRAM_CHAT_ID, final_message) 


if __name__ == '__main__':
    run_algo_system()