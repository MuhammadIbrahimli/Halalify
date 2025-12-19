import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from config import BOT_TOKEN

# Включаем логирование
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: types.Message):
    text = (
        "Ассаляму алейкум!\n\n"
        "Я — бот для учёта личных финансов и ориентировочной оценки расходов с точки зрения халяль.\n\n"
        "⚠️ Важно: я не выдаю фетвы и не заменяю учёных.\n"
        "Моя цель — помочь тебе анализировать траты и осознанно относиться к финансам.\n\n"
        "Напиши сумму и описание покупки, и я попробую определить категорию."
    )
    await message.answer(text)


async def main():
    await dp.start_polling(bot, skip_updates=True)


if __name__ == '__main__':
    asyncio.run(main())
