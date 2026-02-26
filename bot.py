import telebot
import requests
import os

TOKEN = os.environ.get('TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(m):
    bot.reply_to(
        m,
        "⚡ بوت تحميل تيك توك\n"
        "📥 أرسل رابط الفيديو فقط"
    )

@bot.message_handler(func=lambda m: "tiktok.com" in m.text)
def download(m):
    msg = bot.reply_to(m, "⏳ جاري التحميل...")

    api = "https://tikwm.com/api/"
    data = {"url": m.text}

    try:
        r = requests.post(api, data=data, timeout=15).json()

        if not r["data"]:
            raise Exception("fail")

        video_url = r["data"]["play"]
        video = requests.get(video_url).content

        bot.send_video(m.chat.id, video)
        bot.delete_message(m.chat.id, msg.message_id)

    except:
        bot.edit_message_text(
            "❌ فشل التحميل\n"
            "🔁 جرب رابط آخر",
            m.chat.id,
            msg.message_id
        )

@bot.message_handler(func=lambda m: True)
def other(m):
    bot.reply_to(m, "❌ أرسل رابط تيك توك فقط")

bot.infinity_polling()
