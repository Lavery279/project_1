import telebot
from telebot import types
from telebot.types import Message
import pyjokes
import random

BOT_TOKEN = "tok"
bot = telebot.TeleBot(BOT_TOKEN)


game_genres = {
    "Стратегії": ["Civilization VI", "Age of Empires IV", "Northgard"],
    "Шутери": ["Valorant", "Call of Duty", "Overwatch"],
    "Рольові": ["The Witcher 3", "Skyrim", "Cyberpunk 2077"],
    "Кооперативні": ["It Takes Two", "Portal 2", "Don't Starve Together"],
}
genre_books = {
    "Фентезі": [
        "«Варта у грі» — Наталія Матолінець",
        "«Пісня Ахілла» — Медлін Міллер",
        "«Гаррі Поттер» — Дж. К. Ролінґ",
    ],
    "Наукова фантастика": [
        "«1984» — Джордж Орвелл",
        "«Марсіанин» — Енді Вейр",
        "«Дюна» — Френк Герберт",
    ],
    "Класика": [
        "«Гордість і упередження» — Джейн Остін",
        "«Злочин і кара» — Ф. Достоєвський",
        "«Сто років самотності» — Г. Г. Маркес",
    ],
    "Психологія / філософія": [
        "«Людина у пошуках справжнього сенсу» — Віктор Франкл",
        "«Мислення швидке і повільне» — Д. Канеман",
        "«Сила звички» — Чарлз Дахіґ",
    ],
}


def show_main_menu(message: Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(
        types.KeyboardButton("Рекомендації ігор"),
        types.KeyboardButton("Рекомендації книг"),
        types.KeyboardButton("Анекдот"),
        types.KeyboardButton("Камінь-ножиці-папір"),
    )
    bot.send_message(message.chat.id, "Обери опцію:", reply_markup=markup)


@bot.message_handler(commands=["start"])
def handle_start(message: Message):
    bot.send_message(message.chat.id, "Вітаю!")
    show_main_menu(message)


def show_game_genre_menu(message: Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for genre in game_genres:
        markup.add(types.KeyboardButton(genre))
    markup.add(types.KeyboardButton("Назад"))
    bot.send_message(message.chat.id, "Оберіть жанр:", reply_markup=markup)


def send_game_recommendations(message: Message):
    genre = message.text
    if genre in game_genres:
        games = game_genres[genre]
        bot.send_message(
            message.chat.id, f"Ось ігри y жанрі {genre}:\n- " + "\n- ".join(games)
        )
    else:
        bot.send_message(message.chat.id, "Невідомий жанр. Спробуйте ще раз.")
        show_game_genre_menu(message)


def show_book_genre_menu(message: Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for genre in genre_books:
        markup.add(types.KeyboardButton(genre))
    markup.add(types.KeyboardButton("Назад"))
    bot.send_message(message.chat.id, "Оберіть жанр книг:", reply_markup=markup)


def send_book_recommendations(message: Message):
    genre = message.text
    if genre in genre_books:
        books = genre_books[genre]
        bot.send_message(
            message.chat.id, f"Ось книги y жанрі {genre}:\n- " + "\n- ".join(books)
        )
    else:
        bot.send_message(message.chat.id, "Невідомий жанр. Спробуйте ще раз.")
        show_book_genre_menu(message)


def send_joke(message: Message):
    joke = pyjokes.get_joke(language="en", category="all")
    bot.send_message(message.chat.id, joke)


def show_rps_menu(message: Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Камінь", "Ножиці", "Папір", "Назад")
    bot.send_message(message.chat.id, "Обери свій хід:", reply_markup=markup)


def play_rps(message: Message):
    user_choice = message.text
    if user_choice not in ["Камінь", "Ножиці", "Папір"]:
        bot.send_message(message.chat.id, "Невірний вибір. Спробуйте ще раз.")
        show_rps_menu(message)
        return

    bot_choice = random.choice(["Камінь", "Ножиці", "Папір"])
    result = determine_rps_winner(user_choice, bot_choice)
    bot.send_message(
        message.chat.id, f"Ти: {user_choice}\nБот: {bot_choice}\nРезультат: {result}"
    )


def determine_rps_winner(user: str, bot: str):
    if user == bot:
        return "Нічия!"
    wins = {"Камінь": "Ножиці", "Ножиці": "Папір", "Папір": "Камінь"}
    return "Ти виграв!" if wins[user] == bot else "Ти програв!"


def handle_back(message: Message):
    show_main_menu(message)


def new_message(message: Message):
    return True


@bot.message_handler(func=new_message)
def handle_message(message: Message):
    text = message.text

    if text == "Рекомендації ігор":
        show_game_genre_menu(message)
    elif text in game_genres:
        send_game_recommendations(message)
    elif text == "Рекомендації книг":
        show_book_genre_menu(message)
    elif text in genre_books:
        send_book_recommendations(message)
    elif text == "Анекдот":
        send_joke(message)
    elif text == "Камінь-ножиці-папір":
        show_rps_menu(message)
    elif text in ["Камінь", "Ножиці", "Папір"]:
        play_rps(message)
    elif text == "Назад":
        handle_back(message)
    else:
        bot.send_message(message.chat.id, "Я не розумію. Обери опцію з меню.")
        show_main_menu(message)


bot.infinity_polling()
