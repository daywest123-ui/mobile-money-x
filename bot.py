import os
import time
import requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

def send(chat_id, text):
    r = requests.post(f"{API}/sendMessage", json={
        "chat_id": chat_id, "text": text, "disable_web_page_preview": True
    }, timeout=20)
    r.raise_for_status()

def handle(message):
    chat_id = message["chat"]["id"]
    text = (message.get("text") or "").strip().lower()
    if text in ("/start", "/menu"):
        send(chat_id, "🚀 MOBILE MONEY X\n\n"
             "Telefonundan içerik üretim motorun hazır.\n\n"
             "/fikir — yeni içerik fikri\n/paket — paylaşım paketi\n/yardim — komutlar")
    elif text == "/yardim":
        send(chat_id, "📌 Komutlar\n\n/fikir — içerik fikri\n/paket — hook + senaryo + açıklama + hashtag")
    elif text == "/fikir":
        send(chat_id, "💡 FİKİR #001\n\n"
             "Hook: “İnsanların çoğunun para kazanırken yaptığı en büyük hata…”\n\n"
             "Format: 20–30 saniyelik dikey video. İlk 2 saniyede merak oluştur.")
    elif text == "/paket":
        send(chat_id, "🔥 PAYLAŞIM PAKETİ\n\n"
             "HOOK:\n“Bunu 30 gün önce bilseydim, çok daha erken başlardım.”\n\n"
             "SENARYO:\nSorunu göster → şaşırtıcı noktayı söyle → tek uygulanabilir adım ver → takip çağrısı yap.\n\n"
             "AÇIKLAMA:\nKüçük bir sistem, her gün yapılan büyük hatadan daha değerlidir.\n\n"
             "#money #sidehustle #makemoney #aitools #entrepreneur")
    else:
        send(chat_id, "🤖 Komutu anlayamadım. /menu yaz.")

def main():
    offset = 0
    while True:
        try:
            data = requests.get(f"{API}/getUpdates",
                                params={"timeout": 25, "offset": offset},
                                timeout=35).json()
            for update in data.get("result", []):
                offset = update["update_id"] + 1
                if "message" in update:
                    handle(update["message"])
        except Exception as exc:
            print("BOT ERROR:", exc, flush=True)
            time.sleep(5)

if __name__ == "__main__":
    main()
