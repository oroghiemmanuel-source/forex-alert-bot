
import os
import json
import time
import urllib.request
import urllib.parse
import urllib.error

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": message
    }).encode()

    request = urllib.request.Request(url, data=data)

    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=40) as response:
                result = json.loads(response.read().decode())

            if result.get("ok"):
                print("Telegram message sent successfully!")
                return

            raise RuntimeError("Telegram rejected the message")

        except urllib.error.URLError as error:
            print(f"Connection attempt {attempt + 1} failed: {error}")

            if attempt == 2:
                raise

            time.sleep(10)

if __name__ == "__main__":
    send_message(
        "Forex Watch NG is online!\n"
        "Python Telegram connection successful.\n"
        "EUR/USD monitoring setup is next."
    )
