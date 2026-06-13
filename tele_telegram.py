import telebot
from tele_controller import controller

TOKEN = "YOUR_BOT_TOKEN"

ADMIN_ID = real_admin_id


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Bot is running!")


@bot.message_handler(func=lambda m: True)
def handle_all(message):

    if not controller.is_running():
        bot.reply_to(message, "Bot is OFF right now")
        return

    bot.reply_to(message, f"You said: {message.text}")


def run_telegram():
    print("Telegram bot started...")
    bot.infinity_polling()
