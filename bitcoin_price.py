import requests
import time
import os
from dotenv import load_dotenv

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
            print(f"Error fetching price: {e}")
            return None

    def send_telegram(self, message):
        telegram_url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        params = {"chat_id": self.chat_id, "text": message}
        try:
            requests.get(telegram_url, params=params)
        except Exception as e:
            print(f"Telegram error: {e}")

# --- الإعدادات ---
SELL_TARGET = 78000.0
BUY_TARGET = 72000.0

monitor = CryptoPriceChecker("https://api.coinbase.com/v2/prices/BTC-USD/spot", MY_TOKEN, MY_ID)

print("🚀 البوت شغال وهيبعتلك تحديث كل 30 ثانية...")

while True:
    price = monitor.get_price()
    
    if price:
        # تحديد حالة السوق في متغير
        if price >= SELL_TARGET:
            status = "🔴 حالة بيع (SELL)"
        elif price <= BUY_TARGET:
            status = "🟢 حالة شراء (BUY)"
        else:
            status = "🟡 استنى (HOLD/Wait)"

        # الرسالة اللي هتوصلك كل 30 ثانية
        msg = f"BTC Price: ${price}\nStatus: {status}"
        
        monitor.send_telegram(msg)
        print(f"Sent update: {price} - {status}")

    # الانتظار لمدة 30 ثانية
    time.sleep(30)