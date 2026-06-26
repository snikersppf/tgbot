from aiogram import Router
from aiogram.types import Message

my_router = Router(name = __name__)

@my_router.message()
async def message_handler(message: Message) -> None:
    print("ПОЛУЧЕНО СООБЩЕНИЕ:", message.text)
    await message.answer('Hello from my router')