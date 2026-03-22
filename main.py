import telepot
import time
import requests
import os
from flask import Flask

# --- สำหรับ Render ต้องสร้าง Server หลอกไว้ไม่ให้มันตัดการทำงาน ---
app = Flask(__name__)
@app.route('/')
def index(): return "Bot is running!"

# --- ข้อมูลบอท ---
# แนะนำให้ก๊อปปี้จาก Telegram และ Google AI Studio มาวางใหม่ให้ชัวร์
TELEGRAM_TOKEN = '8455510836:AAHqa_rUjgOBLxXBBHpmvggBOe317SpT-7k'
GEMINI_API_KEY = 'วาง_API_KEY_ที่สร้างจาก_New_Project_ตรงนี้'

def ask_gemini(user_text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    payload = {"contents": [{"parts": [{"text": user_text}]}]}
    try:
        response = requests.post(url, json=payload, timeout=30)
        data = response.json()
        if 'candidates' in data:
            return data['candidates'][0]['content']['parts'][0]['text']
        return f"❌ Error: {data.get('error', {}).get('message', 'Unknown')}"
    except Exception as e:
        return f"⚠️ Connection Error: {str(e)}"

def handle(msg):
    if 'text' in msg:
        chat_id = msg['chat']['id']
        print(f"Received: {msg['text']}")
        bot.sendChatAction(chat_id, 'typing')
        answer = ask_gemini(msg['text'])
        bot.sendMessage(chat_id, answer)

# รันบอท
bot = telepot.Bot(TELEGRAM_TOKEN)
bot.message_loop(handle)
print("Bot is starting...")

if __name__ == "__main__":
    # Render จะส่งพอร์ตมาให้เราอัตโนมัติ
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)