import os
from dotenv import load_dotenv


load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_TELEGRAM_ID = os.getenv("ADMIN_TELEGRAM_ID")


if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден. Убедись, что он указан в .env файле.")

if not ADMIN_TELEGRAM_ID:
    raise ValueError("ADMIN_TELEGRAM_ID не найден. Убедись, что он указан в .env файле.")

# Преобразуем в int
try:
    ADMIN_TELEGRAM_ID = int(ADMIN_TELEGRAM_ID)
except ValueError:
    raise ValueError("ADMIN_TELEGRAM_ID должен быть числом.")