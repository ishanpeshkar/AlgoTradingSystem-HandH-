# gsheets_integration.py
import gspread
from gspread_dataframe import set_with_dataframe
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

def get_gspread_client():
    """Authenticates with Google and returns a gspread client."""
    scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
    creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
    client = gspread.authorize(creds)
    return client

def update_gsheet(client, sheet_name, tab_name, data):
    """
    Updates a specific tab in a Google Sheet with a pandas DataFrame.
    
    Args:
        client: The authenticated gspread client.
        sheet_name (str): The name of the Google Sheet.
        tab_name (str): The name of the tab (worksheet) to update.
        data (pd.DataFrame): The DataFrame to write to the sheet.
    """
    try:
        sheet = client.open(sheet_name)
        try:
            worksheet = sheet.worksheet(tab_name)
            worksheet.clear() # Clear existing data
        except gspread.exceptions.WorksheetNotFound:
            worksheet = sheet.add_worksheet(title=tab_name, rows="100", cols="20")
        
        set_with_dataframe(worksheet, data)
        print(f"Successfully updated '{tab_name}' in Google Sheet '{sheet_name}'.")
    except Exception as e:
        print(f"An error occurred while updating Google Sheet: {e}")