# telegram_integration.py
import telegram

def send_telegram_message(token, chat_id, message):
    """Sends a message to a Telegram chat."""
    try:
        bot = telegram.Bot(token=token)
        bot.send_message(chat_id=chat_id, text=message)
        print("Telegram message sent successfully.")
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")