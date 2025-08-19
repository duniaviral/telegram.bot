import requests
import time
import threading
from flask import Flask

# === KONFIGURASI ===
BOT_TOKEN = "7230742189:AAEFjiXkvSCBxahloco3sJHVNSFNjqGX4Qw"
CHANNEL_ID = "@duniavirall"
JSON_URL = "https://duniaviral.kesug.com/videos.json"

# Flask biar Render tetap hidup
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot jalan!"

# === Ambil data video dari JSON ===
def get_videos():
    try:
        resp = requests.get(JSON_URL)
        return resp.json()
    except Exception as e:
        print("❌ Error ambil JSON:", e)
        return []

# === Kirim pesan ke Telegram ===
def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHANNEL_ID, "text": text}
    try:
        requests.post(url, data=data)
    except Exception as e:
        print("❌ Error kirim pesan:", e)

# === Job utama ===
def job():
    videos = get_videos()
    print(f"✅ Ambil {len(videos)} video dari JSON")

    # Kirim batch per 5 video
    for i in range(0, len(videos), 5):
        batch = videos[i:i+5]
        msg = []
        for v in batch:
            title = v.get("title", "Tanpa Judul")
            link = v.get("link", "")
            msg.append(f"{title}\n{link}")
        
        if msg:
            send_message("\n\n".join(msg))
            print(f"🚀 Kirim batch {i//5+1}")
        
        time.sleep(2)  # jeda antar batch

# === Loop setiap 30 menit ===
def loop():
    while True:
        job()
        print("⏳ Tunggu 30 menit...")
        time.sleep(1800)

# Jalankan di background
threading.Thread(target=loop).start()

# Jalankan Flask
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
