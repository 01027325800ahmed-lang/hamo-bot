import telebot

TOKEN = "حط_التوكن_بتاعك_هنا"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "اهلا بيك في الجروب ❤️ البوت شغال")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "الاوامر:\n/start - تشغيل\n/help - المساعدة\n/id - الايدي بتاعك")

@bot.message_handler(commands=['id'])
def id_cmd(message):
    bot.reply_to(message, f"الايدي بتاعك هو: {message.from_user.id}")

bot.polling()
