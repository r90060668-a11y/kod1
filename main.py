import telebot
import os
import random
import time

# Твой токен
BOT_TOKEN = '8224326431:AAFMXZyRPrXXtTV04Y979w61EkvvUb0iYC0'

bot = telebot.TeleBot(BOT_TOKEN)

# Название папки с картинками
GIF_FOLDER = 'gifs'

@bot.message_handler(commands=['куб', 'random'])
def send_random_cube(message):
    try:
        # 1. Проверяем, на месте ли папка
        if not os.path.exists(GIF_FOLDER):
            bot.reply_to(message, f"Ошибка! Не найдена папка '{GIF_FOLDER}' рядом с ботом.")
            return

        # 2. Получаем список файлов внутри папки gifs
        all_files = os.listdir(GIF_FOLDER)
        # Фильтруем, оставляем только .gif
        gifs = [f for f in all_files if f.endswith('.gif')]

        if not gifs:
            bot.reply_to(message, "В папке 'gifs' пусто!")
            return

        # 3. Выбираем случайный файл
        random_filename = random.choice(gifs)
        
        # Создаем полный путь к файлу (например: gifs/1.gif)
        file_path = os.path.join(GIF_FOLDER, random_filename)

        # 4. Открываем и отправляем
        with open(file_path, 'rb') as animation:
            bot.send_animation(message.chat.id, animation, caption="🎲 Кубик брошен!")

    except Exception as e:
        print(f"Ошибка: {e}")

print("Бот запущен!")
print(f"Я ищу гифки в папке: {os.path.abspath(GIF_FOLDER)}")

# Бесконечный повтор, чтобы бот не падал при разрыве связи
bot.infinity_polling()