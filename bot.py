import telebot
import json

TOKEN = "8782201066:AAEYHK1rsyR5yQ9CQ3xvUHn1C02aUX3pegY"
TRAINER_ID = 1830756261  # сюди свій Telegram ID

bot = telebot.TeleBot(TOKEN)

DATA_FILE = "data.json"

# --- завантаження ---
def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"programs": {}}

# --- збереження ---
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# --- старт ---
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "💪 Привіт! Я бот тренувань")

# --- додати програму (тільки тренер) ---
@bot.message_handler(commands=["add"])
def add_program(message):
    if message.from_user.id != TRAINER_ID:
        bot.send_message(message.chat.id, "⛔ Тільки тренер може додавати програму")
        return

    text = message.text.replace("/add", "").strip()

    if not text:
        bot.send_message(message.chat.id, "Напиши так:\n/add Понеділок - присідання 3x10")
        return

    data = load_data()
    data["programs"]["client"] = text  # поки 1 клієнт
    save_data(data)

    bot.send_message(message.chat.id, "✅ Програму збережено!")

# --- перегляд ---
@bot.message_handler(commands=["my"])
def my_program(message):
    data = load_data()

    program = data["programs"].get("client")

    if not program:
        bot.send_message(message.chat.id, "Поки що програми немає")
    else:
        bot.send_message(message.chat.id, f"💪 Твоя програма:\n\n{program}")

# --- запуск ---
bot.polling()