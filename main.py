import asyncio
import logging
import sys

from os import getenv
from dotenv import load_dotenv

from handlers import my_router

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

load_dotenv()

TOKEN = getenv("BOT_TOKEN")

print("TOKEN:", TOKEN)

dp = Dispatcher()
dp.include_router(my_router)

print("Роутеры в диспетчере:", dp.sub_routers)

async def main() -> None:
    bot = Bot(token=TOKEN, default = DefaultBotProperties(parse_mode=ParseMode.HTML)) 
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
    