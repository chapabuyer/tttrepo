import time
import requests
import os
from flask import Flask
import threading

app = Flask(__name__)

BOT_TOKEN = os.getenv("8231730889:AAHNS3AZNJPkrgX6GLd4fDBl2v1wSQwRsYA")
USER_ID = os.getenv("7637653316")
USERNAME = os.getenv("giggerr")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 20))

def is_available(username):
    url = f"https://t.me/{username}"
    r = requests.get(url, allow_redirects=True)
    return "If you have Telegram" in r.text or r.status_code == 404

def notify(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": USER_ID, "text": text})

def monitor():
    while True:
        try:
            if is_available(USERNAME):
                notify(f"🔥 Username @{USERNAME} свободен!")
            time.sleep(CHECK_INTERVAL)
        except Exception as e:
            print("Ошибка:", e)
            time.sleep(5)

# запускаем мониторинг в отдельном потоке
threading.Thread(target=monitor, daemon=True).start()

@app.route("/")
def home():
    return "Username monitor running!"

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
