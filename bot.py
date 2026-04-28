from loader import bot 
import asyncio
import middlewares
import handlers
import utils
from utils.db_api import db

# Bazani initialize qilish
db.connect()

asyncio.run(bot.infinity_polling(skip_pending=True))