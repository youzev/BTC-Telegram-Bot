import requests
import time
import os
from dotenv import load_dotenv
from flask import Flask  # سطر جديد
from threading import Thread # سطر جديد

# --- جزء السيرفر الوهمي عشان Render يفضل شغال ببلاش ---
app = Flask('')

@app.route('/')
def home():
    return "I'm alive"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# ---------------------------------------------------

load_dotenv()

MY_TOKEN = os.getenv("TELEGRAM_TOKEN")
MY_ID = os.getenv("TELEGRAM_CHAT_ID")

class CryptoPriceChecker:
    def __init__(self, url, token, chat_id):
        self.url = url
        self.token = token
        self.chat_id = chat_id

    def get_price(self):
        try:
            response = requests.get(self.url)
            data = response.json()
            return float(data['data']['amount'])
        except Exception as e:
            print(f"Error: {e}")
            return None

    def send_telegram(self, message):
        telegram_url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        params = {"chat_id": self.chat_id, "text": message}
        requests.get(telegram_url, params=params)

# الإعدادات
SELL_TARGET = 78000.0
BUY_TARGET = 72000.0

monitor = CryptoPriceChecker("https://api.coinbase.com/v2/prices/ETH-USD/spot", MY_TOKEN, MY_ID)

# تشغيل السيرفر الوهمي قبل ما نبدأ اللوب
keep_alive() 

print("🚀 البوت شغال سحابي دلوقتي!")

while True:
    price = monitor.get_price()
    if price:
        if price >= SELL_TARGET:
            status = "🔴 حالة بيع (SELL)"
        elif price <= BUY_TARGET:
            status = "🟢 حالة شراء (BUY)"
        else:
            status = "🟡 استنى (HOLD)"

        msg = f"Price: ${price}\nStatus: {status}"
        monitor.send_telegram(msg)
        print(f"Sent update: {price}")

    time.sleep(30)