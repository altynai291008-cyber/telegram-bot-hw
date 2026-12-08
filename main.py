import asyncio
import logging
from aiogram import Bot, Dispatcher
from decouple import config
from handlers import fsm, basic
from database.main_db import create_table

token_bot = config("TOKEN")
bot = Bot(token=token_bot)


async def on_startup():
    create_table()


async def main():
    dp = Dispatcher()
    dp.startup.register(on_startup)
    dp.include_router(fsm.router)
    dp.include_router(basic.router)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())