
import telebot
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "আসসালামু আলাইকুম! 😊 আমি তোমার Junaid Official Bot!")

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "তুমি লিখেছো: " + message.text)

print("Bot is running...")
bot.infinity_polling()
