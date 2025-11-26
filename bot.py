
import json
from aiogram import Bot, Dispatcher, types, executor

BOT_TOKEN = "8434269448:AAET3XQ0SeGj2cWLd8tg7zdBOh653_mL1Yg"
CHANNEL_USERNAME = "@mykolaiv_work"
ADMIN_TG = "https://t.me/Mr_CP0"
ADMIN_NAME = "Модератор Робота+"
ADMIN_VIBER = "viber://chat?number=%2B380931501378"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

DB_PATH = "database.json"

def load_db():
    try:
        with open(DB_PATH, "r") as f:
            return json.load(f)
    except:
        return {"used_numbers": {}, "users": {}, "ads": {}}

def save_db(db):
    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=2)

db = load_db()

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer(f"Вітаю! Це бот {ADMIN_NAME} для публікації оголошень у каналі {CHANNEL_USERNAME}.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
