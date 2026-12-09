
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton(
            "🚀 Перейти в канал",
            url="https://t.me/+FZrm0Ol9tQ1kYjEy"
        )
    )

    bot.send_message(
        message.chat.id,
        "Привет! 👋 Переходи в наш Telegram-канал!",
        reply_markup=keyboard
    )

bot.infinity_polling()
