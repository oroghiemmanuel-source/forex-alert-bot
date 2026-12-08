
import os
import json
import urllib.request
import urllib.parse

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode())

    if result.get("ok"):
        print("Telegram message sent successfully!")
    else:
        raise RuntimeError("Telegram rejected the message")

if __name__ == "__main__":
    send_message(
        "Forex Watch NG is online!\n"
        "Python Telegram connection successful.\n"
        "EUR/USD monitoring setup is next."
    )
