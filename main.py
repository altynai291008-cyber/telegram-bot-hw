import asyncio
import logging
from aiogram import Bot, Dispatcher
from decouple import config

from handlers import basic, fsm

token_bot = config("TOKEN")
bot = Bot(token=token_bot)

async def main():
    dp = Dispatcher()
    dp.include_router(fsm.router)
    dp.include_router(basic.router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
