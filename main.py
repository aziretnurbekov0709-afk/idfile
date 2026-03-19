import telebot

API_TOKEN = "8751703487:AAE2LU8EhNYt0cJ6r5Qt2D4u3w1vyDXf2W0"
bot = telebot.TeleBot(API_TOKEN)


# 📸 ловим фото и выдаём file_id
@bot.message_handler(content_types=['photo'])
def get_photo_id(message):
    file_id = message.photo[-1].file_id
    bot.send_message(message.chat.id, f"ID фото:\n{file_id}")


# 🚀 запуск
bot.infinity_polling()
