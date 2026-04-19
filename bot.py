import telebot
from bot_logic import gen_pass
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8675463775:AAEs_1LI-nfUj5bQof_Eh3pHgwB61pbhcCA")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")
    
@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

    
    # Инициализация бота с использованием его токена
bot = telebot.TeleBot("8675463775:AAEs_1LI-nfUj5bQof_Eh3pHgwB61pbhcCA")

    
    # Обработчик команды '/heh'
@bot.message_handler(commands=['heh'])
def send_heh(message):
        count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
        bot.reply_to(message, "he" * count_heh)
    
@bot.message_handler(commands=['photo'])
def send_photo(message):
    # Отправляем фото (URL, локальный файл или file_id)
        bot.send_photo()
        message.chat.id,                                    # ID чата
        "import telebot"
from bot_logic import gen_pass
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8675463775:AAEs_1LI-nfUj5bQof_Eh3pHgwB61pbhcCA")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")





    
    # Обработчик команды '/heh'
@bot.message_handler(commands=['heh'])
def send_heh(message):
        count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
        bot.reply_to(message, "he" * count_heh)
    
@bot.message_handler(commands=['photo'])
def send_photo(message):
    # Отправляем фото (URL, локальный файл или file_id)
        bot.send_photo(
        message.chat.id,                                    # ID чата
        "",              # Фото
        caption="Привет! Это фото от бота 📸"               # Подпись
 )

 
@bot.message_handler(commands=['mem'])
def send_mem(message):
    with open('images/mem1.jpg', 'rb') as f:  
        bot.send_photo(message.chat.id, f)


@bot.message_handler(commands=['What is ecology?'])
def send_ec(message):
    bot.reply_to(message, "Экология это наука о сохранении земли")


@bot.message_handler(commands=['what does recycling look like?'])
def send_photo(message):
    # Отправляем фото (URL, локальный файл или file_id)
        bot.send_photo()
        message.chat.id,                                    # ID чата
        "переработка.html",              # Фото
        caption="Привет! это значок переработки" 


bot.polling()
